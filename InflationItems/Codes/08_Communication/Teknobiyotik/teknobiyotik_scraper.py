"""
Teknobiyotik (teknobiyotik.com) scraper.

teknobiyotik.com runs Magento 1 (Cloudflare CDN, no challenge for curl_cffi). There is no public JSON
listing API, so the scraper reads the server-rendered category pages, which carry the price on every
card. Magento's own page-size selector goes up to 500, so most categories fit in one request:

    GET /<category>.html?limit=500            page 1
    GET /<category>.html?limit=500&p=N        page N (1-based)

    p.amount                    "Gösterilen 1 - 500 / Toplam : 534"
    .products-grid li.item      one product card
      h3.product-name a[title]  full name (the link text is truncated) and product URL
      .price-box                .regular-price .price, or .old-price .price + .special-price .price
      #product-price-<id>       Magento product id
      .price_havale strong      price with the bank-transfer discount
      .availability.out-of-stock "Stokta yok": no price box, skipped

Parent categories are Magento "anchor" categories and list every product of their children
(``donanim.html`` = 534 products), so walking the top categories covers the shop. robots.txt asks for
``Crawl-delay: 5``; the scraper waits 5-6.5 s between requests (live-checked 2026-12-18 from a Turkish
home IP with curl_cffi: ~0.4 s for a 20-product page, ~2 s for a 500-product page).

``--all-categories`` reads the category entries of the site's sitemap (``/assets/sitemap.xml``,
priority 0.5) and walks every category whose parent is not listed too, minus merchandising folders
(fırsat / kampanya / vitrin / PC sihirbazı pages that only repeat catalogue products). The same sitemap
listed 2,141 product URLs on 2026-12-18.

Output: InflationItems/Datas/08_Communication/Teknobiyotik/teknobiyotik_YYYY-MM-DD.csv
"""

import argparse
import csv
import logging
import math
import os
import re
import sys
import time
from datetime import datetime

from bs4 import BeautifulSoup
from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://www.teknobiyotik.com"
REQUEST_TIMEOUT = 60
RETRY_COUNT = 4
BACKOFF = 6  # seconds, multiplied by the attempt number
PAGE_DELAY = (5.0, 6.5)  # robots.txt: Crawl-delay: 5
PER_PAGE = 500  # largest value of the site's own "Göster" selector
DEFAULT_MAX_PAGES = 0  # 0 = every page
SITEMAP = BASE_URL + "/assets/sitemap.xml"

# (path, label). Top categories of the site menu / sitemap (2026-12-18) that sell TÜİK 08 goods.
# Left out: elektronik (consoles, games, photo cameras), oto / bahçe / yapı market, süpermarket, enerji,
# arctic-store (brand page), outlet and campaign pages. Products found in more than one are kept once.
CATEGORIES = [
    ("bilgisayar", "Bilgisayar"),
    ("oyuncu-pc-gamer-pc", "Oyuncu PC"),
    ("mini-pc", "Mini PC"),
    ("yapay-zeka", "Yapay Zeka"),
    ("donanim", "Donanım"),
    ("depolama", "Depolama"),
    ("cevre-birimleri", "Çevre Birimleri"),
    ("aksesuar-yazilim", "Aksesuar & Yazılım"),
    ("kablolar", "Kablolar"),
    ("smartdevice", "Smart Device"),
    ("ev-sinemasi", "Ev Sineması"),
]

