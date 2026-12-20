"""
Gürgençler (gurgencler.com.tr) scraper.

gurgencler.com.tr is an Apple Premium Partner store on Magento 2. Category pages are served
normally to curl_cffi (the "captcha" string in the HTML is Magento's login-form captcha config;
no Cloudflare/Turnstile challenge was served on 2026-12-18). Every category page embeds the
products of the page for the Insider tracker as JSON:

    window.insider_object.listing = {"items": [{"id", "sku", "name", "taxonomy": [..],
        "unit_price", "unit_sale_price", "url", "stock"?}, ...]};

    GET /<category>?page=N        (1-based, fixed 24 products per page)

The total is in ``<p class="toolbar-amount">117 ürün</p>``. ``unit_sale_price`` is the price on the
card (``unit_price`` = list price before discount). ``stock`` is missing for some products that
still have a "Satın Al" button, so it is kept raw and not turned into an in-stock flag.

The store is all tech: Apple devices + a large accessories tree (cases, cables, Beats, DJI,
smart-home, a few scooters/air purifiers). The top categories below cover the whole catalogue
(~4,160 products on 2026-12-18), so the default run and ``--all-categories`` are the same.

robots.txt asks for ``Crawl-delay: 10`` and disallows URLs with ``=`` (so ``?page=N``);
the scraper honours the crawl-delay by default (10 s between requests, ~30 min for the whole store);
``--delay 1`` is only for short manual tests.

Output: InflationItems/Datas/08_Communication/Gurgencler/gurgencler_YYYY-MM-DD.csv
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

BASE_URL = "https://www.gurgencler.com.tr"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)
PAGE_SIZE = 24
DEFAULT_MAX_PAGES = 0  # all pages; the whole site is ~175 pages

# Top menu categories (2026-12-18). Together they hold every product of the store.
CATEGORIES = [
    ("iphone", "iPhone"),
    ("mac", "Mac"),
    ("ipad", "iPad"),
    ("apple-watch", "Apple Watch"),
    ("airpods", "AirPods"),
    ("tv", "TV ve Ev"),
    ("aksesuarlar", "Aksesuarlar"),
]

# Store taxonomy root (first element of "taxonomy") -> TÜİK code. Accessories and "Ev"
# (Apple TV, HomePod, remotes) are classified by name.
SITE_CODES = {
    "iphone": tuik08.MOBILE_PHONE,
    "mac": tuik08.COMPUTER,
    "ipad": tuik08.COMPUTER,
    "watch": tuik08.OTHER_DEVICES,
    "apple watch": tuik08.OTHER_DEVICES,
    "airpods": tuik08.AUDIO_VIDEO,
}
_DEVICE_CODES = {tuik08.MOBILE_PHONE, tuik08.COMPUTER, tuik08.OTHER_DEVICES}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "taxonomy", "brand", "regular_price", "stock", "sku", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Gurgencler")
OUTPUT_FILE = os.path.join(data_dir, f"gurgencler_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("gurgencler")

RE_LISTING = re.compile(r"window\.insider_object\.listing = (.*?);\s*window\.insider_object\.page", re.S)
RE_AMOUNT = re.compile(r'id="toolbar-amount"[^>]*>\s*([\d\.]+)')
APPLE_ROOTS = {"iphone", "mac", "ipad", "watch", "apple watch", "airpods"}
# Apple part numbers ("MY8W2ZM/A", "MKFT4TU/A") or Apple product words at the start of the name
RE_APPLE = re.compile(r"\bM[A-Z0-9]{4}(TU|ZM|ZE|LL|D)/A\b|^(Apple|iPhone|iPad|Mac|AirPods|HomePod|Siri Remote|MagSafe)\b")
REQUEST_TIMES = []


def get(session, url, params=None):
    """GET with retries; returns the text or None. On 403/429 or a challenge page it waits with growing
    pauses (blockwait) and stops the run once the block-wait budget is used up."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            t = time.time()
            r = session.get(url, params=params, timeout=REQUEST_TIMEOUT)
            REQUEST_TIMES.append(time.time() - t)
            text = r.content.decode("utf-8", "replace")
            if blockwait.blocked(r) or "challenge-platform" in text or "cf-turnstile" in text:
                if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                log.error("HTTP %s / bot challenge at %s, stopping (do not bypass)", r.status_code, url)
                sys.exit(2)
            if r.status_code == 404:
                log.warning("%s: 404", url)
                return None
            r.raise_for_status()
            blockwait.ok()
            return text
        except SystemExit:
            raise
        except Exception as e:
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def num(value):
    try:
        return round(float(value), 2) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


