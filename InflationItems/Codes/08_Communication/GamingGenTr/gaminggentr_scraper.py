"""
Gaming.gen.tr scraper.

gaming.gen.tr is a WordPress / WooCommerce shop. Its HTML pages (and robots.txt, sitemap.xml)
answer every non-browser client with a 403 "Checking your browser" proof-of-work page; this
scraper does NOT solve that page. The shop's public WooCommerce Store API, which the site's own
block-based pages call, is served without the challenge:

    GET /wp-json/wc/store/v1/products?per_page=100&page=N[&category=<id>]

It returns a JSON list of products and the headers ``X-WP-Total`` / ``X-WP-TotalPages``
(2026-12-18: 4138 products, 42 pages of 100). Prices are strings in minor units
(``"11299900"`` = 112.999,00 TL, ``currency_minor_unit`` = 2). The ``_fields`` parameter is refused
by the server (nginx 403), so every page carries full product objects (~3 MB / 100 products,
~8 s per request).

Out-of-stock products usually have price ``"0"``; composite products (ready-built PC bundles,
"Tavsiye Sistemler") always have price ``"0"`` in this API. Rows without a price are skipped.

The whole shop is computer hardware, so the default run and ``--all-categories`` both read the
whole catalogue; ``--category`` (slug or id from /wp-json/wc/store/v1/products/categories)
narrows it down.

Output: InflationItems/Datas/08_Communication/GamingGenTr/gaminggentr_YYYY-MM-DD.csv
"""

import argparse
import csv
import html
import logging
import os
import sys
import time
from datetime import datetime

from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://www.gaming.gen.tr"
API_URL = BASE_URL + "/wp-json/wc/store/v1"
PER_PAGE = 100
REQUEST_TIMEOUT = 90
RETRY_COUNT = 4
BACKOFF = 5  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)

# Site categories whose products are one TÜİK item; the name rule still wins when it says
# accessory / peripheral / not-in-basket (same approach as Teknosa).
SITE_CODES = {
    "Gaming Laptop": tuik08.COMPUTER, "Laptop": tuik08.COMPUTER, "Premium Laptop": tuik08.COMPUTER,
    "Ai Laptop": tuik08.COMPUTER, "Masaüstü Bilgisayar": tuik08.COMPUTER, "All-in-One Bilgisayar": tuik08.COMPUTER,
    "Mini Bilgisayar": tuik08.COMPUTER, "Ai Mini PC": tuik08.COMPUTER, "iPad": tuik08.COMPUTER, "Tablet": tuik08.COMPUTER,
    "Monitör": tuik08.PERIPHERALS, "Gaming Monitör": tuik08.PERIPHERALS, "Taşınabilir Monitör": tuik08.PERIPHERALS,
    "Klavye": tuik08.PERIPHERALS, "Mouse": tuik08.PERIPHERALS, "Klavye - Mouse Set": tuik08.PERIPHERALS,
    "Kulaklık": tuik08.AUDIO_VIDEO, "Ses Sistemleri": tuik08.AUDIO_VIDEO, "Projeksiyon": tuik08.AUDIO_VIDEO,
    "Akıllı Saat": tuik08.OTHER_DEVICES, "TV": tuik08.TELEVISION,
    # PC components: peripherals in tuik08 (stops "ASUS TUF Gaming ... Anakart" becoming a laptop)
    "Bilgisayar Bileşenleri": tuik08.PERIPHERALS, "Anakart": tuik08.PERIPHERALS, "Ekran Kartı": tuik08.PERIPHERALS,
    "İşlemci": tuik08.PERIPHERALS, "RAM Bellek": tuik08.PERIPHERALS, "SSD": tuik08.PERIPHERALS,
    "Hard Disk": tuik08.PERIPHERALS, "Güç Kaynağı - PSU": tuik08.PERIPHERALS, "Ai Ekran Kartı": tuik08.PERIPHERALS,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "application/json, */*;q=0.1",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "brand", "regular_price", "sale_price", "on_sale", "in_stock", "product_type",
    "product_id", "sku", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "GamingGenTr")
