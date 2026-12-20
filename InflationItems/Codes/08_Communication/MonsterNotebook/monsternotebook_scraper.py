"""
Monster Notebook (monsternotebook.com.tr) scraper.

monsternotebook.com.tr is an old ASP.NET storefront. Its XHR endpoints (``Page/Get``,
``Widget/Get``) are disallowed in robots.txt and were not worked out, but every category page is
server-rendered with the full product cards:

    GET /<category>/?page=N        (1-based, 24 cards per page)

Each card is ``<li data-compare-group=".." data-product-id=".." data-stock-barcode-id=".." ...>``
with the name in ``h3.product_names_box``, the selling price in ``.card-price p`` ("71.299,00 TL"),
the old price (if discounted) in ``.card-price-first`` and a "GELİNCE HABER VER" (stock-alert)
button instead of "SEPETE EKLE" when the product is out of stock. The hidden ``.ems-paging`` list
gives the page count (``data-pageIndex``).

The site sells only its own laptops/desktops plus gaming peripherals and accessories (~245
product URLs in sitemap-products.xml, 2026-12-18), so the default top categories already cover
the whole catalogue. ``--all-categories`` additionally walks every category in
sitemap-categories.xml (~100 filter/landing categories, mostly overlapping) as a completeness check.

The pages contain a "captcha" string only as part of a login form widget; no challenge was served
to curl_cffi (checked 2026-12-18).

Output: InflationItems/Datas/08_Communication/MonsterNotebook/monsternotebook_YYYY-MM-DD.csv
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

BASE_URL = "https://www.monsternotebook.com.tr"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)
DEFAULT_MAX_PAGES = 50

# Top menu categories (home page navigation, 2026-12-18). Together they hold every product.
CATEGORIES = [
    ("laptop", "Laptop"),
    ("masaustu-bilgisayarlar", "Masaüstü Bilgisayarlar"),
    ("oyuncu-ekipmanlari", "Oyuncu Ekipmanları"),
    ("aksesuarlar", "Aksesuarlar"),
]

# data-compare-group -> TÜİK code (the site's own product type). Others are classified by name.
SITE_CODES = {
    "Notebook": tuik08.COMPUTER,
    "Desktop": tuik08.COMPUTER,
    "Monitor": tuik08.PERIPHERALS,
    "Gaming Mouse": tuik08.PERIPHERALS,
    "Gaming Keyboard": tuik08.PERIPHERALS,
    "Gaming Mousepad": tuik08.PERIPHERALS,
    "Gaming Headset": tuik08.AUDIO_VIDEO,
}
OWN_GROUPS = {"Notebook", "Desktop"}
OWN_LINES = re.compile(r"(?i)(monster|abra|tulpar|semruk|huma|markut|aryond)\b")

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "product_group", "brand", "regular_price", "in_stock", "product_id",
    "stock_barcode_id", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "MonsterNotebook")
OUTPUT_FILE = os.path.join(data_dir, f"monsternotebook_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("monsternotebook")

CARD_SPLIT = re.compile(r'<li data-compare-group=')
RE_PRICE = re.compile(r'<p class="fs-24[^"]*">\s*([\d\.,]+)\s*TL')
RE_OLD = re.compile(r'card-price-first[^>]*>\s*([\d\.,]+)\s*TL')
RE_NAME = re.compile(r'class="product_names_box[^"]*">(.*?)</h3>', re.S)
RE_URL = re.compile(r'<a class="stretched-link" href="([^"]+)"')
RE_PAGES = re.compile(r'data-pageIndex="(\d+)"')
REQUEST_TIMES = []


def get(session, url, params=None):
    """GET with retries; returns the text or None. Waits on a block (blockwait), stops the run on a 429
    that outlasts the block-wait budget."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            t = time.time()
            r = session.get(url, params=params, timeout=REQUEST_TIMEOUT)
            REQUEST_TIMES.append(time.time() - t)
            if blockwait.blocked(r) and blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 429:
                log.error("429 Too Many Requests at %s, stopping", url)
                sys.exit(2)
            if r.status_code == 404:
                log.warning("%s: 404", url)
                return None
            r.raise_for_status()
            blockwait.ok()
            return r.content.decode("utf-8", "replace")
        except SystemExit:
            raise
        except Exception as e:
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tl(text):
    try:
        return round(float(text.replace(".", "").replace(",", ".")), 2)
    except (AttributeError, ValueError):
        return None


