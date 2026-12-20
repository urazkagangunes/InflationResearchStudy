"""
Epey (epey.com) price-comparison / spec site scraper: lowest price, site count and offer count.

Epey has no JSON path we can use: its listing AJAX endpoint (POST /kat/listele/) and /api/ are
disallowed in robots.txt and nothing is embedded as JSON. So this is a plain HTML scraper (last
resort) over the category pages, which robots.txt allows:

    GET https://www.epey.com/<category>/            page 1
    GET https://www.epey.com/<category>/<N>/        page N

Each product is one row ``<ul id="<id>" class="metin row"> ... </ul>`` with
``<a ... class="urunadi">name</a>`` and
``<li class="fiyat cell"><a ...>199.899,00 TL<span>16 site, 77 fiyat</span></a></li>``.
The price is the lowest price epey shows, "16 site, 77 fiyat" = offers from 16 shops, 77 prices.
Rows with an empty price cell (not on sale) are skipped.

Checked 2026-12-18 in a browser: /laptop/2/ has the title "Laptop Fiyatları - Epey - Sayfa 2",
"8791 Laptop bulundu", ~39 rows per page. The row markup comes from third-party code and the
browser snapshot (not raw HTML), so the regexes are tolerant but will break if the markup changes.

Categories are long (laptop ~8.8k models, most no longer sold) and the order is epey's default,
so ``--max-pages`` (default 30 = ~1.2k models) caps each category; ``--max-pages 0`` walks all.

Output: InflationItems/Datas/08_Communication/Epey/epey_YYYY-MM-DD.csv
"""

import argparse
import csv
import html
import logging
import os
import re
import sys
import time
from datetime import datetime

from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://www.epey.com"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
DEFAULT_MAX_PAGES = 30
EMPTY_PAGES_STOP = 3  # stop a category after this many pages in a row with no priced model

# (slug, label). Read from epey.com's menu (2026-12-18). Drones, VR and home appliances left out.
CATEGORIES = [
    ("akilli-telefonlar", "Akıllı Telefonlar"),
    ("tuslu-telefon", "Tuşlu Telefon"),
    ("akilli-saat", "Akıllı Saat"),
    ("akilli-yuzuk", "Akıllı Yüzük"),
    ("telsiz-telefon", "Telsiz Telefon"),
    ("lisanssiz-telsiz", "Lisanssız Telsiz"),
    ("laptop", "Laptop"),
    ("masaustu-bilgisayar", "Masaüstü Bilgisayar"),
    ("tablet", "Tablet"),
    ("e-kitap-okuyucu", "E-Kitap Okuyucu"),
    ("grafik-tablet", "Grafik Tablet"),
    ("monitor", "Monitör"),
    ("klavye-mouse", "Klavye, Mouse"),
    ("televizyon", "Televizyon"),
    ("medya-oynatici", "Medya Oynatıcı"),
    ("projeksiyon-makinesi", "Projeksiyon Makinesi"),
    ("uydu-alicisi", "Uydu Alıcısı"),
    ("kulaklik", "Kulaklık"),
    ("ses-sistemi", "Ses Sistemi"),
    ("mikrofon", "Mikrofon"),
    ("fotograf-kamera", "Fotoğraf Makinesi, Kamera"),
    ("lens", "Lens"),
    ("ip-kamera", "IP Kamera"),
    ("goruntu-ve-ses-aktarici", "Görüntü ve Ses Aktarıcı"),
    ("gimbal", "Gimbal"),
    ("tripod", "Tripod"),
    ("powerbank", "Powerbank"),
    ("sarj-aleti", "Şarj Aleti"),
    ("sarj-kablosu", "Şarj Kablosu"),
]

