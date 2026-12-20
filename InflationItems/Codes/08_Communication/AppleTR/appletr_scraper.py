"""
Apple Türkiye online store (apple.com/tr/shop) scraper.

Apple's store has a small JSON price endpoint that takes a list of part numbers:

    GET https://www.apple.com/tr/shop/mcm/product-price?parts=MG6V4TU/A,MKD14ZM/A,...

which answers ``{"items": {"MG6V4TU/A": {"type": "PART", "name": "iPhone 17 512 GB Ada Çayı",
"baseName": "iPhone 17", "price": {"value": 116999.0, "display": {"smart": "116.999 TL"}}}, ...}}``.
Unknown parts come back as ``{"type": "UNKNOWN"}``; family codes (e.g. ``IPHONE17``) come back with
type ``WUIP`` and a "starting from" price, which the scraper ignores (only ``PART`` rows are kept).

The part numbers are read from the store's own pages:

* buy pages ``/tr/shop/buy-iphone``, ``/tr/shop/buy-ipad``, ``/tr/shop/buy-mac``, ``/tr/shop/buy-watch``
  link to one page per model (e.g. ``/tr/shop/buy-iphone/iphone-17``); each model page embeds its
  configurations as JSON (``window.PRODUCT_SELECTION_BOOTSTRAP`` with ``"part": "MG6V4TU/A"``),
* accessory pages (``/tr/shop/accessories/all`` and the per-device accessory pages) link to
  ``/tr/shop/product/<part>/<slug>`` (part in lower case, e.g. ``mkd14zm/a``).

Every quoted ``"XXXXXTU/A"``-style string and every ``/shop/product/<part>/`` link on those pages is
collected, then priced in batches; ``mcm`` decides what is a real part.

Checked 2026-12-18 in a browser: the mcm call above returned the iPhone 17 512 GB part at
116.999 TL and ``IPHONE17`` as WUIP 99.999 TL; /tr/shop/buy-iphone links to iphone-duo,
iphone-18-pro, iphone-air, iphone-17, iphone-17e and iphone-16. The bootstrap JSON layout comes from
third-party code (not seen in the browser), which is why the part regex is deliberately generic.

robots.txt only disallows /*shop/browse/overlay/* and /*shop/iphone/payments/overlay/*.

Output: InflationItems/Datas/08_Communication/AppleTR/appletr_YYYY-MM-DD.csv
"""

import argparse
import csv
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

BASE_URL = "https://www.apple.com"
SHOP = BASE_URL + "/tr/shop"
PRICE_URL = SHOP + "/mcm/product-price"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
BATCH = 50  # parts per product-price call (60 tested OK on 2026-12-18)
DEFAULT_MAX_PAGES = 60  # store pages read to collect part numbers

# (path under /tr/shop, family label). Buy pages are expanded into their model pages.
BUY_PAGES = [
    ("buy-iphone", "iPhone"),
    ("buy-ipad", "iPad"),
    ("buy-mac", "Mac"),
    ("buy-watch", "Apple Watch"),
]
# AirPods, HomePod, Apple TV and AirTag have no buy-<x> index page (404 on 2026-12-18); their
# model pages (e.g. buy-airpods/airpods-pro-3, buy-tv/apple-tv-4k) are linked from the accessory
# pages, so every /tr/shop/buy-<x>/<model> link seen on a read page is read as well.
BUY_FAMILIES = {"buy-iphone": "iPhone", "buy-ipad": "iPad", "buy-mac": "Mac", "buy-watch": "Apple Watch",
                "buy-airpods": "AirPods", "buy-homepod": "HomePod", "buy-tv": "Apple TV", "buy-airtag": "AirTag"}
BUY_LINK_RE = re.compile(r'/tr/shop/((buy-[a-z]+)/[a-z0-9-]+)')
ACCESSORY_PAGES = [
    ("accessories/all", "Aksesuar"),
    ("iphone/accessories", "iPhone Aksesuarları"),
    ("ipad/accessories", "iPad Aksesuarları"),
    ("mac/accessories", "Mac Aksesuarları"),
    ("watch/accessories", "Apple Watch Aksesuarları"),
    ("watch/bands", "Apple Watch Kordonları"),
    ("airpods/accessories", "AirPods Aksesuarları"),
    ("airtag/accessories", "AirTag Aksesuarları"),
    ("beats/accessories", "Beats"),
    ("home/accessories", "Ev Aksesuarları"),
    ("accessories/all/headphones-speakers", "Kulaklık ve Hoparlör"),
]
# --all-categories: every accessory sub-page linked from the pages above (e.g.
# accessories/all/cases-protection, ipad/accessories/keyboards) is read too.
SUBPAGE_RE = re.compile(r'/tr/shop/((?:accessories/all|[a-z-]+/accessories)/[a-z0-9-]+(?:/[a-z0-9-]+)?)["?#]')

FAMILY_CODES = {
    "iPhone": tuik08.MOBILE_PHONE,
    "iPad": tuik08.COMPUTER,
    "Mac": tuik08.COMPUTER,
    "Apple Watch": tuik08.OTHER_DEVICES,
    "AirPods": tuik08.AUDIO_VIDEO,
    "HomePod": tuik08.AUDIO_VIDEO,
    "Apple TV": tuik08.AUDIO_VIDEO,
    "AirTag": tuik08.OTHER_DEVICES,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + ["category", "base_name", "price_display", "product_code", "url"]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "AppleTR")