OUTPUT_FILE = os.path.join(data_dir, f"gaminggentr_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("gaminggentr")


def get_json(session, path, params):
    """Returns (decoded JSON, headers) or (None, None) after all retries fail."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(API_URL + path, params=params, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{path}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 429:
                log.error("429 Too Many Requests, stopping")
                sys.exit(2)
            r.raise_for_status()
            data = r.json()
            if not isinstance(data, list):
                raise ValueError("not a JSON list (challenge page?)")
            blockwait.ok()
            return data, r.headers
        except SystemExit:
            raise
        except Exception as e:
            log.warning("%s %s attempt %d/%d failed: %s", path, params, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None, None


def money(value, minor):
    try:
        v = int(value) / (10 ** minor)
    except (TypeError, ValueError):
        return None
    return round(v, 2) if v > 0 else None


def classify(name, cats):
    hint = " ".join(cats)
    for c in cats:
        site = SITE_CODES.get(c.replace("–", "-"))
        if site and tuik08.classify(name, hint) not in _NAME_WINS:
            return site
    return tuik08.classify_any(name, hint)


def to_row(p):
    name = html.unescape(p.get("name") or "").strip()
    prices = p.get("prices") or {}
    minor = int(prices.get("currency_minor_unit") or 2)
    price = money(prices.get("price"), minor)
    cats = [html.unescape(c.get("name") or "") for c in p.get("categories") or [] if not (c.get("slug") or "").startswith("zz-")]
    brands = [html.unescape(b.get("name") or "") for b in p.get("brands") or []]
    return tuik08.with_category(
        name, price, classify(name, cats),
        category=" | ".join(cats),
        brand=", ".join(brands),
        regular_price=money(prices.get("regular_price"), minor),
        sale_price=money(prices.get("sale_price"), minor),
        on_sale=bool(p.get("on_sale")),
        in_stock=bool(p.get("is_in_stock")),
        product_type=p.get("type") or "",
        product_id=p.get("id") or "",
        sku=p.get("sku") or "",
        url=p.get("permalink") or "",
    )


def resolve_categories(session, wanted):
    """Maps category slugs / names / ids given on the command line to Store API category ids."""
    cats, page = [], 1
    while True:
        data, headers = get_json(session, "/products/categories", {"per_page": 100, "page": page})
        if not data:
            break
        cats += data
        if page >= int((headers or {}).get("x-wp-totalpages") or 1):
            break
        page += 1
        blockwait.pause(*PAGE_DELAY)
    ids = []
    for w in wanted:
        hit = [c for c in cats if str(c.get("id")) == w or c.get("slug") == w or html.unescape(c.get("name") or "") == w]
        if not hit:
            log.warning("unknown category %r", w)
        ids += [(str(c["id"]), html.unescape(c["name"]), c.get("count")) for c in hit]
    return ids


def main():
    parser = argparse.ArgumentParser(description="Gaming.gen.tr scraper (WooCommerce Store API)")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=0,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all (default)")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this category slug, name or id, e.g. gaming-laptop (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole catalogue (same as the default: the shop sells only computer hardware)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    # The HTML home page only returns the browser challenge (403), so the "home page first" visit
    # goes to the API index instead.
    try:
        while True:
            hr = session.get(BASE_URL + "/wp-json/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"API index: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("API index failed: %s", e)

    scopes = resolve_categories(session, args.category) if args.category and not args.all_categories else [(None, "", None)]
    rows, seen, failed, skipped = [], set(), [], 0
    for cat_id, cat_name, _ in scopes:
        page, total_pages = 1, None
        while True:
            if args.max_pages and page > args.max_pages:
                break
            if total_pages is not None and page > total_pages:
                break
            params = {"per_page": PER_PAGE, "page": page}
            if cat_id:
                params["category"] = cat_id
            blockwait.pause(*PAGE_DELAY)
            data, headers = get_json(session, "/products", params)
            if data is None:
                failed.append(f"{cat_name or 'all'} page {page}")
                break
            if total_pages is None:
                total_pages = int(headers.get("x-wp-totalpages") or 0)
                log.info("%s: %s products, %d pages", cat_name or "whole shop", headers.get("x-wp-total"), total_pages)
            if not data:
                break
            added = 0
            for p in data:
                row = to_row(p)
                key = row["product_id"] or row["url"]
                if key in seen:
                    continue
                seen.add(key)
                if not row["product_name"] or row["price"] is None:
                    skipped += 1
                    continue
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d new (total %d)", cat_name or "all", page, total_pages, added, len(rows))
            page += 1
            if args.limit and len(rows) >= args.limit:
                break
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break

    if failed:
        log.warning("failed requests: %s", ", ".join(failed))
    log.info("%d products without a price skipped (out of stock or composite bundles)", skipped)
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
