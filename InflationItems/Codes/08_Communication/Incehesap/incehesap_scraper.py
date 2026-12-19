"""
İncehesap (incehesap.com) scraper.

incehesap.com has no public listing API (``/ajax/*`` is disallowed in robots.txt and only serves
logging/cart calls). Category pages are server-rendered, but every product card carries its
data as an embedded JSON attribute, which the scraper reads instead of the visible text:

    GET /<slug>-fiyatlari/            page 1
    GET /<slug>-fiyatlari/sayfa-N/    page N (1-based)

    <a class="product ..." href="/<name>-fiyati-<id>/" data-product='{"id":..,"name":..,"price":..,...}'
       data-gaitem='{"item_name":..,"item_brand":..,"item_category":..,"price":..}'>

The page says "... kategorisindeki <n> adet ürün listelenmektedir." and links the other pages as
``sayfa-N/``. (checked 2026-12-18 in a browser: notebook-fiyatlari has 126 products, sayfa-4 lists
other notebooks than page 1; card attribute names from open-source scrapers of the site.)

Category pages also carry side widgets ("Bu Haftanın En Çok Satanları", swipers) with other products;
only the cards directly under ``#product-grid`` (18 per page) are read (live-checked 2026-12-18 from a
Turkish home IP with curl_cffi: no challenge, ~0.5 s per page). Out-of-stock cards carry ``"price": 0``
and are skipped. Products are deduplicated by id and classified by their own name and the JSON category.
``--all-categories`` walks every category in ``/sitemap/categories.php`` (minus the gaming-* / en-ucuz-*
filtered views); the product sitemaps (``/sitemap/products.php?page=1..4``) listed 17,468 product URLs
on 2026-12-18, which includes out-of-stock and delisted products.

The site sits behind Cloudflare; curl_cffi with a Chrome fingerprint is used.

Output: InflationItems/Datas/08_Communication/Incehesap/incehesap_YYYY-MM-DD.csv
"""

import argparse
import csv
import html as htmllib
import json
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

BASE_URL = "https://www.incehesap.com"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
DEFAULT_MAX_PAGES = 50