def attr(card, name):
    m = re.search(name + r'="([^"]*)"', card)
    return m.group(1) if m else ""


def parse_cards(page_html, label):
    rows = []
    for raw in CARD_SPLIT.split(page_html)[1:]:
        group = raw.split('"', 2)[1] if raw.startswith('"') else ""
        m = RE_NAME.search(raw)
        if not m:
            continue
        name = re.sub(r"<br\s*/?>", " ", m.group(1))
        name = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", name))).strip()
        pm = RE_PRICE.search(raw)
        price = tl(pm.group(1)) if pm else tl(attr(raw, "data-mn-price"))
        om = RE_OLD.search(raw)
        um = RE_URL.search(raw)
        url = um.group(1) if um else ""
        stock_part = raw[: um.start()] if um else raw
        if group in OWN_GROUPS or OWN_LINES.match(name):
            brand = "Monster"
        else:
            brand = name.split(" ")[0] if name else ""
        hint = f"{group} {label}"
        site = SITE_CODES.get(group)
        code = site if site and tuik08.classify(name, hint) not in {tuik08.ACCESSORIES} \
            else tuik08.classify_any(name, hint)
        rows.append(tuik08.with_category(
            name, price, code,
            category=label,
            product_group=group,
            brand=brand,
            regular_price=tl(om.group(1)) if om else price,
            in_stock="stock-alert" not in stock_part,
            product_id=attr(raw, "data-product-id"),
            stock_barcode_id=attr(raw, "data-stock-barcode-id"),
            url=(BASE_URL + url) if url.startswith("/") else url,
        ))
    return rows


def sitemap_categories(session):
    text = get(session, BASE_URL + "/sitemap-categories.xml") or ""
    slugs = []
    for loc in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", text):
        path = loc.replace(BASE_URL, "").strip("/")
        if path:
            slugs.append(path)
    return slugs


def main():
    parser = argparse.ArgumentParser(description="Monster Notebook scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages (24 products each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this category path, e.g. laptop or oyuncu-mouse (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Also walk every category listed in sitemap-categories.xml")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    if get(session, BASE_URL + "/") is None:
        log.warning("home page failed")

    if args.category:
        labels = dict(CATEGORIES)
        categories = [(s.strip("/"), labels.get(s.strip("/"), s.strip("/"))) for s in args.category]
    else:
        categories = list(CATEGORIES)
        if args.all_categories:
            known = {c[0] for c in categories}
            categories += [(s, s) for s in sitemap_categories(session) if s not in known]

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        page, last_page = 1, None
        while True:
            if args.max_pages and page > args.max_pages:
                break
            if last_page is not None and page > last_page:
                break
            blockwait.pause(*PAGE_DELAY)
            text = get(session, f"{BASE_URL}/{slug}/", params={"page": page} if page > 1 else None)
            if text is None:
                failed.append(f"{slug} page {page}")
                break
            pages = [int(p) for p in RE_PAGES.findall(text)]
            last_page = max(pages) if pages else 1
            products = parse_cards(text, label)
            if not products:
                break
            added = 0
            for row in products:
                key = row["product_id"] or row["url"]
                if key in seen or not row["product_name"] or row["price"] is None:
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d cards, %d new (total %d)", slug, page, last_page, len(products), added, len(rows))
            page += 1
            if args.limit and len(rows) >= args.limit:
                break
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break

    if failed:
        log.warning("failed requests: %s", ", ".join(failed))
    if REQUEST_TIMES:
        log.info("%d requests, avg %.2f s", len(REQUEST_TIMES), sum(REQUEST_TIMES) / len(REQUEST_TIMES))
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products (%d in stock) to %s; %s", len(rows), sum(r["in_stock"] for r in rows), OUTPUT_FILE,
             blockwait.summary())


if __name__ == "__main__":
    main()
