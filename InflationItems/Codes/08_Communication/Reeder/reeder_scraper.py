"""
Reeder (reeder.com.tr) scraper.

reeder.com.tr is a Shopify store, so the whole catalogue is on Shopify's public JSON:

    GET https://reeder.com.tr/products.json?limit=250&page=N

``{"products": [...]}``, pages are 1-based, at most 250 products each; an empty list means the end.
Every product has ``variants`` (colour / memory) with their own ``price``, ``compare_at_price``,
``sku`` and ``available``; one CSV row per variant. (checked 2026-12-18 in a browser.)

The shop sells Reeder's own phones, tablets, laptops and accessories plus some resold goods (Apple,
Sony, game consoles, coffee machines, books ...). ``product_type`` is the shop's own category; the
types in ``SKIP_TYPES`` (books, small home appliances, vehicles) are left out, ``TYPE_CODES`` maps
device types to a TÜİK item and everything else is classified by name.

Output: InflationItems/Datas/08_Communication/Reeder/reeder_YYYY-MM-DD.csv
"""

import argparse
import csv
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

BASE_URL = "https://reeder.com.tr"
PAGE_SIZE = 250  # Shopify's maximum for products.json
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)
DEFAULT_MAX_PAGES = 40

# product_type (normalized with tuik08._norm) -> TÜİK item. Checked against 2026-12-18 data
# ("cep telefonu", "Powerbank", "hoparlör", ...); unknown types are classified by name.
TYPE_CODES = [
    ("cep telefon", tuik08.MOBILE_PHONE),
    ("tablet", tuik08.COMPUTER),
    ("laptop", tuik08.COMPUTER),
    ("notebook", tuik08.COMPUTER),
    ("bilgisayar", tuik08.COMPUTER),
    ("televizyon", tuik08.TELEVISION),
    ("kulaklik", tuik08.AUDIO_VIDEO),
    ("hoparlor", tuik08.AUDIO_VIDEO),
    ("akilli saat", tuik08.OTHER_DEVICES),
    ("powerbank", tuik08.ACCESSORIES),
    ("aksesuar", tuik08.ACCESSORIES),
]
# product_type values outside division 08 (books, small home appliances, vehicles).
SKIP_TYPES = {"kitap", "kahve makinesi", "supurge", "fan", "araba", "scooter"}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "brand", "regular_price", "in_stock", "product_code", "variant", "product_id", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Reeder")
OUTPUT_FILE = os.path.join(data_dir, f"reeder_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("reeder")


def fetch_page(session, page):
    """Returns the product list of one page, or None after all retries fail."""
    url = f"{BASE_URL}/products.json"
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params={"limit": PAGE_SIZE, "page": page},
                            headers={"Referer": BASE_URL + "/"}, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"products.json page {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 429:
                # Shopify answered 429 to products.json without a prior home-page visit (2026-12-18);
                # still rate limited after the block waits above: stop.
                log.error("page %d: HTTP 429 (rate limited), stopping", page)
                return None
            r.raise_for_status()
            data = r.json()
            if not isinstance(data, dict) or "products" not in data:
                raise ValueError("no 'products' key (HTML or challenge page?)")
            blockwait.ok()
            return data["products"] or []
        except Exception as e:  # curl_cffi errors, JSON errors
            log.warning("page %d attempt %d/%d failed: %s", page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def num(value):
    try:
        return round(float(value), 2) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


def norm(text):
    return tuik08._norm(text).strip()


def classify(name, product_type):
    t = norm(product_type)
    site = next((code for key, code in TYPE_CODES if key in t), None)
    if site and tuik08.classify(name, product_type) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, product_type)


def to_rows(p):
    title = (p.get("title") or "").strip()
    product_type = (p.get("product_type") or "").strip()
    handle = p.get("handle") or ""
    rows = []
    for v in p.get("variants") or []:
        variant = (v.get("title") or "").strip()
        name = title if variant in ("", "Default Title") else f"{title} {variant}"
        price = num(v.get("price"))
        compare = num(v.get("compare_at_price"))
        rows.append(tuik08.with_category(
            name, price, classify(name, product_type),
            category=product_type,
            brand=p.get("vendor") or "",
            regular_price=compare if compare and price is not None and compare > price else price,
            in_stock=bool(v.get("available")),
            product_code=v.get("sku") or "",
            variant="" if variant == "Default Title" else variant,
            product_id=p.get("id") or "",
            url=f"{BASE_URL}/products/{handle}?variant={v.get('id')}" if handle else "",
        ))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Reeder scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many rows (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages of {PAGE_SIZE} products, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--all-types", action="store_true", help="Keep SKIP_TYPES products too")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole store: every product type (= --all-types) and no page cap")
    args = parser.parse_args()
    if args.all_categories:
        args.all_types, args.max_pages = True, 0
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:  # home page first (products.json alone got HTTP 429 on 2026-12-18)
        while True:
            hr = session.get(BASE_URL + "/", headers={"Accept": "text/html,application/xhtml+xml,*/*;q=0.8"},
                             timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
        blockwait.pause(*PAGE_DELAY)
    except Exception as e:
        log.warning("home page failed: %s", e)

    rows, seen, skipped, failed = [], set(), 0, False
    page = 1
    while not args.max_pages or page <= args.max_pages:
        products = fetch_page(session, page)
        if products is None:
            failed = True
            break
        if not products:
            break
        added = 0
        for p in products:
            if not args.all_types and norm(p.get("product_type") or "") in SKIP_TYPES:
                skipped += 1
                continue
            for row in to_rows(p):
                key = (row["product_id"], row["variant"], row["product_code"])
                if key in seen or not row["product_name"] or row["price"] is None:
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
        log.info("page %d: %d products, %d new rows (total %d)", page, len(products), added, len(rows))
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break
        if len(products) < PAGE_SIZE:
            break
        page += 1
        blockwait.pause(*PAGE_DELAY)

    if failed:
        log.warning("page %d failed after %d attempts", page, RETRY_COUNT)
    if skipped:
        log.info("skipped %d products of types %s", skipped, ", ".join(sorted(SKIP_TYPES)))
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d rows (%d in stock) to %s; %s", len(rows), sum(r["in_stock"] for r in rows), OUTPUT_FILE,
             blockwait.summary())


if __name__ == "__main__":
    main()