# (slug, label). From https://www.incehesap.com/sitemap/categories.php (2026-12-18), TÜİK 08 scope only.
# The "gaming-*" and "en-ucuz-*" entries are filtered views of the same products and are left out, as are
# white goods / small appliances, consoles, drones, gaming chairs/desks, 3D printers, UPS/power gear,
# security cameras and software.
CATEGORIES = [
    ("cep-telefonu-fiyatlari", "Cep Telefonu"),
    ("akilli-saat-fiyatlari", "Akıllı Saat"),
    ("notebook-fiyatlari", "Notebook"),
    ("tablet-pc-fiyatlari", "Tablet"),
    ("masaustu-bilgisayar-fiyatlari", "Masaüstü Bilgisayar"),
    ("hazir-sistemler-fiyatlari", "Hazır Sistem"),
    ("mini-pc-fiyatlari", "Mini PC"),
    ("all-in-one-pc-fiyatlari", "All In One PC"),
    ("monitor-fiyatlari", "Monitör"),
    ("klavye-fiyatlari", "Klavye"),
    ("mouse-fiyatlari", "Mouse"),
    ("klavye-mouse-set-fiyatlari", "Klavye Mouse Set"),
    ("mouse-pad-fiyatlari", "Mouse Pad"),
    ("web-kamera-fiyatlari", "Web Kamera"),
    ("kulaklik-ve-mikrofon-fiyatlari", "Kulaklık ve Mikrofon"),
    ("bluetooth-kulaklik-fiyatlari", "Bluetooth Kulaklık"),
    ("yayinci-mikrofonu-fiyatlari", "Yayıncı Mikrofonu"),
    ("speaker-hoparlor-fiyatlari", "Hoparlör"),
    ("projektor-fiyatlari", "Projektör"),
    ("islemci-fiyatlari", "İşlemci"),
    ("anakart-fiyatlari", "Anakart"),
    ("ram-fiyatlari", "RAM"),
    ("ekran-karti-fiyatlari", "Ekran Kartı"),
    ("bilgisayar-kasasi-fiyatlari", "Bilgisayar Kasası"),
    ("power-supply-fiyatlari", "Power Supply"),
    ("sogutucu-overlock-fiyatlari", "Soğutucu"),
    ("kasa-fani-fiyatlari", "Kasa Fanı"),
    ("optik-surucu-fiyatlari", "Optik Sürücü"),
    ("ssd-harddisk-fiyatlari", "SSD"),
    ("pc-harddisk-fiyatlari", "Harddisk"),
    ("tasinabilir-harddisk-fiyatlari", "Taşınabilir Harddisk"),
    ("tasinabilir-ssd-harddisk-fiyatlari", "Taşınabilir SSD"),
    ("usb-flash-bellek-fiyatlari", "USB Bellek"),
    ("hafiza-karti-fiyatlari", "Hafıza Kartı"),
    ("nas-uniteleri-fiyatlari", "NAS"),
    ("modem-fiyatlari", "Modem"),
    ("router-fiyatlari", "Router"),
    ("access-point-fiyatlari", "Access Point"),
    ("menzil-genisletici-fiyatlari", "Menzil Genişletici"),
    ("switch-fiyatlari", "Switch"),
    ("kablosuz-adaptor-ve-aksesuar-fiyatlari", "Kablosuz Adaptör"),
    ("lazer-yazici-fiyatlari", "Lazer Yazıcı"),
    ("cok-islevli-yazici-fiyatlari", "Çok İşlevli Yazıcı"),
    ("tankli-yazici-fiyatlari", "Tanklı Yazıcı"),
    ("tarayicilar-fiyatlari", "Tarayıcı"),
    ("kartus-fiyatlari", "Kartuş"),
    ("cep-telefonu-aksesuari-fiyatlari", "Cep Telefonu Aksesuarı"),
    ("tasinabilir-sarj-cihazi-fiyatlari", "Powerbank"),
    ("notebook-aksesuari-fiyatlari", "Notebook Aksesuarı"),
    ("kablo-ve-donusturuculer-fiyatlari", "Kablo ve Dönüştürücü"),
    ("network-kablo-fiyatlari", "Network Kablo"),
    ("usb-urunler-fiyatlari", "USB Ürünler"),
    ("harddisk-aksesuari-fiyatlari", "Harddisk Aksesuarı"),
    ("monitor-aski-aparati-fiyatlari", "Monitör Askı Aparatı"),
    ("kulaklik-mouse-standi-fiyatlari", "Kulaklık / Mouse Standı"),
    ("tv-aksesuari-fiyatlari", "TV Aksesuarı"),
]

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "incehesap_category", "brand", "in_stock", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Incehesap")
OUTPUT_FILE = os.path.join(data_dir, f"incehesap_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("incehesap")

_TOTAL_RX = re.compile(r"([\d.]+)\s*adet ürün")
_PAGE_RX = re.compile(r"/sayfa-(\d+)/")
_ID_RX = re.compile(r"-fiyati-(\d+)/?$")
_PRICE_RX = re.compile(r"(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d{1,2}))?\s*(?:TL|₺)")
CATEGORY_SITEMAP = BASE_URL + "/sitemap/categories.php"
_CAT_RX = re.compile(r"<loc>https://www\.incehesap\.com/([^/<]+-fiyatlari)/?</loc>")
_FILTERED_VIEWS = ("gaming-", "en-ucuz-", "pc-hocasi-")


def fetch_page(session, slug, page):
    """Returns the HTML of one category page, '' for a missing page, None after all retries fail."""
    url = f"{BASE_URL}/{slug}/" + (f"sayfa-{page}/" if page > 1 else "")
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{slug} page {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("%s page %d: 404", slug, page)
                return ""
            r.raise_for_status()
            if "data-product" not in r.text and "adet ürün" not in r.text:
                raise ValueError("no product list in the page (challenge page?)")
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors, challenge pages
            log.warning("%s page %d attempt %d/%d failed: %s", slug, page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def num(value):
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)):
        return round(float(value), 2)
    text = str(value).strip()
    if "," in text:  # "98.999,00" Turkish format
        text = text.replace(".", "").replace(",", ".")
    try:
        return round(float(text), 2)
    except ValueError:
        return None


def load_json(raw):
    if not raw:
        return {}
    try:
        data = json.loads(htmllib.unescape(raw))
        return data if isinstance(data, dict) else {}
    except ValueError:
        return {}


def text_price(el):
    m = _PRICE_RX.search(el.get_text(" ").replace("\xa0", " "))
    if not m:
        return None
    return round(float(m.group(1).replace(".", "") + "." + (m.group(2) or "0")), 2)


def parse_page(html):
    soup = BeautifulSoup(html, "lxml")
    text = soup.get_text(" ")
    m = _TOTAL_RX.search(text)
    total = int(m.group(1).replace(".", "")) if m else None
    last = max([int(p) for a in soup.find_all("a", href=True) for p in _PAGE_RX.findall(a["href"])] or [1])
    # Only the category's own grid; the page also carries swiper / best-seller widgets with other products.
    cards = soup.select("#product-grid > [data-product]") or soup.select("div.product[data-product]")
    return cards, total, last


def to_row(card, label):
    data = load_json(card.get("data-product"))
    ga = load_json(card.get("data-gaitem"))
    href = card.get("href") or data.get("url") or ga.get("url") or ""
    if not href and card.find("a", href=True):
        href = card.find("a", href=True)["href"]
    name = " ".join(str(data.get("name") or ga.get("item_name") or card.get("title") or "").split())
    price = num(data.get("price"))
    if price is None:
        price = num(ga.get("price"))
    if price is None:
        price = text_price(card)
    code = str(data.get("id") or ga.get("item_id") or ga.get("id") or "")
    if not code:
        m = _ID_RX.search(href)
        code = m.group(1) if m else ""
    site_category = " / ".join(str(v) for v in (
        data.get("category"), ga.get("item_category"), ga.get("item_category2"), ga.get("item_category3"),
    ) if v)
    brand = str(data.get("brand") or ga.get("item_brand") or "")
    text = card.get_text(" ").lower()
    in_stock = not any(w in text for w in ("tükendi", "stokta yok", "gelince haber ver"))
    return tuik08.with_category(
        name, price, tuik08.classify_any(name, f"{site_category} {label}"),
        category=label,
        incehesap_category=site_category,
        brand=brand,
        in_stock=in_stock,
        product_code=code,
        url=(BASE_URL + href) if href.startswith("/") else href,
    )


def all_categories(session):
    """Every category in the site's category sitemap, minus the filtered views (gaming-*, en-ucuz-*)."""
    while True:  # only a block (403/429/503, challenge) repeats this request, after a wait
        r = session.get(CATEGORY_SITEMAP, timeout=REQUEST_TIMEOUT)
        if not (blockwait.blocked(r) and blockwait.wait(f"category sitemap: HTTP {r.status_code}", r.headers.get("Retry-After"))):
            break
    r.raise_for_status()
    known = dict(CATEGORIES)
    slugs = [s for s in dict.fromkeys(_CAT_RX.findall(r.text))
             if not s.lower().startswith(_FILTERED_VIEWS)]
    return [(s, known.get(s, s.rsplit("-fiyatlari", 1)[0].replace("-", " ").title())) for s in slugs]


def main():
    parser = argparse.ArgumentParser(description="İncehesap scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. notebook-fiyatlari (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every category of the site (category sitemap), not only TÜİK 08")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:  # first visit picks up the Cloudflare cookie
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)

    base = all_categories(session) if args.all_categories else CATEGORIES
    if args.all_categories:
        log.info("category sitemap: %d categories", len(base))
    categories = [c for c in base if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in base}]
    listed = 0  # sum of the "<n> adet ürün" counters (parent categories overlap their children)

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        page, last_page = 1, 1
        while True:
            if args.max_pages and page > args.max_pages:
                break
            html = fetch_page(session, slug, page)
            if html is None:
                failed.append(f"{slug} page {page}")
                break
            if not html:
                break
            cards, total, last = parse_page(html)
            last_page = max(last_page, last)
            if page == 1:
                listed += total or 0
                log.info("%s: %s products, %d pages", slug, total, last_page)
            added = 0
            for card in cards:
                row = to_row(card, label)
                key = row["product_code"] or row["url"]
                # out-of-stock cards carry "price": 0 and no visible price; nothing to record
                if not key or key in seen or not row["product_name"] or not row["price"]:
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d cards, %d new (total %d)", slug, page, last_page, len(cards), added, len(rows))
            if args.limit and len(rows) >= args.limit:
                break
            if page >= last_page or not cards:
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