def classify(name, taxonomy, label):
    root = (taxonomy[0] if taxonomy else label).strip().lower()
    hint = " ".join(taxonomy) + " " + label
    site = SITE_CODES.get(root)
    if site:  # device trees hold only devices ("AirPods 5 Kablosuz Şarj Kutulu" is the AirPods)
        if site == tuik08.COMPUTER and tuik08.classify(name) == tuik08.PERIPHERALS:
            return tuik08.PERIPHERALS  # Studio Display sits in the Mac tree
        return site
    if root != "aksesuarlar":
        return tuik08.classify_any(name, hint)
    # "Aksesuarlar" is the store's catch-all tree (DJI cameras, Marshall speakers, scooters ...): leave
    # the root out of the hint so the word "aksesuar" does not decide, use the sub-tree instead.
    sub_hint = " ".join(taxonomy[1:])
    code = tuik08.classify_any(name, sub_hint)
    # a device word in an accessory's name means "for that device" (iPhone 17 case, watch band);
    # this also turns classify_any's "other" fallback (0819103) into an accessory
    if code in _DEVICE_CODES:
        return tuik08.ACCESSORIES
    return code


def to_row(item, label):
    name = (item.get("name") or "").strip()
    taxonomy = [t for t in (item.get("taxonomy") or []) if isinstance(t, str)]
    sale = num(item.get("unit_sale_price"))
    regular = num(item.get("unit_price"))
    price = sale if sale else regular
    root = (taxonomy[0] if taxonomy else "").lower()
    apple = root in APPLE_ROOTS or RE_APPLE.search(name)
    brand = "Apple" if apple else (name.split(" ")[0] if name else "")
    return tuik08.with_category(
        name, price, classify(name, taxonomy, label),
        category=label,
        taxonomy=" > ".join(taxonomy),
        brand=brand,
        regular_price=regular if regular else price,
        stock=item.get("stock", ""),
        sku=item.get("sku") or item.get("id") or "",
        url=item.get("url") or "",
    )


def parse_listing(text):
    m = RE_LISTING.search(text)
    if not m:
        return None
    data = json.loads(m.group(1))
    if isinstance(data, dict):
        return data.get("items") or []
    return data if isinstance(data, list) else []


def main():
    parser = argparse.ArgumentParser(description="Gürgençler scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help="Pages (24 products each) per category, 0 = all (default 0)")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this category path, e.g. iphone or aksesuarlar/beats (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole store (same as the default: the store sells only tech)")
    parser.add_argument("--delay", type=float, default=10,
                        help="Delay between requests in seconds (default 10 = robots.txt Crawl-delay; 0 = random 0.8-1.6)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    if args.category:
        labels = dict(CATEGORIES)
        categories = [(s.strip("/"), labels.get(s.strip("/"), s.strip("/"))) for s in args.category]
    else:
        categories = list(CATEGORIES)

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    if get(session, BASE_URL + "/") is None:
        log.warning("home page failed")

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        page, total_pages = 1, None
        while True:
            if args.max_pages and page > args.max_pages:
                break
            if total_pages is not None and page > total_pages:
                break
            blockwait.pause(args.delay) if args.delay else blockwait.pause(*PAGE_DELAY)
            text = get(session, f"{BASE_URL}/{slug}", params={"page": page} if page > 1 else None)
            if text is None:
                failed.append(f"{slug} page {page}")
                break
            items = parse_listing(text)
            if items is None:
                log.warning("%s page %d: no listing JSON (layout changed?)", slug, page)
                failed.append(f"{slug} page {page}")
                break
            if total_pages is None:
                amount = RE_AMOUNT.search(text)
                total = int(amount.group(1).replace(".", "")) if amount else len(items)
                total_pages = max(1, math.ceil(total / PAGE_SIZE))
                log.info("%s: %d products, %d pages", slug, total, total_pages)
            if not items:
                break
            added = 0
            for item in items:
                row = to_row(item, label)
                key = row["sku"] or row["url"]
                if key in seen or not row["product_name"] or row["price"] is None:
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d items, %d new (total %d)", slug, page, total_pages, len(items), added, len(rows))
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
    log.info("Saved %d products to %s; %s", len(rows), OUTPUT_FILE, blockwait.summary())


if __name__ == "__main__":
    main()