# Teknobiyotik's own taxonomy (longest matching path prefix wins). Prebuilt systems: the name rule reads
# "RTX 5070 ... 1TB SSD" in a system's name as a peripheral; components (Donanım, Depolama) are
# peripherals by the TÜİK 08 convention. Only an accessory verdict from the name beats the site
# (tuik08.classify also answers "0" for names it does not recognise, so "0" does not win).
SITE_CODES = {
    "bilgisayar": tuik08.COMPUTER,
    "oyuncu-pc-gamer-pc": tuik08.COMPUTER,
    "mini-pc/notebook": tuik08.COMPUTER,
    "mini-pc/mini-bilgisayar": tuik08.COMPUTER,
    "mini-pc/tablet": tuik08.COMPUTER,
    "donanim": tuik08.PERIPHERALS,
    "depolama": tuik08.PERIPHERALS,
    "cevre-birimleri/monitor": tuik08.PERIPHERALS,
    "smartdevice/smart-watch": tuik08.OTHER_DEVICES,
}
_NAME_WINS = {tuik08.ACCESSORIES}
_SKIP = ("firsat", "kampanya", "vitrin", "sihirbaz", "kendin-topla", "testtest", "banner")

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "brand", "regular_price", "transfer_price", "in_stock", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Teknobiyotik")
OUTPUT_FILE = os.path.join(data_dir, f"teknobiyotik_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("teknobiyotik")

_TOTAL_RX = re.compile(r"Toplam\s*:\s*([\d.]+)|^\s*([\d.]+)\s*Ürün")  # several pages | one page
_PRICE_RX = re.compile(r"\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?")
_ID_RX = re.compile(r"/product/(\d+)/")
_CAT_RX = re.compile(r"<url><loc>https://www\.teknobiyotik\.com/([^<]+)\.html</loc>.*?<priority>0\.5</priority></url>")


def fetch_page(session, path, page):
    """Returns the HTML of one category page, or None after all retries fail."""
    url = f"{BASE_URL}/{path}.html"
    params = {"limit": PER_PAGE}
    if page > 1:
        params["p"] = page
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params=params, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{path} page {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("%s: 404, category path may have changed", path)
                return None
            if r.status_code == 429:
                log.error("%s: 429 Too Many Requests, stopping", path)
                sys.exit(2)
            r.raise_for_status()
            if "teknobiyotik.com" not in str(r.url):  # "mini-pc.html" redirects to the sister shop minikpc.com
                log.info("%s: redirects to %s, not followed", path, r.url)
                return ""
            if "cf-chl" in r.text or "Just a moment" in r.text:
                raise ValueError("challenge page")
            blockwait.ok()
            return r.text  # may be a landing page without a product list (see main)
        except Exception as e:  # curl_cffi errors, challenge pages
            log.warning("%s page %d attempt %d/%d failed: %s", path, page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tl(el):
    """'123.480,00 ₺' -> 123480.0"""
    if el is None:
        return None
    m = _PRICE_RX.search(el.get_text(" ").replace("\xa0", " "))
    if not m:
        return None
    try:
        return round(float(m.group(0).replace(".", "").replace(",", ".")), 2)
    except ValueError:
        return None


def parse_page(html):
    soup = BeautifulSoup(html, "lxml")
    amount = soup.select_one(".pager .amount") or soup.select_one("p.amount")  # not the ratings' span.amount
    m = _TOTAL_RX.search(amount.get_text(" ")) if amount else None
    total = int((m.group(1) or m.group(2)).replace(".", "")) if m else None
    return soup.select(".products-grid li.item"), total


def classify(name, path, label):
    prefix = max((p for p in SITE_CODES if path == p or path.startswith(p + "/")), key=len, default=None)
    hint = f"{label} {path.replace('/', ' ').replace('-', ' ')}"
    site = SITE_CODES.get(prefix)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def to_row(card, path, label):
    a = card.select_one("h3.product-name a") or card.select_one("a.product-image")
    if a is None:
        return None
    name = " ".join((a.get("title") or a.get_text(" ")).split())
    box = card.select_one(".price-box")
    price = regular = None
    if box is not None:
        price = tl(box.select_one(".special-price .price")) or tl(box.select_one(".regular-price .price")) \
            or tl(box.select_one(".price"))
        regular = tl(box.select_one(".old-price .price"))
    transfer = tl(card.select_one(".price_havale strong"))
    in_stock = card.select_one(".out-of-stock") is None and price is not None
    code = ""
    el = card.select_one("[id^=product-price-]")
    if el is not None:
        code = el["id"].rsplit("-", 1)[-1]
    else:
        m = _ID_RX.search(str(card))
        code = m.group(1) if m else ""
    return tuik08.with_category(
        name, price, classify(name, path, label),
        category=label,
        brand=name.split()[0] if name else "",  # cards carry no brand field; names start with the brand
        regular_price=regular if regular is not None else price,
        transfer_price=transfer,
        in_stock=in_stock,
        product_code=code,
        url=a.get("href") or "",
    )


def sitemap_categories(session):
    """Category paths (without .html) from the sitemap, merchandising folders removed."""
    while True:  # only a block (403/429/503, challenge) repeats this request, after a wait
        r = session.get(SITEMAP, timeout=REQUEST_TIMEOUT)
        if not (blockwait.blocked(r) and blockwait.wait(f"sitemap: HTTP {r.status_code}", r.headers.get("Retry-After"))):
            break
    r.raise_for_status()
    return [p for p in dict.fromkeys(_CAT_RX.findall(r.text)) if not any(s in p for s in _SKIP)]


def label_of(path):
    return dict(CATEGORIES).get(path, path.split("/")[-1].replace("-", " ").title())


def parent_of(path, listed):
    """Nearest ancestor of ``path`` that is itself a listed category, or None."""
    parts = path.split("/")
    for i in range(len(parts) - 1, 0, -1):
        if "/".join(parts[:i]) in listed:
            return "/".join(parts[:i])
    return None


def children_of(path, paths):
    listed = set(paths)
    return [p for p in paths if p.startswith(path + "/") and parent_of(p, listed) == path]


def all_categories(paths):
    """Sitemap categories whose parent is not listed too (anchor parents include their children)."""
    listed = set(paths)
    return [(p, label_of(p)) for p in paths if parent_of(p, listed) is None]


def main():
    parser = argparse.ArgumentParser(description="Teknobiyotik scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this category path without .html, e.g. donanim or cevre-birimleri/monitor")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every category of the site (sitemap), not only TÜİK 08")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:  # home page first, like a visitor
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)
    blockwait.pause(*PAGE_DELAY)

    # The sitemap is also needed without --all-categories: some parents ("bilgisayar", "mini-pc") are
    # landing pages without a product list, and the scraper then walks their children instead.
    try:
        sitemap_paths = sitemap_categories(session)
    except Exception as e:
        log.warning("sitemap failed (%s); landing pages cannot be expanded", e)
        sitemap_paths = []
    blockwait.pause(*PAGE_DELAY)
    if args.all_categories:
        base = all_categories(sitemap_paths)
        log.info("sitemap: %d categories, %d top categories", len(sitemap_paths), len(base))
    else:
        base = CATEGORIES
    categories = [c for c in base if not args.category or c[0] in args.category]
    categories += [(p, label_of(p)) for p in args.category if p not in {c[0] for c in base}]

    rows, seen, failed, listed, out_of_stock = [], set(), [], 0, 0
    queue = list(categories)
    while queue:
        path, label = queue.pop(0)
        page, pages = 1, 1
        while page <= pages:
            if args.max_pages and page > args.max_pages:
                break
            html = fetch_page(session, path, page)
            if html is None:
                failed.append(f"{path} page {page}")
                break
            cards, total = parse_page(html)
            if page == 1 and not cards and total is None:
                children = children_of(path, sitemap_paths)
                log.info("%s: landing / redirect / empty page, walking %d subcategories", path, len(children))
                queue[0:0] = [(c, label_of(c)) for c in children]
                break
            if page == 1:
                pages = max(1, math.ceil((total or 0) / PER_PAGE))
                listed += total or 0
                log.info("%s: %s products, %d pages", path, total, pages)
            added = 0
            for card in cards:
                row = to_row(card, path, label)
                if row is None:
                    continue
                key = row["product_code"] or row["url"]
                if not key or key in seen or not row["product_name"]:
                    continue
                seen.add(key)
                if row["price"] is None:  # "Stokta yok" cards have no price
                    out_of_stock += 1
                    continue
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d cards, %d new (total %d)", path, page, pages, len(cards), added, len(rows))
            if not cards or (args.limit and len(rows) >= args.limit):
                break
            page += 1
            blockwait.pause(*PAGE_DELAY)
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break
        blockwait.pause(*PAGE_DELAY)

    log.info("category counters add up to %d products; %d unique out-of-stock products skipped", listed, out_of_stock)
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