SITE_CODES = {
    "akilli-telefonlar": tuik08.MOBILE_PHONE,
    "tuslu-telefon": tuik08.MOBILE_PHONE,
    "akilli-saat": tuik08.OTHER_DEVICES,
    "akilli-yuzuk": tuik08.OTHER_DEVICES,
    "telsiz-telefon": tuik08.OTHER_DEVICES,
    "lisanssiz-telsiz": tuik08.OTHER_DEVICES,
    "laptop": tuik08.COMPUTER,
    "masaustu-bilgisayar": tuik08.COMPUTER,
    "tablet": tuik08.COMPUTER,
    "grafik-tablet": tuik08.PERIPHERALS,
    "monitor": tuik08.PERIPHERALS,
    "klavye-mouse": tuik08.PERIPHERALS,
    "televizyon": tuik08.TELEVISION,
    "medya-oynatici": tuik08.AUDIO_VIDEO,
    "projeksiyon-makinesi": tuik08.AUDIO_VIDEO,
    "uydu-alicisi": tuik08.AUDIO_VIDEO,
    "kulaklik": tuik08.AUDIO_VIDEO,
    "ses-sistemi": tuik08.AUDIO_VIDEO,
    "fotograf-kamera": tuik08.AUDIO_VIDEO,
    "powerbank": tuik08.ACCESSORIES,
    "sarj-aleti": tuik08.ACCESSORIES,
    "sarj-kablosu": tuik08.ACCESSORIES,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + ["category", "site_count", "offer_count", "product_code", "url"]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Epey")
OUTPUT_FILE = os.path.join(data_dir, f"epey_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("epey")

ROW_RE = re.compile(r'<ul[^>]*\bid="(\d+)"[^>]*class="[^"]*\bmetin\b[^"]*\brow\b[^"]*"[^>]*>(.*?)</ul>', re.S)
NAME_RE = re.compile(r'<a\b([^>]*\bclass="[^"]*\burunadi\b[^"]*"[^>]*)>(.*?)</a>', re.S)
HREF_RE = re.compile(r'href="([^"]+)"')
PRICE_CELL_RE = re.compile(r'<li[^>]*class="[^"]*\bfiyat\b[^"]*"[^>]*>(.*?)</li>', re.S)
PRICE_RE = re.compile(r"(\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?)\s*(?:TL|₺)")
COUNTS_RE = re.compile(r"(\d+)\s*site\s*,\s*(\d+)\s*fiyat", re.I)
VARIANT_RE = re.compile(r'<span class="aile">([^<]*)</span>')
TAG_RE = re.compile(r"<[^>]+>")
# Category menu on the home page; --all-categories walks every entry except these non-product
# pages (account, contact, deal lists, school-choice guides, brand pages are deduped by id anyway).
MENU_RE = re.compile(r'href="https://www\.epey\.com/([a-z0-9-]+)/"')
MENU_SKIP = {"uye", "contact", "firsat-urunler", "amazon-prime", "lise-tercih", "universite-tercih",
             "hediye-karti", "urun"}


class Blocked(Exception):
    pass


def fetch_html(session, url, referer):
    """Returns the page HTML, or None after all retries fail (404 -> None at once)."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, headers={"Referer": referer}, timeout=REQUEST_TIMEOUT)
            if r.status_code == 404:
                log.warning("%s: 404, slug may have changed (or past the last page)", url)
                return None
            if blockwait.blocked(r):  # block / rate limit: wait with growing pauses, stop when the budget is used up
                if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                raise Blocked(f"{url}: HTTP {r.status_code}")
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Blocked:
            raise
        except Exception as e:  # curl_cffi errors
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tr_number(text):
    """'199.899,00' -> 199899.0"""
    try:
        return round(float(text.replace(".", "").replace(",", ".")), 2)
    except (AttributeError, ValueError):
        return None


def parse_rows(page_html):
    """Returns (rows that have a price, ids of rows without one)."""
    out, unpriced = [], []
    for m in ROW_RE.finditer(page_html):
        pid, body = m.group(1), m.group(2)
        nm = NAME_RE.search(body)
        if not nm:
            continue
        name = re.sub(r"\s+", " ", html.unescape(TAG_RE.sub(" ", nm.group(2)))).strip()
        # the listed variant (storage etc.) sits next to the name: <span class="aile">2 TB</span>
        variant = VARIANT_RE.search(body)
        if variant and variant.group(1).strip():
            name = f"{name} {html.unescape(variant.group(1)).strip()}"
        href = HREF_RE.search(nm.group(1))
        cell = PRICE_CELL_RE.search(body)
        cell_text = html.unescape(TAG_RE.sub(" ", cell.group(1))) if cell else ""
        price = PRICE_RE.search(cell_text)
        if not price:
            unpriced.append(pid)
            continue
        counts = COUNTS_RE.search(cell_text)
        url = href.group(1) if href else ""
        out.append({
            "name": name,
            "price": tr_number(price.group(1)),
            "site_count": int(counts.group(1)) if counts else None,
            "offer_count": int(counts.group(2)) if counts else None,
            "product_code": pid,
            "url": (BASE_URL + url) if url.startswith("/") else url,
        })
    return out, unpriced


def classify(name, hint, slug):
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def main():
    parser = argparse.ArgumentParser(description="Epey scraper (lowest price + offer count, HTML)")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages (~24-36 models each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. akilli-telefonlar (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every category in the home-page menu (~300, whole site), no page cap")
    args = parser.parse_args()
    if args.all_categories and "--max-pages" not in sys.argv:
        args.max_pages = 0
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in CATEGORIES}]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    home = ""
    try:
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
        home = hr.text
    except Exception as e:
        log.warning("home page failed: %s", e)
    if args.all_categories:
        known = dict(CATEGORIES)
        menu = [s for s in dict.fromkeys(MENU_RE.findall(home)) if s not in MENU_SKIP]
        categories = [(s, known.get(s, s)) for s in menu]
        log.info("--all-categories: %d categories from the home-page menu", len(categories))
        if not categories:
            log.error("no categories found in the home-page menu")
            sys.exit(1)

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        page, page_ids, empty_streak = 1, set(), 0
        first_url = f"{BASE_URL}/{slug}/"
        while not args.max_pages or page <= args.max_pages:
            url = first_url if page == 1 else f"{first_url}{page}/"
            try:
                page_html = fetch_html(session, url, referer=first_url)
            except Blocked as e:
                log.error("blocked, stopping: %s (%s)", e, blockwait.summary())
                sys.exit(1)
            if page_html is None:
                if page == 1:
                    failed.append(slug)
                break
            products, unpriced = parse_rows(page_html)
            if page == 1:  # the pager links up to the last page; past it epey serves page 1 again
                last = max(map(int, re.findall(rf'href="{re.escape(first_url)}(\d+)/"', page_html)), default=1)
                log.info("%s: %d pages (~%d models listed)", slug, last, last * (len(products) + len(unpriced)))
            ids = {p["product_code"] for p in products} | set(unpriced)
            if not ids:
                break
            if ids and ids <= page_ids:  # epey repeats the last page past the end
                break
            page_ids |= ids
            added = 0
            for p in products:
                if p["product_code"] in seen or not p["name"] or p["price"] is None:
                    continue
                seen.add(p["product_code"])
                rows.append(tuik08.with_category(
                    p["name"], p["price"], classify(p["name"], label, slug),
                    category=label,
                    site_count=p["site_count"],
                    offer_count=p["offer_count"],
                    product_code=p["product_code"],
                    url=p["url"],
                ))
                added += 1
            log.info("%s page %d: %d priced, %d without price, %d new (total %d)",
                     slug, page, len(products), len(unpriced), added, len(rows))
            empty_streak = 0 if products else empty_streak + 1
            if empty_streak >= EMPTY_PAGES_STOP:
                log.info("%s: %d pages in a row without a price, next category", slug, empty_streak)
                break
            page += 1
            if args.limit and len(rows) >= args.limit:
                break
            blockwait.pause(*PAGE_DELAY)
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break
        blockwait.pause(*PAGE_DELAY)

    if failed:
        log.warning("failed categories: %s", ", ".join(failed))
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products to %s; %s", len(rows), OUTPUT_FILE, blockwait.summary())


if __name__ == "__main__":
    main()
