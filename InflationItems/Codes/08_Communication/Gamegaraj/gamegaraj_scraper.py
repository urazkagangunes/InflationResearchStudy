"""
Game Garaj (gamegaraj.com) scraper.

gamegaraj.com is a server-rendered shop (own platform, Cloudflare CDN). It has no public JSON API, but
every category page embeds two machine-readable copies of its product list, which the scraper reads
instead of the visible cards:

    GET /<category-path>/?page=N          (1-based, 24 products per page)

    <script type="application/ld+json"> ... "mainEntity": [{"@type": "ItemList", "numberOfItems": 464,
        "itemListElement": [{"item": {"url", "name", "sku", "offers": {"price", "availability"}}}, ...]}]
    var ga4Data = {"ecommerce": {"items": [{"item_id" (= sku), "item_name", "item_brand",
        "item_category", "price", "discount", "in_stock"}, ...]}};

``numberOfItems`` is the category's total, so the page count is ceil(total / 24). A parent category
lists the products of all its children (``bilgisayar-parcalari/`` = 464). Out-of-stock products stay in
the list with ``in_stock: false`` and a price. (Live-checked 2026-12-18 from a Turkish home IP with
curl_cffi: no challenge, ~0.2-0.5 s per page.)

``--all-categories`` reads ``/categories.xml`` (the category sitemap) and walks every category whose
parent is not itself in the list (so each product is fetched about once), skipping brand pages
(``markalar/``). ``/products.xml`` listed 1,595 product URLs on 2026-12-18.

Output: InflationItems/Datas/08_Communication/Gamegaraj/gamegaraj_YYYY-MM-DD.csv
"""

import argparse
import csv
import json
import logging
import math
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

BASE_URL = "https://www.gamegaraj.com"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
PER_PAGE = 24
DEFAULT_MAX_PAGES = 0  # 0 = every page; the whole site is ~1,600 products
CATEGORY_SITEMAP = BASE_URL + "/categories.xml"

# (path, label). Top-level product categories from /categories.xml (2026-12-18). The whole shop is
# PC / gaming hardware, so the TÜİK 08 default is every product category; only campaign pages,
# "en çok satanlar" and brand pages (which repeat the same products) are left out. The sitemap's
# "bilgisayar/*" categories (oyun / masaüstü / all-in-one) answer HTTP 500 and are not in the site menu.
CATEGORIES = [
    ("laptop/", "Laptop"),
    ("oem-paketler/", "OEM Paketler"),
    ("bilgisayar-parcalari/", "Bilgisayar Parçaları"),
    ("cevre-birimleri/", "Çevre Birimleri"),
    ("oyuncu-ekipmanlari/", "Oyuncu Ekipmanları"),
    ("oyuncu-monitoru/", "Oyuncu Monitörü"),
]

