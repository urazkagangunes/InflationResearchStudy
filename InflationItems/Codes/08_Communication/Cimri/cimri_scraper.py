"""
Cimri (cimri.com) price-comparison scraper: lowest price and offer count per product.

Cimri has no public JSON API for listings (its GraphQL endpoint ``/api/cimri`` is disallowed in
robots.txt), but every category page is server-rendered and carries the page data as embedded JSON:

    GET /<category-slug>?page=N
    <script id="__OCTOPUS_DATA__" type="application/json">{"props": {"pageProps": {...}}}</script>

(older builds used ``__NEXT_DATA__``; both ids are tried). Products sit somewhere under
``props.pageProps`` as dicts with ``title``, ``url``, ``id`` and ``topOffers`` (each offer has a
``price`` and a ``merchant``), so the scraper walks the JSON and keeps every dict that has
``title`` + ``topOffers``. The offer count key is read from the first of ``OFFER_COUNT_KEYS`` present.

If the embedded JSON is missing or holds no products, the scraper falls back to the HTML cards
("En Ucuz <price> TL", "<N> fiyatı incele", link ``/<cat>/en-ucuz-<slug>-fiyatlari,<id>``).
That fallback is plain HTML parsing and breaks when the markup changes.

Checked 2026-12-18 in a browser: /cep-telefonlari shows "2.584 Ürün", 50 pages (``?page=2`` works),
cards show the lowest price, the merchant logos and "N fiyatı incele". The JSON keys above come from
third-party code and were not seen in the browser (the snapshot shows the DOM only).

Cimri lists at most 50 pages per category; ``--max-pages`` (default 50) caps each category.

Output: InflationItems/Datas/08_Communication/Cimri/cimri_YYYY-MM-DD.csv
"""

import argparse
import csv
import html
import json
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

BASE_URL = "https://www.cimri.com"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
DEFAULT_MAX_PAGES = 50  # cimri shows at most 50 pages per category

# (slug, label). Read from cimri.com/elektronik and the footer menu (2026-12-18).
CATEGORIES = [
    ("cep-telefonlari", "Cep Telefonları"),
    ("akilli-saat", "Akıllı Saat"),
    ("giyilebilir-teknoloji-cihazlari", "Giyilebilir Teknoloji"),
    ("bluetooth-kulaklik", "Bluetooth Kulaklık"),
    ("dizustu-bilgisayar", "Dizüstü Bilgisayar"),
    ("oyun-bilgisayari", "Oyun Bilgisayarı"),
    ("bilgisayarlar", "Bilgisayarlar"),
    ("tablet-pc", "Tablet"),
    ("monitor-pc-all-in-one", "Monitör, All in One PC"),
    ("cevre-birimleri", "Çevre Birimleri"),
    ("yazicilar", "Yazıcılar"),
    ("ssd-solid-state-drive", "SSD"),
    ("ekran-kartlari", "Ekran Kartları"),
    ("televizyonlar", "Televizyonlar"),
    ("medya-oynatici-player", "Medya Oynatıcı"),
    ("goruntu-sistemleri", "Görüntü Sistemleri"),
    ("dijital-fotograf-makineleri", "Dijital Fotoğraf Makineleri"),
    ("aksiyon-kameralar", "Aksiyon Kameralar"),
    ("tv-aksesuarlari", "TV Aksesuarları"),
    ("telefon-urunleri-aksesuari", "Telefon Aksesuarları"),
    ("tasinabilir-sarj-cihazi-powerbank", "Powerbank"),
    ("sabitleyiciler", "Sabitleyiciler (Gimbal)"),
]

