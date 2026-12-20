"""
Sinerji (sinerji.gen.tr) scraper.

sinerji.gen.tr is a server-rendered ASP.NET MVC shop. Category listings are plain HTML:

    GET /<slug>-c-<id>?px=N        (N from 1, 24 products per page)

Each product is an ``<article class="product">`` card (``article.product.outOfStock`` when it is
not sold now; those cards carry no price, only "Çok yakında stoklarımızda", and are skipped).
The card has the name, ``span.sku``, ``span.price`` (TL, Turkish number format) and the product
id (``button.addToCart[value]`` / ``-p-<id>`` in the URL). Parent categories list the products of
their subcategories too. The pager only shows a window of page numbers, so the scraper follows
pages until a page has fewer than 24 cards or ``span.current`` no longer matches the page asked for.

Category lists come from the site itself:
- default: the "ÜRÜNLER" menu on the home page (10 top categories + 66 subcategories), sub-
  categories first so a product gets its most specific category;
- ``--all-categories``: additionally every category in /sitemaps/categories-v3.xml (120).
The site sells only computer / gaming hardware, so both cover the whole catalogue; the second
also catches products filed only under categories that are not in the menu.

Output: InflationItems/Datas/08_Communication/Sinerji/sinerji_YYYY-MM-DD.csv
"""

import argparse
import csv
import logging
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

BASE_URL = "https://www.sinerji.gen.tr"
CATEGORY_SITEMAP = BASE_URL + "/sitemaps/categories-v3.xml"
PER_PAGE = 24
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4
PAGE_DELAY = (0.8, 1.6)
DEFAULT_MAX_PAGES = 0  # 0 = all pages

_CAT_RX = re.compile(r"/([a-z0-9-]+-c-\d+)")

