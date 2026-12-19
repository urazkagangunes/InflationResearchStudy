"""
Casper (casper.com.tr) scraper.

casper.com.tr runs its own platform; no JSON listing endpoint was found (nothing in the page, no
known API, robots.txt only disallows /download* and /*?q=). The category pages are server-rendered
HTML with every product card on one page, so this is a plain HTML scraper (last resort):

    GET https://www.casper.com.tr/<category>             e.g. /laptop-bilgisayar

Each card links to ``/<slug>-p-<series id>-<product id>`` (twice: model code and series name),
shows the series name ("Casper Nirvana S100"), the model code ("S100.240H-BE00A-G-F"), the old and
current price ("58.106 TL", "49.999 TL", "%14") and a "Satın Al" button, or "Stoğa Gelince Haber Ver"
and no price when out of stock. ``/ozellestir?code=<model code>&id=<product id>`` sits on the card too.
The scraper cuts the HTML into one chunk per product id and reads those fields from it.

Checked 2026-12-18 in a browser and with a fetch: /laptop-bilgisayar lists the cards above with
prices (Nirvana Z100 47.999 TL, S100 51.557 TL, ...); /telefon lists 11 phone cards, all out of stock
(no price on the card or on the product page). Out-of-stock cards are skipped.

There is no pagination: every category page lists all its cards (checked live 2026-12-18:
``?page=2`` returns the same cards), so one request per category is made by default
(``--max-pages`` > 1 tries ``?page=N`` and stops as soon as a page brings no new product).
The whole site is TÜİK 08 (computers, tablets, phones, monitors, accessories): ``--all-categories``
is accepted and changes nothing.

Output: InflationItems/Datas/08_Communication/Casper/casper_YYYY-MM-DD.csv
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

BASE_URL = "https://www.casper.com.tr"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
DEFAULT_MAX_PAGES = 1

# (slug, label). Read from the site menu (2026-12-18).
CATEGORIES = [
    ("telefon", "Telefon"),
    ("tablet", "Tablet"),
    ("laptop-bilgisayar", "Laptop Bilgisayar"),
    ("kurumsal-laptop-bilgisayar", "Kurumsal Laptop"),
    ("excalibur-laptop-oyun-bilgisayari", "Gaming Laptop"),
    ("masaustu-bilgisayar", "Masaüstü Bilgisayar"),
    ("masaustu-oyun-bilgisayarlari", "Masaüstü Oyun Bilgisayarı"),
    ("all-in-one", "All In One"),
    ("mini-pc", "Mini PC"),
    ("oyuncu-monitoru", "Excalibur Monitör"),
    ("casper-nirvana-monitor", "Nirvana Monitör"),
    ("aksesuar", "Aksesuar"),
]

SITE_CODES = {
    "telefon": tuik08.MOBILE_PHONE,
    "tablet": tuik08.COMPUTER,
    "laptop-bilgisayar": tuik08.COMPUTER,
    "kurumsal-laptop-bilgisayar": tuik08.COMPUTER,
    "excalibur-laptop-oyun-bilgisayari": tuik08.COMPUTER,
    "masaustu-bilgisayar": tuik08.COMPUTER,
    "masaustu-oyun-bilgisayarlari": tuik08.COMPUTER,
    "all-in-one": tuik08.COMPUTER,
    "mini-pc": tuik08.COMPUTER,
    "oyuncu-monitoru": tuik08.PERIPHERALS,
    "casper-nirvana-monitor": tuik08.PERIPHERALS,
}
# Casper sells only its own computers / phones / monitors / accessories, so a name the rules do not know
# ("Casper Nirvana M300", a mini PC) gives "0" and must not beat the site category: only an explicit
# accessory / peripheral name does.
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + ["category", "series", "model_code", "regular_price", "discount_pct",
                           "product_code", "url"]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Casper")
OUTPUT_FILE = os.path.join(data_dir, f"casper_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("casper")

LINK_RE = re.compile(r'<a\b[^>]*href="((?:https://www\.casper\.com\.tr)?/[a-z0-9/-]*?-p-\d+-(\d+))"[^>]*>(.*?)</a>', re.S)
CUSTOMIZE_RE = re.compile(r'ozellestir\?code=([^&"]+)&(?:amp;)?id=(\d+)')
PRICE_RE = re.compile(r"(\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?)\s*(?:TL|₺)")
DISCOUNT_RE = re.compile(r"%\s*(\d{1,2})\b")
CARD_END_RE = re.compile(r"Özelleştir|Satın Al|Stoğa Gelince|Taksit Seçenekleri")
MODEL_CODE_RE = re.compile(r"^[A-Z0-9][A-Z0-9.\-]{3,}$")
TAG_RE = re.compile(r"<[^>]+>")


def fetch_html(session, url, params=None):
    """Returns the page HTML, or None after all retries fail (404 -> None at once)."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params=params, headers={"Referer": BASE_URL + "/"}, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r):
                if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                return None
            if r.status_code == 404:
                log.warning("%s: 404, slug may have changed", url)
                return None
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors
            log.warning("%s %s attempt %d/%d failed: %s", url, params or "", attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tr_number(text):
    try:
        return round(float(text.replace(".", "").replace(",", ".")), 2)
    except (AttributeError, ValueError):
        return None


def clean(fragment):
    return re.sub(r"\s+", " ", html.unescape(TAG_RE.sub(" ", fragment))).strip()


def parse_cards(page_html):
    """Returns (priced products, number of cards without a price)."""
    links = list(LINK_RE.finditer(page_html))
    products, done, unpriced = [], set(), 0
    for i, m in enumerate(links):
        pid = m.group(2)
        if pid in done:
            continue
        done.add(pid)
        end = next((l.start() for l in links[i + 1:] if l.group(2) != pid), len(page_html))
        chunk = page_html[m.start():end]
        texts = [clean(l.group(3)) for l in links[i:] if l.start() < end and l.group(2) == pid]
        texts = [t for t in texts if t and t != "Ürün Resmi"]
        cust = CUSTOMIZE_RE.search(chunk)
        model = html.unescape(cust.group(1)) if cust else next((t for t in texts if MODEL_CODE_RE.match(t)), "")
        series = next((t for t in texts if t != model and not MODEL_CODE_RE.match(t)), "")
        text = clean(chunk)
        cut = CARD_END_RE.search(text)
        price_text = text[:cut.start()] if cut else text
        prices = [tr_number(p) for p in PRICE_RE.findall(price_text)]
        prices = [p for p in prices if p]
        if not prices or not (series or model):
            unpriced += 1
            continue
        disc = DISCOUNT_RE.search(price_text)
        url = m.group(1)
        products.append({
            "name": f"{series} {model}".strip() if model and model not in series else series or model,
            "series": series,
            "model_code": model,
            "price": min(prices[:2]),
            "regular_price": max(prices[:2]),
            "discount_pct": int(disc.group(1)) if disc and len(prices) > 1 else None,
            "product_code": pid,
            "url": (BASE_URL + url) if url.startswith("/") else url,
        })
    return products, unpriced


def classify(name, hint, slug):
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def main():
    parser = argparse.ArgumentParser(description="Casper scraper (HTML)")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"?page=N tried per category, 0 = until nothing new (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. laptop-bilgisayar (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole site (same as the default: every Casper category is TÜİK 08)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in CATEGORIES}]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    fetch_html(session, BASE_URL + "/")  # home page first
    blockwait.pause(*PAGE_DELAY)

    rows, seen, failed, skipped = [], set(), [], 0
    for slug, label in categories:
        page, page_ids = 1, set()
        while not args.max_pages or page <= args.max_pages:
            page_html = fetch_html(session, f"{BASE_URL}/{slug}", params={"page": page} if page > 1 else None)
            if page_html is None:
                if page == 1:
                    failed.append(slug)
                break
            products, unpriced = parse_cards(page_html)
            ids = {p["product_code"] for p in products}
            if page > 1 and ids <= page_ids:  # ?page ignored or past the end
                break
            page_ids |= ids
            skipped += unpriced
            added = 0
            for p in products:
                if p["product_code"] in seen:
                    continue
                seen.add(p["product_code"])
                rows.append(tuik08.with_category(
                    p["name"], p["price"], classify(p["name"], label, slug),
                    category=label,
                    series=p["series"],
                    model_code=p["model_code"],
                    regular_price=p["regular_price"],
                    discount_pct=p["discount_pct"],
                    product_code=p["product_code"],
                    url=p["url"],
                ))
                added += 1
            log.info("%s page %d: %d priced cards, %d without price, %d new (total %d)",
                     slug, page, len(products), unpriced, added, len(rows))
            if not products and not unpriced:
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
    log.info("Saved %d products (%d cards without price skipped) to %s; %s", len(rows), skipped, OUTPUT_FILE,
             blockwait.summary())


if __name__ == "__main__":
    main()