OUTPUT_FILE = os.path.join(data_dir, f"appletr_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("appletr")

PART_RE = re.compile(r'"([A-Z0-9]{5,10}/[A-Z])"')
PRODUCT_LINK_RE = re.compile(r'/shop/product/([a-z0-9]{5,10}/[a-z])(?:/([a-z0-9-]+))?')


def fetch(session, url, params=None, as_json=False):
    """Returns text (or decoded JSON), or None after all retries fail (404 -> None at once)."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            headers = {"Referer": SHOP + "/"}
            if as_json:
                headers["Accept"] = "application/json, text/plain, */*"
            r = session.get(url, params=params, headers=headers, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r):
                if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                return None
            if r.status_code == 404:
                log.warning("%s: 404", url)
                return None
            r.raise_for_status()
            data = r.json() if as_json else r.text
            blockwait.ok()
            return data
        except Exception as e:  # curl_cffi errors, JSON errors
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def collect_parts(page_html, family, parts):
    """Adds {part: (family, product url)} from one store page, keeping the first family seen."""
    for m in PRODUCT_LINK_RE.finditer(page_html):
        part = m.group(1).upper()
        url = f"{SHOP}/product/{m.group(1)}/{m.group(2)}" if m.group(2) else ""
        if part not in parts or (url and not parts[part][1]):
            parts[part] = (parts.get(part, (family, ""))[0], url)
    for m in PART_RE.finditer(page_html):
        parts.setdefault(m.group(1), (family, ""))


def classify(name, family):
    site = FAMILY_CODES.get(family)
    if site and tuik08.classify(name, family) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, family)


def main():
    parser = argparse.ArgumentParser(description="Apple Türkiye online store scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Store pages read to collect part numbers, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this family: iPhone, iPad, Mac, Apple Watch, AirPods, HomePod, Apple TV, "
                             "AirTag, Aksesuar (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole store: also every accessory sub-page, no page cap")
    args = parser.parse_args()
    if args.all_categories and "--max-pages" not in sys.argv:
        args.max_pages = 0
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    wanted = {c.lower() for c in args.category}
    buy_pages = [p for p in BUY_PAGES if not wanted or p[1].lower() in wanted]
    acc_pages = [p for p in ACCESSORY_PAGES if not wanted or "aksesuar" in wanted]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:  # home page first, like a visitor
        while True:
            hr = session.get(SHOP + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)

    # 1. store pages -> part numbers
    pages_read, parts, failed = 0, {}, []

    def read(path, family):
        nonlocal pages_read
        if args.max_pages and pages_read >= args.max_pages:
            return None
        url = path if path.startswith("http") else f"{SHOP}/{path}"
        text = fetch(session, url)
        pages_read += 1
        blockwait.pause(*PAGE_DELAY)
        if text is None:
            failed.append(url)
            return None
        before = len(parts)
        collect_parts(text, family, parts)
        log.info("%s: %d new part numbers (total %d)", url, len(parts) - before, len(parts))
        return text

    buy_links = set()  # (path, buy-<x>) of every buy model page linked from a page read

    def read_collect(path, family):
        text = read(path, family)
        if text is not None:
            buy_links.update(BUY_LINK_RE.findall(text))
        return text

    read_models = set()
    for path, family in buy_pages:
        text = read_collect(path, family)
        if text is None:
            continue
        models = sorted(set(re.findall(rf'/tr/shop/{re.escape(path)}/([a-z0-9-]+)', text)))
        log.info("%s: %d model pages", path, len(models))
        for model in models:
            read_models.add(f"{path}/{model}")
            read_collect(f"{path}/{model}", family)
    done = {p for p, _ in acc_pages}
    for path, family in acc_pages:
        text = read_collect(path, family)
        if text is None or not args.all_categories:
            continue
        for sub in sorted(set(SUBPAGE_RE.findall(text)) - done):
            done.add(sub)
            read_collect(sub, family)
    for path, buy in sorted(buy_links):  # AirPods / HomePod / Apple TV / AirTag model pages
        family = BUY_FAMILIES.get(buy)
        if path in read_models or not family or path.endswith("carrier-offers"):
            continue
        if wanted and family.lower() not in wanted:
            continue
        read_models.add(path)
        read(path, family)

    if not parts:
        log.error("No part numbers found on the store pages.")
        sys.exit(1)

    # 2. part numbers -> prices
    rows, seen = [], set()
    todo = sorted(parts)
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        data = fetch(session, PRICE_URL, params={"parts": ",".join(batch)}, as_json=True)
        if not isinstance(data, dict):
            failed.append(f"product-price {batch[0]}..")
            continue
        for part, item in (data.get("items") or {}).items():
            if not isinstance(item, dict) or item.get("type") != "PART" or part in seen:
                continue
            price = (item.get("price") or {}).get("value")
            # Apple writes "15 inç MacBook Air" with no-break spaces / hyphens
            name = " ".join((item.get("name") or "").replace("‑", "-").split())
            if price is None or not name:
                continue
            seen.add(part)
            family, url = parts.get(part, ("Aksesuar", ""))
            rows.append(tuik08.with_category(
                name, round(float(price), 2), classify(name, family),
                category=family,
                base_name=item.get("baseName") or "",
                price_display=((item.get("price") or {}).get("display") or {}).get("smart") or "",
                product_code=part,
                url=url,
            ))
        log.info("prices %d/%d: %d products", min(i + BATCH, len(todo)), len(todo), len(rows))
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
    log.info("Saved %d products to %s; %s", len(rows), OUTPUT_FILE, blockwait.summary())


if __name__ == "__main__":
    main()
