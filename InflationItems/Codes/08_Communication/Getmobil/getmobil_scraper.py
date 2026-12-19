"""
Getmobil (getmobil.com) scraper: refurbished (yenilenmiş) phones, watches, computers / tablets, and
new accessories.

Getmobil is a Next.js (app router) site whose JSON lives under ``/api/``, which robots.txt disallows,
so this scraper does not call it. The model cards themselves are rendered on the client, but every
category page embeds the cards of that page as schema.org JSON-LD
(``<script type="application/ld+json">`` with an ``@graph`` of ``Product`` / ``Brand`` / ``ProductGroup``):

    GET /satin-al/<category>/?pageNumber=N        (1-based, 12 items per page)

Each ``Product`` has ``name`` ("Yenilenmiş Apple iPhone 15"), ``url`` (one variant,
``.../<slug>-<id>/``), ``brand`` (@id of a ``Brand`` node) and, when in stock, ``offers`` =
``AggregateOffer`` with ``lowPrice`` (the lowest offer of the model across sellers, conditions and
storage sizes) and ``itemCondition`` (Refurbished / Used / New). A product without ``offers`` is out of
stock and skipped. The page total comes from ``"totalCount":N`` in the Next.js flight data ("286 model",
"14336 ürün"). Checked live 2026-12-18.

Phones, watches and computers are one row per model (``price`` = the model's lowest offer, not one
fixed configuration); accessories are one row per product. Getmobil is a marketplace.

The site menu has exactly the four categories below, all TÜİK 08, so the default run is the whole
site; ``--all-categories`` is accepted for the common CLI and changes nothing.

Output: InflationItems/Datas/08_Communication/Getmobil/getmobil_YYYY-MM-DD.csv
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

BASE_URL = "https://getmobil.com"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
PER_PAGE = 12

# (path, label). The site's header menu (2026-12-18).
CATEGORIES = [
    ("/satin-al/cep-telefonu/", "Cep Telefonu"),
    ("/satin-al/akilli-saat-ve-bileklik/akilli-saat/", "Akıllı Saat"),
    ("/satin-al/bilgisayar-tablet/", "Bilgisayar & Tablet"),
    ("/satin-al/aksesuar/", "Aksesuar"),
]

# Site category -> TÜİK code; the name rule wins when it says accessory / peripheral / not-in-basket.
# "Aksesuar" is classified by name (and its sub-category in the URL) only.
SITE_CODES = {
    "/satin-al/cep-telefonu/": tuik08.MOBILE_PHONE,
    "/satin-al/akilli-saat-ve-bileklik/akilli-saat/": tuik08.OTHER_DEVICES,
    "/satin-al/bilgisayar-tablet/": tuik08.COMPUTER,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

CONDITIONS = {"RefurbishedCondition": "yenilenmiş", "UsedCondition": "yenilenmiş", "NewCondition": "sıfır"}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + ["category", "site_category", "brand", "condition", "in_stock", "product_code", "url"]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Getmobil")
OUTPUT_FILE = os.path.join(data_dir, f"getmobil_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("getmobil")

LD_RE = re.compile(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', re.S)
TOTAL_RE = re.compile(r'totalCount\\?"\s*:\s*(\d+)')


def fetch_page(session, path, page):
    """Returns the HTML of ``<path>?pageNumber=N`` or None after all retries fail."""
    url = BASE_URL + path
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params={"pageNumber": page} if page > 1 else None, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{path} page {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("%s: 404, category path may have changed", path)
                return None
            if r.status_code == 429:
                log.error("429 Too Many Requests, stopping")
                sys.exit(2)
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors, 5xx
            log.warning("%s page %d attempt %d/%d failed: %s", path, page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def parse(html):
    """([Product nodes], {brand @id: name}, total or None) from the page's JSON-LD."""
    products, brands = [], {}
    for block in LD_RE.findall(html):
        try:
            data = json.loads(block)
        except ValueError:
            continue
        for node in data.get("@graph", []) if isinstance(data, dict) else []:
            kind = node.get("@type")
            if kind == "Product":
                products.append(node)
            elif kind == "Brand":
                brands[node.get("@id")] = node.get("name", "")
    m = TOTAL_RE.search(html)
    return products, brands, int(m.group(1)) if m else None


def classify(name, hint, path):
    site = SITE_CODES.get(path)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def to_row(node, brands, label, path):
    name = " ".join((node.get("name") or "").split())
    offers = node.get("offers") or {}
    try:
        price = round(float(offers.get("lowPrice")), 2)
    except (TypeError, ValueError):
        price = None
    url = node.get("url") or ""
    rel = re.sub(r"^https://(?:www\.)?getmobil\.com", "", url)
    site_cat = rel[len(path):].split("/")[0] if rel.startswith(path) else ""  # aksesuar/<sub>/..., cep-telefonu/<brand>/...
    code = re.search(r"-(\d+)/?$", url)
    hint = f"{label} {site_cat.replace('-', ' ')}"
    return price, tuik08.with_category(
        name, price, classify(name, hint, path),
        category=label,
        site_category=site_cat,
        brand=brands.get((node.get("brand") or {}).get("@id"), ""),
        condition=CONDITIONS.get(str(offers.get("itemCondition", "")).rsplit("/", 1)[-1], ""),
        in_stock=str(offers.get("availability", "")).endswith("InStock"),
        product_code=code.group(1) if code else "",
        url=url,
    )


def main():
    parser = argparse.ArgumentParser(description="Getmobil scraper (JSON-LD on category pages)")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=0,
                        help=f"Pages ({PER_PAGE} items each) per category, 0 = all (default)")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this path, e.g. /satin-al/cep-telefonu/ (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole site (same as the default: the site has only the four 08 categories)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(p, p) for p in args.category if p not in {c[0] for c in CATEGORIES}]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page: %s", e)
    blockwait.pause(*PAGE_DELAY)

    rows, seen, failed, no_price, totals = [], set(), [], 0, {}
    for path, label in categories:
        page, pages = 1, None
        while pages is None or page <= pages:
            html = fetch_page(session, path, page)
            if html is None:
                failed.append(f"{path} page {page}")
                break
            products, brands, total = parse(html)
            if pages is None:
                totals[path] = total
                pages = math.ceil(total / PER_PAGE) if total else 1
                if args.max_pages:
                    pages = min(pages, args.max_pages)
                log.info("%s: %s items, %d pages", path, total, pages)
            added = 0
            for node in products:
                price, row = to_row(node, brands, label, path)
                key = row["product_code"] or row["url"]
                if not row["product_name"] or key in seen:
                    continue
                if price is None:
                    no_price += 1
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d items, %d new (total %d)", path, page, pages, len(products), added, len(rows))
            if not products:
                break
            if args.limit and len(rows) >= args.limit:
                break
            page += 1
            blockwait.pause(*PAGE_DELAY)
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break
        blockwait.pause(*PAGE_DELAY)

    log.info("site counters: %s", ", ".join(f"{k}={v}" for k, v in totals.items()))
    if failed:
        log.warning("failed requests: %s", ", ".join(failed))
    if no_price:
        log.info("%d out-of-stock items (no price) skipped", no_price)
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d rows to %s; %s", len(rows), OUTPUT_FILE, blockwait.summary())


if __name__ == "__main__":
    main()