# Device-level categories use cimri's own taxonomy; the name rule still wins when it says
# accessory / peripheral / not-in-basket (same pattern as Teknosa).
SITE_CODES = {
    "cep-telefonlari": tuik08.MOBILE_PHONE,
    "akilli-saat": tuik08.OTHER_DEVICES,
    "giyilebilir-teknoloji-cihazlari": tuik08.OTHER_DEVICES,
    "bluetooth-kulaklik": tuik08.AUDIO_VIDEO,
    "dizustu-bilgisayar": tuik08.COMPUTER,
    "oyun-bilgisayari": tuik08.COMPUTER,
    "tablet-pc": tuik08.COMPUTER,
    "cevre-birimleri": tuik08.PERIPHERALS,
    "yazicilar": tuik08.PERIPHERALS,
    "ssd-solid-state-drive": tuik08.PERIPHERALS,
    "ekran-kartlari": tuik08.PERIPHERALS,
    "televizyonlar": tuik08.TELEVISION,
    "medya-oynatici-player": tuik08.AUDIO_VIDEO,
    "dijital-fotograf-makineleri": tuik08.AUDIO_VIDEO,
    "aksiyon-kameralar": tuik08.AUDIO_VIDEO,
    "tv-aksesuarlari": tuik08.ACCESSORIES,
    "telefon-urunleri-aksesuari": tuik08.ACCESSORIES,
    "tasinabilir-sarj-cihazi-powerbank": tuik08.ACCESSORIES,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

OFFER_COUNT_KEYS = ("offerCount", "offersCount", "numberOfOffers", "totalOfferCount", "offerSize",
                    "merchantCount", "merchantsCount")

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "offer_count", "lowest_merchant", "top_offer_count", "source", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Cimri")
OUTPUT_FILE = os.path.join(data_dir, f"cimri_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("cimri")

DATA_RE = re.compile(r'<script[^>]+id="(?:__OCTOPUS_DATA__|__NEXT_DATA__)"[^>]*>(.*?)</script>', re.S)
CARD_LINK_RE = re.compile(r'href="(/[a-z0-9-]+/en-ucuz-[^"]*?-fiyatlari,(a?\d+))"')
PRICE_RE = re.compile(r"(\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?)\s*(?:TL|₺)")
OFFERS_RE = re.compile(r"(\d+)\s*fiyat[ıi]\s*incele", re.I)
TAG_RE = re.compile(r"<[^>]+>")


def fetch_html(session, url, params=None, referer=None):
    """Returns the page HTML, or None after all retries fail (404 -> None at once)."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params=params, headers={"Referer": referer or BASE_URL + "/"},
                            timeout=REQUEST_TIMEOUT)
            if r.status_code == 404:
                log.warning("%s: 404, slug may have changed", url)
                return None
            if blockwait.blocked(r) or "Güvenlik doğrulaması" in r.text[:3000]:
                # Cloudflare JS challenge ("Güvenlik doğrulaması | Cimri") or rate limit: we do not
                # solve challenges; wait with growing pauses and try again, and stop the whole run
                # once the block-wait budget is used up.
                if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                raise Blocked(f"{url}: HTTP {r.status_code}, bot challenge / rate limit")
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Blocked:
            raise
        except Exception as e:  # curl_cffi errors
            log.warning("%s %s attempt %d/%d failed: %s", url, params or "", attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


class Blocked(Exception):
    pass


def sitemap_categories(session):
    """--all-categories: every category slug in cimri's own category sitemap (4,706 on 2026-12-18)."""
    while True:
        r = session.get(BASE_URL + "/sitemaps/category.xml", timeout=REQUEST_TIMEOUT)
        if not (blockwait.blocked(r) and blockwait.wait(f"category sitemap: HTTP {r.status_code}",
                                                        r.headers.get("Retry-After"))):
            break
    r.raise_for_status()
    slugs = re.findall(r"<loc>https://www\.cimri\.com/([a-z0-9-]+)</loc>", r.text)
    return [(s, s) for s in dict.fromkeys(slugs)]


def tr_number(text):
    """'11.536 TL' / '199.899,00' -> 11536.0 / 199899.0"""
    if text is None:
        return None
    if isinstance(text, (int, float)):
        return round(float(text), 2)
    m = re.search(r"\d[\d\.,]*", str(text))
    if not m:
        return None
    s = m.group(0)
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif s.count(".") > 1 or re.search(r"\.\d{3}$", s):
        s = s.replace(".", "")
    try:
        return round(float(s), 2)
    except ValueError:
        return None


def offer_price(offer):
    p = offer.get("price") if isinstance(offer, dict) else None
    if isinstance(p, dict):
        p = p.get("value", p.get("amount"))
    return tr_number(p)


def merchant_name(offer):
    m = offer.get("merchant") if isinstance(offer, dict) else None
    if isinstance(m, dict):
        return m.get("name") or m.get("title") or ""
    return offer.get("merchantName") or (m if isinstance(m, str) else "") or ""


def walk_products(obj, out):
    """Collects every dict that looks like a product card (title + topOffers)."""
    if isinstance(obj, dict):
        if obj.get("title") and isinstance(obj.get("topOffers"), list):
            out.append(obj)
            return
        for v in obj.values():
            walk_products(v, out)
    elif isinstance(obj, list):
        for v in obj:
            walk_products(v, out)


def json_products(page_html):
    m = DATA_RE.search(page_html)
    if not m:
        return []
    try:
        data = json.loads(m.group(1))
    except ValueError as e:
        log.warning("embedded JSON did not parse: %s", e)
        return []
    found = []
    walk_products(data.get("props", data), found)
    products = []
    for p in found:
        offers = [o for o in p["topOffers"] if offer_price(o) is not None]
        if not offers:
            continue
        best = min(offers, key=offer_price)
        count = next((p[k] for k in OFFER_COUNT_KEYS if isinstance(p.get(k), int)), None)
        url = p.get("url") or ""
        code = str(p.get("id") or "")
        if not code:
            m = re.search(r",(a?\d+)", url)
            code = m.group(1) if m else url
        products.append({
            "name": html.unescape(str(p["title"])).strip(),
            "price": offer_price(best),
            "offer_count": count,
            "lowest_merchant": merchant_name(best),
            "top_offer_count": len(p["topOffers"]),
            "source": "json",
            "product_code": code,
            "url": (BASE_URL + url) if url.startswith("/") else url,
        })
    return products


def html_products(page_html):
    """Fallback: one chunk of HTML per product link, read title / price / offer count from it."""
    links = list(CARD_LINK_RE.finditer(page_html))
    products, seen = [], set()
    for i, m in enumerate(links):
        code = m.group(2)
        if code in seen:
            continue
        nxt = next((l.start() for l in links[i + 1:] if l.group(2) != code), len(page_html))
        chunk = page_html[m.start():nxt]
        seen.add(code)
        heading = re.search(r"<h3[^>]*>(.*?)</h3>", chunk, re.S)
        name = html.unescape(TAG_RE.sub(" ", heading.group(1))).strip() if heading else ""
        if not name:
            title = re.search(r'title="([^"]+)"', chunk)
            name = html.unescape(title.group(1)).strip() if title else ""
        text = html.unescape(TAG_RE.sub(" ", chunk))
        price = PRICE_RE.search(text)
        offers = OFFERS_RE.search(text)
        if not name or not price:
            continue
        products.append({
            "name": re.sub(r"\s+", " ", name),
            "price": tr_number(price.group(1)),
            "offer_count": int(offers.group(1)) if offers else 1,
            "lowest_merchant": "",
            "top_offer_count": None,
            "source": "html",
            "product_code": code,
            "url": BASE_URL + m.group(1),
        })
    return products


def classify(name, hint, slug):
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def main():
    parser = argparse.ArgumentParser(description="Cimri scraper (lowest price + offer count)")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages per category, 0 = until a page brings nothing new (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. cep-telefonlari (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every category in /sitemaps/category.xml (whole site)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in CATEGORIES}]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)
    if args.all_categories:
        categories = sitemap_categories(session)
        log.info("--all-categories: %d categories from the category sitemap", len(categories))

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        page = 1
        while not args.max_pages or page <= args.max_pages:
            url = f"{BASE_URL}/{slug}"
            try:
                page_html = fetch_html(session, url, params={"page": page} if page > 1 else None, referer=url)
            except Blocked as e:
                log.error("blocked, stopping: %s (%s)", e, blockwait.summary())
                sys.exit(1)
            if page_html is None:
                failed.append(f"{slug} page {page}")
                break
            products = json_products(page_html) or html_products(page_html)
            if not products:
                log.info("%s page %d: no products, next category", slug, page)
                break
            added = 0
            for p in products:
                key = p["product_code"] or p["url"]
                if key in seen or not p["name"] or p["price"] is None:
                    continue
                seen.add(key)
                rows.append(tuik08.with_category(
                    p["name"], p["price"], classify(p["name"], label, slug),
                    category=label,
                    offer_count=p["offer_count"],
                    lowest_merchant=p["lowest_merchant"],
                    top_offer_count=p["top_offer_count"],
                    source=p["source"],
                    product_code=p["product_code"],
                    url=p["url"],
                ))
                added += 1
            log.info("%s page %d: %d products, %d new (%s, total %d)", slug, page, len(products), added,
                     products[0]["source"], len(rows))
            if added == 0:  # past the last page cimri repeats the last one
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
        log.warning("failed requests: %s", ", ".join(failed))
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products (%d from embedded JSON, %d with an offer count) to %s", len(rows),
             sum(r["source"] == "json" for r in rows), sum(r["offer_count"] is not None for r in rows),
             OUTPUT_FILE)
    log.info("%s", blockwait.summary())


if __name__ == "__main__":
    main()
