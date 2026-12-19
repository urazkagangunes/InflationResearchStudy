"""
Troy (troyestore.com, Apple Premium Partner) scraper.

No JSON listing API was found: the site runs on RND's e-commerce platform (footer "Powered by RND"),
the Ticimax-style ``/api/product/GetProductList`` answers 404, and the category pages are
server-rendered HTML. So this scraper parses the category listing (HTML fallback):

    GET /<category-slug>?p=N      (48 products per page, ``p`` is 1-based)

The listing shows "<n> üründen <a> - <b> arası gösteriliyor"; the scraper reads that total from
page 1 and walks ``?p=2..ceil(n/48)``. Checked 2026-12-18 in a browser: /apple-iphone
"154 üründen 1 - 48 arası gösteriliyor" with pager links ?p=2..4; /apple-mac?p=2
"122 üründen 49 - 96 arası gösteriliyor" (title "... - Sayfa 2").

Card markup as seen in the browser's accessibility tree (2026-12): one ``<li>`` per product holding
an image link and a name link to ``/<slug>_<id>``, one price ("149.999,00 TL") or two prices with a
discount badge (struck-through list price, "-5%", sale price), and a "Satın Al" (in stock) or
"Gelince Haber Ver" (out of stock) link. CSS class names were not visible, so the parser works
on structure (product links + "TL" amounts) instead of class names.

Output: InflationItems/Datas/08_Communication/Troy/troy_YYYY-MM-DD.csv
"""

import argparse
import csv
import logging
import math
import os
import re
import sys
import time
from collections import Counter
from datetime import datetime

from bs4 import BeautifulSoup
from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://www.troyestore.com"
REQUEST_TIMEOUT = 45
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
PER_PAGE = 48
DEFAULT_MAX_PAGES = 30

# (slug, label): device listings from the site footer plus the accessory sub-listings (checked live
# 2026-12-18). /aksesuarlar itself is a landing page with 6 cards and /apple-tv-ve-ses lists nothing,
# so the accessory sub-categories are walked instead.
CATEGORIES = [
    ("apple-iphone", "iPhone"),
    ("apple-mac", "Mac"),
    ("ipad-tum-modeller", "iPad"),
    ("apple-watch-akilli-saat", "Apple Watch"),
    ("muzik", "Müzik"),
    ("aksesuarlar/iphone-aksesuarlari", "iPhone Aksesuarları"),
    ("aksesuarlar/ipad-aksesuarlari", "iPad Aksesuarları"),
    ("aksesuarlar/mac-aksesuarlari", "Mac Aksesuarları"),
    ("aksesuarlar/watch-aksesuarlari", "Watch Aksesuarları"),
    ("aksesuarlar/kulaklik-hoparlor", "Kulaklık ve Hoparlör"),
    ("aksesuarlar/airtag", "AirTag"),
]

# Device categories keep the site's own category unless the name rule says accessory, peripheral or
# not-in-basket (a case listed under iPhone stays an accessory). "Aksesuarlar" is classified by name.
SITE_CODES = {
    "apple-iphone": tuik08.MOBILE_PHONE,
    "apple-mac": tuik08.COMPUTER,
    "ipad-tum-modeller": tuik08.COMPUTER,
    "apple-watch-akilli-saat": tuik08.OTHER_DEVICES,
    "muzik": tuik08.AUDIO_VIDEO,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}