# Sinerji's own categories that are one TÜİK item; the name rule wins when it says accessory /
# peripheral / not-in-basket (same approach as Teknosa).
SITE_CODES = {
    "notebook-c-2025": tuik08.COMPUTER,
    "masaustu-bilgisayar-c-2036": tuik08.COMPUTER,
    "bilgisayarlar-c-2024": tuik08.COMPUTER,
    "is-ofis-bilgisayari-c-2117": tuik08.COMPUTER,
    "oem-paketleri-c-2116": tuik08.COMPUTER,
    "oyun-icin-oem-paketler-c-2202": tuik08.COMPUTER,
    "kampanyali-oem-paketler-c-2204": tuik08.COMPUTER,
    "ai-oem-paketler-c-2205": tuik08.COMPUTER,
    "quadro-proworkstation-tavsiye-sistemler-c-2187": tuik08.COMPUTER,
    "monitor-c-2029": tuik08.PERIPHERALS,
    # PC components count as peripherals in tuik08; without this "ASUS TUF Gaming B850 Anakart"
    # matches the laptop-line rule ("tuf gaming") and becomes a computer.
    "bilgisayar-bilesenleri-c-2008": tuik08.PERIPHERALS,
    "islemci-c-1": tuik08.PERIPHERALS,
    "anakart-c-2009": tuik08.PERIPHERALS,
    "bellek-ram-c-2010": tuik08.PERIPHERALS,
    "ekran-karti-c-2023": tuik08.PERIPHERALS,
    "depolama-c-2146": tuik08.PERIPHERALS,
    "bilgisayar-kasasi-c-2027": tuik08.PERIPHERALS,
    "guc-kaynagi-c-2030": tuik08.PERIPHERALS,
    "islemci-sogutucu-c-2031": tuik08.PERIPHERALS,
    "kulaklik-ve-mikrofon-c-2051": tuik08.AUDIO_VIDEO,
    "gaming-kulaklik-c-2044": tuik08.AUDIO_VIDEO,
    "bluetooth-kulaklik-c-2099": tuik08.AUDIO_VIDEO,
    "hoparlor-c-2052": tuik08.AUDIO_VIDEO,
    "akilli-saatler-c-2193": tuik08.OTHER_DEVICES,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + ["category", "category_slug", "brand", "in_stock", "product_id", "sku", "url"]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Sinerji")
OUTPUT_FILE = os.path.join(data_dir, f"sinerji_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("sinerji")


def fetch(session, url, params=None, referer=None):
    """Returns the response text, or None after all retries fail."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params=params, timeout=REQUEST_TIMEOUT,
                            headers={"Referer": referer} if referer else None)
            if blockwait.blocked(r) and blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 429:
                log.error("429 Too Many Requests, stopping")
                sys.exit(2)
            if r.status_code == 404:
                log.warning("%s: 404", url)
                return None
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except SystemExit:
            raise
        except Exception as e:
            log.warning("%s %s attempt %d/%d failed: %s", url, params or "", attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tr_number(text):
    """'73.326' / '1.234,50' -> float."""
    t = re.sub(r"[^\d.,]", "", text or "")
    if not t:
        return None
    t = t.replace(".", "").replace(",", ".")
    try:
        return round(float(t), 2)
    except ValueError:
        return None


def menu_categories(home_html):
    """(slug, label) pairs of the ÜRÜNLER menu: subcategories first, then the top categories."""
    soup = BeautifulSoup(home_html, "lxml")
    nav = soup.select_one("ul.nav.navbar-nav")
    if nav is None:
        return []
    tops, subs = [], []
    for li in nav.find_all("li", recursive=False):
        a = li.find("a", recursive=False)
        m = _CAT_RX.search(a.get("href", "")) if a else None
        if m:
            tops.append((m.group(1), a.get_text(strip=True)))
        for sa in li.select("div.subCat > a"):
            sm = _CAT_RX.search(sa.get("href", ""))
            if sm:
                subs.append((sm.group(1), sa.get_text(strip=True)))
    return list(dict.fromkeys(subs + tops))


def sitemap_categories(session):
    xml = fetch(session, CATEGORY_SITEMAP)
    if not xml:
        return []
    slugs = list(dict.fromkeys(re.findall(r"<loc>https://www\.sinerji\.gen\.tr/([a-z0-9-]+-c-\d+)</loc>", xml)))
    return [(s, s.rsplit("-c-", 1)[0].replace("-", " ").title()) for s in slugs]


def classify(name, label, slug):
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, label) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, label)


def parse_cards(page_html, label, slug):
    soup = BeautifulSoup(page_html, "lxml")
    current = soup.select_one("div.paging span.current")
    out = []
    for art in soup.select("article.product"):
        a = art.select_one("div.title > a") or art.select_one("a[href]")
        if a is None:
            continue
        name = " ".join(a.get_text(" ", strip=True).split())
        href = a.get("href", "")
        url = BASE_URL + href if href.startswith("/") else href
        pid = ""
        btn = art.select_one("button.addToCart")
        if btn and btn.get("value"):
            pid = btn["value"]
        else:
            m = re.search(r"-p-(\d+)", href)
            pid = m.group(1) if m else ""
        sku_el = art.select_one("span.sku")
        sku = sku_el.get_text(strip=True).replace("SKU:", "").strip() if sku_el else ""
        price_el = art.select_one("span.price")
        price = tr_number(price_el.get_text(" ", strip=True)) if price_el else None
        in_stock = "outOfStock" not in (art.get("class") or [])
        out.append(tuik08.with_category(
            name, price, classify(name, label, slug),
            category=label,
            category_slug=slug,
            brand=name.split(" ", 1)[0] if name else "",
            in_stock=in_stock,
            product_id=pid,
            sku=sku,
            url=url,
        ))
    return out, (int(current.get_text(strip=True)) if current and current.get_text(strip=True).isdigit() else None)


def main():
    parser = argparse.ArgumentParser(description="Sinerji scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all (default)")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. notebook-c-2025 (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Also every category of the category sitemap (120), not only the menu")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    home = fetch(session, BASE_URL + "/") or ""
    base = menu_categories(home)
    log.info("menu: %d categories", len(base))
    if args.all_categories:
        blockwait.pause(*PAGE_DELAY)
        known = {s for s, _ in base}
        extra = [c for c in sitemap_categories(session) if c[0] not in known]
        log.info("category sitemap: %d more categories", len(extra))
        base += extra
    if args.category:
        labels = dict(base)
        categories = [(s, labels.get(s, s)) for s in args.category]
    else:
        categories = base
    if not categories:
        log.error("No categories (home page menu not found).")
        sys.exit(1)

    rows, seen, failed, no_price = [], set(), [], 0
    for slug, label in categories:
        page = 1
        while True:
            if args.max_pages and page > args.max_pages:
                break
            blockwait.pause(*PAGE_DELAY)
            html = fetch(session, f"{BASE_URL}/{slug}", params={"px": page} if page > 1 else None,
                         referer=BASE_URL + "/")
            if html is None:
                failed.append(f"{slug} page {page}")
                break
            cards, current = parse_cards(html, label, slug)
            if page > 1 and current is not None and current != page:
                break  # past the last page: the site answers with another page
            added = 0
            for row in cards:
                key = row["product_id"] or row["url"]
                if key in seen:
                    continue
                seen.add(key)
                if row["price"] is None:
                    no_price += 1
                    continue
                rows.append(row)
                added += 1
            log.info("%s page %d: %d cards, %d new (total %d)", slug, page, len(cards), added, len(rows))
            if len(cards) < PER_PAGE:
                break
            page += 1
            if args.limit and len(rows) >= args.limit:
                break
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break

    if failed:
        log.warning("failed requests: %s", ", ".join(failed))
    log.info("%d unique products seen, %d without a price (out of stock) skipped", len(seen), no_price)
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