# Game Garaj's own top category (GA4 ``item_category``). "OEM Paketler" are complete desktop builds
# (CPU, GPU, RAM, SSD, cooler, PSU and case in one product, e.g. "Hypernova 5F - RTX5070"), so they count as
# computers. Prebuilt PCs list their parts in the name, which the name rule reads as a peripheral, so in
# these categories only an accessory verdict beats the site. "Bilgisayar Parçaları" (components)
# are peripherals unless the name says accessory. Çevre Birimleri / Oyuncu Ekipmanları are classified by
# name (monitors, mice, headsets, gaming chairs, software, ...).
SITE_CODES = {
    "laptop": tuik08.COMPUTER,
    "oem paketler": tuik08.COMPUTER,
    "bilgisayar parçaları": tuik08.PERIPHERALS,
}
# tuik08.classify also answers "0" for names it does not recognise ("Corvex 5F - RTX5060Ti"), so only an
# accessory verdict from the name beats the site category.
_NAME_WINS = {tuik08.ACCESSORIES}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "gamegaraj_category", "brand", "regular_price", "discount", "in_stock", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Gamegaraj")
OUTPUT_FILE = os.path.join(data_dir, f"gamegaraj_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("gamegaraj")

_LD_RX = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
_GA4_RX = re.compile(r"var ga4Data = (\{.*?\});\s", re.S)
_LOC_RX = re.compile(r"<loc>https://www\.gamegaraj\.com/([^<]*)</loc>")


def fetch_page(session, path, page):
    """Returns the HTML of one category page, or None after all retries fail."""
    url = f"{BASE_URL}/{path}"
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params={"page": page} if page > 1 else None, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{path} page {page}: HTTP {r.status_code}",
                                                       r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code in (404, 500):  # dead categories in the sitemap answer 500 every time
                log.warning("%s: HTTP %d, category path may have changed", path, r.status_code)
                return None
            if r.status_code == 429:
                log.error("%s: 429 Too Many Requests, stopping", path)
                sys.exit(2)
            r.raise_for_status()
            if "application/ld+json" not in r.text:
                raise ValueError("no ld+json in the page (challenge page?)")
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors, challenge pages
            log.warning("%s page %d attempt %d/%d failed: %s", path, page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def num(value):
    try:
        return round(float(value), 2) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


def parse_page(html):
    """(ItemList products, GA4 items by sku, numberOfItems) of one category page."""
    items, total = [], None
    for raw in _LD_RX.findall(html):
        try:
            data = json.loads(raw)
        except ValueError:
            continue
        for entity in (data.get("mainEntity") or []) if isinstance(data, dict) else []:
            if isinstance(entity, dict) and entity.get("@type") == "ItemList":
                total = entity.get("numberOfItems")
                items += [e.get("item") or {} for e in entity.get("itemListElement") or []]
    ga4 = {}
    m = _GA4_RX.search(html)
    if m:
        try:
            for it in json.loads(m.group(1)).get("ecommerce", {}).get("items") or []:
                ga4[str(it.get("item_id"))] = it
        except ValueError:
            pass
    return items, ga4, total


def classify(name, site_category, label):
    top = (site_category.split(" / ")[0] or label).strip().lower()
    site = SITE_CODES.get(top)
    if site and tuik08.classify(name, top) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, "" if site else top)


def to_row(item, ga4, label):
    sku = str(item.get("sku") or "")
    g = ga4.get(sku, {})
    name = " ".join(str(item.get("name") or g.get("item_name") or "").split())
    offers = item.get("offers") or {}
    price = num(offers.get("price"))
    if price is None:
        price = num(g.get("price"))
    discount = num(g.get("discount")) or 0.0
    site_category = " / ".join(str(g.get(k)) for k in ("item_category", "item_category2", "item_category3")
                               if g.get(k))
    if "in_stock" in g:
        in_stock = bool(g["in_stock"])
    else:
        in_stock = str(offers.get("availability", "")).endswith("InStock")
    url = (item.get("url") or "").replace("http://", "https://", 1)
    return tuik08.with_category(
        name, price, classify(name, site_category, label),
        category=label,
        gamegaraj_category=site_category,
        brand=g.get("item_brand") or (item.get("brand") or {}).get("name") or "",
        regular_price=round(price + discount, 2) if price is not None else None,
        discount=discount,
        in_stock=in_stock,
        product_code=sku,
        url=url,
    )


def all_categories(session):
    """Categories from /categories.xml whose parent is not listed too (parents include their children)."""
    while True:  # only a block (403/429/503, challenge) repeats this request, after a wait
        r = session.get(CATEGORY_SITEMAP, timeout=REQUEST_TIMEOUT)
        if not (blockwait.blocked(r) and blockwait.wait(f"category sitemap: HTTP {r.status_code}", r.headers.get("Retry-After"))):
            break
    r.raise_for_status()
    paths = [p for p in dict.fromkeys(_LOC_RX.findall(r.text))
             if p.strip("/") and not p.startswith("markalar/")]
    listed = set(paths)
    roots = [p for p in paths if not any(p != q and p.startswith(q) for q in listed)]
    known = dict(CATEGORIES)
    return [(p, known.get(p, p.strip("/").split("/")[-1].replace("-", " ").title())) for p in roots]


def main():
    parser = argparse.ArgumentParser(description="Game Garaj scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this category path, e.g. laptop/ (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every category of the site (category sitemap, incl. campaign pages)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:  # home page first, like a visitor (also picks up the Cloudflare cookie)
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)

    base = all_categories(session) if args.all_categories else CATEGORIES
    if args.all_categories:
        log.info("category sitemap: %d top categories", len(base))
    categories = [c for c in base if not args.category or c[0] in args.category]
    categories += [(p, p) for p in args.category if p not in {c[0] for c in base}]

    rows, seen, failed, listed = [], set(), [], 0
    for path, label in categories:
        page, pages = 1, 1
        while page <= pages:
            if args.max_pages and page > args.max_pages:
                break
            html = fetch_page(session, path, page)
            if html is None:
                failed.append(f"{path} page {page}")
                break
            items, ga4, total = parse_page(html)
            if page == 1:
                pages = max(1, math.ceil((total or 0) / PER_PAGE))
                listed += total or 0
                log.info("%s: %s products, %d pages", path, total, pages)
            if not items:
                break
            added = 0
            for item in items:
                row = to_row(item, ga4, label)
                key = row["product_code"] or row["url"]
                if not key or key in seen or not row["product_name"] or not row["price"]:
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d items, %d new (total %d)", path, page, pages, len(items), added, len(rows))
            if args.limit and len(rows) >= args.limit:
                break
            page += 1
            blockwait.pause(*PAGE_DELAY)
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break
        blockwait.pause(*PAGE_DELAY)

    log.info("category counters add up to %d products", listed)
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
    log.info("Saved %d products (%d in stock) to %s; %s", len(rows), sum(r["in_stock"] for r in rows), OUTPUT_FILE,
             blockwait.summary())


if __name__ == "__main__":
    main()