_MONITOR_RX = re.compile(r"\b(studio|pro) display\b", re.I)  # Apple monitors sold under Mac

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "regular_price", "discount_rate", "in_stock", "display_unit", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Troy")
OUTPUT_FILE = os.path.join(data_dir, f"troy_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("troy")

_TOTAL_RX = re.compile(r"([\d.]+)\s*üründen")
_PRODUCT_HREF_RX = re.compile(r"^(?:https?://(?:www\.)?troyestore\.com)?/([a-z0-9-]+)_(\d{4,})/?$", re.I)
_TL_RX = re.compile(r"(\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?)\s*TL")
_BUTTON_TEXTS = {"satın al", "gelince haber ver", "sepete ekle", "incele"}


def fetch_page(session, slug, page):
    """Returns the HTML of ``/<slug>?p=N`` or None after all retries fail."""
    url = f"{BASE_URL}/{slug}"
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params={"p": page} if page > 1 else None, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{slug} p {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("%s: 404, category slug may have changed", slug)
                return None
            r.raise_for_status()
            if "üründen" not in r.text and " TL" not in r.text:
                raise ValueError("no product list in the page (challenge page?)")
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors, challenge pages
            log.warning("%s p %d attempt %d/%d failed: %s", slug, page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tl(text):
    """'149.999,00' -> 149999.0"""
    try:
        return round(float(text.replace(".", "").replace(",", ".")), 2)
    except (AttributeError, ValueError):
        return None


def classify(name, hint, slug):
    if _MONITOR_RX.search(name):
        return tuik08.PERIPHERALS
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def _product_link(a):
    m = _PRODUCT_HREF_RX.match((a.get("href") or "").strip())
    return m.group(2) if m else None


def parse_listing(html):
    """Returns (cards, total). A card is the <li> that holds a product link and a TL price; only the
    largest group of such <li> under one parent is kept, so carousels and SEO tables are skipped."""
    soup = BeautifulSoup(html, "lxml")
    total = None
    m = _TOTAL_RX.search(soup.get_text(" "))
    if m:
        total = int(m.group(1).replace(".", ""))
    candidates = []
    for li in soup.find_all("li"):
        if li.find("li") is not None:
            continue
        if not any(_product_link(a) for a in li.find_all("a", href=True)):
            continue
        if not _TL_RX.search(li.get_text(" ")):
            continue
        candidates.append(li)
    if not candidates:
        return [], total
    parents = Counter(id(li.parent) for li in candidates)
    main_parent = parents.most_common(1)[0][0]
    return [li for li in candidates if id(li.parent) == main_parent], total


def to_row(card, label, slug):
    code, href, name = "", "", ""
    for a in card.find_all("a", href=True):
        pid = _product_link(a)
        if not pid:
            continue
        code = code or pid
        href = href or a["href"].strip()
        text = " ".join(a.get_text(" ").split())
        if not text:
            img = a.find("img")
            text = " ".join(((a.get("title") or "") or (img.get("alt") if img else "") or "").split())
        if text and text.lower() not in _BUTTON_TEXTS and len(text) > len(name):
            name = text
    if not name or not code:
        return None
    text = " ".join(card.get_text(" ").split())
    prices = [p for p in (tl(x) for x in _TL_RX.findall(text)) if p]
    if not prices:
        return None
    price = prices[-1]  # sale price comes last when the card shows a discount
    regular = max(prices)
    discount = round((1 - price / regular) * 100) if regular > price else None
    low = text.lower()
    in_stock = "gelince haber ver" not in low and "tükendi" not in low and "stokta yok" not in low
    return tuik08.with_category(
        name, price, classify(name, label, slug),
        category=label,
        regular_price=regular,
        discount_rate=discount,
        in_stock=in_stock,
        display_unit=name.lower().startswith(("teşhir", "teshir")),
        product_code=code,
        url=(BASE_URL + href) if href.startswith("/") else href,
    )


def main():
    parser = argparse.ArgumentParser(description="Troy (troyestore.com) scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. apple-iphone (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every category in /sitemap-category.xml (whole site, ~168), no page cap")
    args = parser.parse_args()
    if args.all_categories and "--max-pages" not in sys.argv:
        args.max_pages = 0
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in CATEGORIES}]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:  # home page first, like a visitor
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)
    if args.all_categories:
        # The site's own category sitemap lists every category (and sub-category) page. Main categories
        # come first so products keep their main label; sub-categories only add what is missing.
        while True:  # only a block (403/429/503, challenge) repeats this request, after a wait
            r = session.get(BASE_URL + "/sitemap-category.xml", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(r) and blockwait.wait(f"category sitemap: HTTP {r.status_code}", r.headers.get("Retry-After"))):
                break
        slugs = re.findall(r"<loc>https://www\.troyestore\.com/([^<]+)</loc>", r.text)
        known = dict(CATEGORIES)
        categories = list(CATEGORIES) + [(s, s) for s in dict.fromkeys(slugs) if s not in known]
        log.info("--all-categories: %d categories", len(categories))

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        page, pages = 1, 1
        while page <= pages:
            html = fetch_page(session, slug, page)
            if html is None:
                failed.append(f"{slug} p {page}")
                break
            cards, total = parse_listing(html)
            if page == 1:
                pages = math.ceil((total or len(cards)) / PER_PAGE) or 1
                if args.max_pages:
                    pages = min(pages, args.max_pages)
                log.info("%s: %s products, %d page(s)", slug, total, pages)
            added = 0
            for card in cards:
                row = to_row(card, label, slug)
                if row is None or row["product_code"] in seen:
                    continue
                seen.add(row["product_code"])
                rows.append(row)
                added += 1
                if args.limit and len(rows) >= args.limit:
                    break
            log.info("%s p %d: %d cards, %d new (total %d)", slug, page, len(cards), added, len(rows))
            if args.limit and len(rows) >= args.limit:
                break
            if not added:
                break
            page += 1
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
    log.info("Saved %d products (%d in stock) to %s; %s", len(rows), sum(r["in_stock"] for r in rows), OUTPUT_FILE,
             blockwait.summary())


if __name__ == "__main__":
    main()
