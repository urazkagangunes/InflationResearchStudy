"""
İtopya (itopya.com) scraper.

itopya.com has no public JSON listing API (no __NEXT_DATA__, no ld+json ItemList, no search XHR
that answers JSON; /XmlFeed/ is disallowed in robots.txt). Category pages are server-rendered
HTML, so this scraper parses them (HTML fallback):

    GET /<slug>_k<id>?pg=N

``pg`` is cumulative: ``?pg=3`` renders products 1..60 in one page (page title "... - Sayfa 3"),
20 per step, which is how the site's infinite scroll pre-renders for SEO. So the scraper reads
``?pg=1`` for the "<n> ürün bulundu" total and then one ``?pg=ceil(n/20)`` page (capped by
``--max-pages``) that holds the whole category. (checked 2026-12-18 in a browser: notebook_k14
"315 ürün bulundu", pg=3 starts with the same products as pg=1 and is ~2.4x longer.)

Card markup (2026-12): ``div.product[data-urun-id]`` > ``h2.truncate-text a.title`` (name, href
``..._u<id>``), ``.product-price strong`` (price shown on the card), ``.product-price-warning``
("Sepette 11.499,00 TL", the cart price of a campaign), the struck-through regular price in the
same ``.product-price`` block.

Cards without a price are out-of-stock products; the site lists them after the in-stock ones and
they are skipped (no price to record). ``--all-categories`` reads every leaf category (``_k<id>``)
from the category sitemap ``/xml/itopya_categories_0.xml`` instead of ``CATEGORIES``. The product
sitemaps (``/xml/itopya_products_0..7.xml``) listed 6,975 product URLs on 2026-12-18.
(Live-checked 2026-12-18 from a Turkish home IP with curl_cffi: no challenge, ~0.3 s per page.)

Output: InflationItems/Datas/08_Communication/Itopya/itopya_YYYY-MM-DD.csv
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

BASE_URL = "https://www.itopya.com"
REQUEST_TIMEOUT = 45
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
PER_PAGE = 20  # products added by each pg step
DEFAULT_MAX_PAGES = 50  # 50 x 20 = 1000 products per category

# (slug, label). From https://www.itopya.com/xml/itopya_categories_0.xml (2026-12-18), TÜİK 08 scope
# only: consoles, games, gamepads, gaming chairs/desks, software, small home appliances and IP security
# cameras are left out.
CATEGORIES = [
    ("notebook_k14", "Notebook"),
    ("tablet_k24", "Tablet"),
    ("gaming_k85", "Hazır Sistem (Gaming)"),
    ("all-in-one_k86", "All In One"),
    ("workstation_k87", "Workstation"),
    ("mini-pc_k162", "Mini PC"),
    ("monitor_k5", "Monitör"),
    ("klavye_k6", "Klavye"),
    ("mouse_k15", "Mouse"),
    ("mouse-pad_k21", "Mouse Pad"),
    ("webcam_k208", "Webcam"),
    ("kulaklik_k18", "Kulaklık"),
    ("ses-sistemi_k30", "Ses Sistemi"),
    ("mikrofon_k31", "Mikrofon"),
    ("ses-karti_k22", "Ses Kartı"),
    ("projeksiyon_k55", "Projeksiyon"),
    ("aksiyon-kamerasi_k209", "Aksiyon Kamerası"),
    ("goruntu-aktarici-kaydedici_k35", "Görüntü Aktarıcı / Kaydedici"),
    ("islemci_k8", "İşlemci"),
    ("anakart_k9", "Anakart"),
    ("rambellek_k10", "RAM"),
    ("ekran-karti_k11", "Ekran Kartı"),
    ("bilgisayar-kasalari_k16", "Bilgisayar Kasası"),
    ("powersupply_k17", "Power Supply"),
    ("islemci-sogutucular_k78", "İşlemci Soğutucu"),
    ("kasa-fanlari_k82", "Kasa Fanı"),
    ("ssd_k20", "SSD"),
    ("sabit-disk_k25", "Sabit Disk"),
    ("tasinabilir-disk_k89", "Taşınabilir Disk"),
    ("masaustu-harici-disk_k90", "Masaüstü Harici Disk"),
    ("usb-bellek_k28", "USB Bellek"),
    ("flash-kart_k29", "Hafıza Kartı"),
    ("nas_k174", "NAS"),
    ("router_k44", "Router"),
    ("mesh_k43", "Mesh"),
    ("dsl-modem_k92", "DSL Modem"),
    ("vdsl-modem_k93", "VDSL Modem"),
    ("4g5g-router_k166", "4G/5G Router"),
    ("access-point_k94", "Access Point"),
    ("menzil-genisleticiler_k96", "Menzil Genişletici"),
    ("switchler_k46", "Switch"),
    ("wireless-adaptor_k97", "Wireless Adaptör"),
    ("powerline-adaptor_k95", "Powerline Adaptör"),
    ("ethernet-kartlari_k99", "Ethernet Kartı"),
    ("bluetooth-adaptor_k100", "Bluetooth Adaptör"),
    ("lazer-yazicilar_k101", "Lazer Yazıcı"),
    ("inkjet-yazicilar_k102", "Inkjet Yazıcı"),
    ("tankli-yazicilar_k103", "Tanklı Yazıcı"),
    ("kartus_k106", "Kartuş"),
    ("toner_k108", "Toner"),
    ("data-ve-sarj-kablolari_k128", "Data ve Şarj Kablosu"),
    ("ses-ve-goruntu-kablolari_k125", "Ses ve Görüntü Kablosu"),
    ("sarj-cihazlari_k167", "Şarj Cihazı"),
    ("notebook-cantasi_k153", "Notebook Çantası"),
    ("notebook-sogutuculari_k129", "Notebook Soğutucu"),
    ("notebook-standlari_k130", "Notebook Standı"),
    ("usb-coklayici_k139", "USB Çoklayıcı"),
    ("kart-okuyucu_k138", "Kart Okuyucu"),
    ("disk-kutulari_k136", "Disk Kutusu"),
    ("monitor-aski-aparati_k169", "Monitör Askı Aparatı"),
    ("kulaklik-standi_k168", "Kulaklık Standı"),
]

# İtopya's own taxonomy for device categories. The name rule keeps the last word when it says accessory,
# peripheral or not-in-basket (an MSI Claw handheld in "Notebook" is a console); accessory categories are
# classified by name only.
SITE_CODES = {
    "notebook_k14": tuik08.COMPUTER,
    "tablet_k24": tuik08.COMPUTER,
    "gaming_k85": tuik08.COMPUTER,
    "all-in-one_k86": tuik08.COMPUTER,
    "workstation_k87": tuik08.COMPUTER,
    "mini-pc_k162": tuik08.COMPUTER,
    "kulaklik_k18": tuik08.AUDIO_VIDEO,
    "ses-sistemi_k30": tuik08.AUDIO_VIDEO,
    "mikrofon_k31": tuik08.AUDIO_VIDEO,
    "projeksiyon_k55": tuik08.AUDIO_VIDEO,
    "aksiyon-kamerasi_k209": tuik08.AUDIO_VIDEO,
    **{slug: tuik08.PERIPHERALS for slug in (
        "monitor_k5", "klavye_k6", "mouse_k15", "webcam_k208", "ses-karti_k22", "goruntu-aktarici-kaydedici_k35",
        "islemci_k8", "anakart_k9", "rambellek_k10", "ekran-karti_k11", "bilgisayar-kasalari_k16",
        "powersupply_k17", "islemci-sogutucular_k78", "kasa-fanlari_k82", "ssd_k20", "sabit-disk_k25",
        "tasinabilir-disk_k89", "masaustu-harici-disk_k90", "usb-bellek_k28", "flash-kart_k29", "nas_k174",
        "router_k44", "mesh_k43", "dsl-modem_k92", "vdsl-modem_k93", "4g5g-router_k166", "access-point_k94",
        "menzil-genisleticiler_k96", "switchler_k46", "wireless-adaptor_k97", "powerline-adaptor_k95",
        "ethernet-kartlari_k99", "bluetooth-adaptor_k100", "lazer-yazicilar_k101", "inkjet-yazicilar_k102",
        "tankli-yazicilar_k103", "kartus_k106", "toner_k108",
    )},
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}
# Prebuilt PCs list their parts in the name ("... RTX 5070 ... 1TB SSD"), which the name rule reads as a
# peripheral; in computer categories only accessory / not-in-basket beat the site.
_NAME_WINS_COMPUTER = {tuik08.ACCESSORIES}
CATEGORY_SITEMAP = BASE_URL + "/xml/itopya_categories_0.xml"

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "brand", "regular_price", "basket_price", "in_stock", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Itopya")
OUTPUT_FILE = os.path.join(data_dir, f"itopya_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("itopya")

_TOTAL_RX = re.compile(r"([\d.]+)\s*ürün bulundu")
_PRICE_RX = re.compile(r"\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?|\d+(?:,\d{1,2})?")
_LEAF_RX = re.compile(r"<loc>https://www\.itopya\.com/([^<]+_k\d+)</loc>")


def fetch_page(session, slug, pg):
    """Returns the HTML of ``/<slug>?pg=N`` or None after all retries fail."""
    url = f"{BASE_URL}/{slug}"
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params={"pg": pg} if pg > 1 else None, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{slug} pg {pg}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("%s: 404, category slug may have changed", slug)
                return None
            r.raise_for_status()
            if "truncate-text" not in r.text and "ürün bulundu" not in r.text:
                raise ValueError("no product list in the page (challenge page?)")
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors, challenge pages
            log.warning("%s pg %d attempt %d/%d failed: %s", slug, pg, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tl(text):
    """'167.195,88 TL' -> 167195.88"""
    m = _PRICE_RX.search((text or "").replace("\xa0", " "))
    if not m:
        return None
    try:
        return round(float(m.group(0).replace(".", "").replace(",", ".")), 2)
    except ValueError:
        return None


def classify(name, hint, slug):
    site = SITE_CODES.get(slug)
    wins = _NAME_WINS_COMPUTER if site == tuik08.COMPUTER else _NAME_WINS
    if site and tuik08.classify(name, hint) not in wins:
        return site
    return tuik08.classify_any(name, hint)


def parse_cards(html):
    soup = BeautifulSoup(html, "lxml")
    total = None
    m = _TOTAL_RX.search(soup.get_text(" "))
    if m:
        total = int(m.group(1).replace(".", ""))
    return soup.select("div.product[data-urun-id]"), total


def to_row(card, label, slug):
    a = card.select_one("h2 a.title") or card.select_one("h2 a")
    if a is None:
        return None
    name = " ".join(a.get_text(" ").split())
    href = a.get("href") or ""
    box = card.select_one(".product-price")
    price = basket = regular = None
    if box is not None:
        strong = box.find("strong")
        price = tl(strong.get_text(" ")) if strong else None
        warn = box.select_one(".product-price-warning")
        if warn is not None and "sepette" in warn.get_text(" ").lower():
            basket = tl(warn.get_text(" ").lower().split("sepette", 1)[1])
        for el in box.find_all(["span", "del", "s", "div"]):
            if el is warn or el.find("strong") or "product-price-warning" in (el.get("class") or []):
                continue
            value = tl(el.get_text(" "))
            if value is not None and price is not None and value > price:
                regular = value
                break
    text = card.get_text(" ").lower()
    in_stock = price is not None and not any(w in text for w in ("tükendi", "stokta yok", "gelince haber ver"))
    brand = name.split()[0].upper() if name else ""  # the card has only a logo image; names start with the brand
    return tuik08.with_category(
        name, price, classify(name, label, slug),
        category=label,
        brand=brand,
        regular_price=regular if regular is not None else price,
        basket_price=basket,
        in_stock=in_stock,
        product_code=card.get("data-urun-id") or "",
        url=(BASE_URL + href) if href.startswith("/") else href,
    )


def all_categories(session):
    """Every leaf category (``<slug>_k<id>``) listed in the site's category sitemap."""
    while True:  # only a block (403/429/503, challenge) repeats this request, after a wait
        r = session.get(CATEGORY_SITEMAP, timeout=REQUEST_TIMEOUT)
        if not (blockwait.blocked(r) and blockwait.wait(f"category sitemap: HTTP {r.status_code}", r.headers.get("Retry-After"))):
            break
    r.raise_for_status()
    slugs = list(dict.fromkeys(_LEAF_RX.findall(r.text)))
    known = dict(CATEGORIES)
    return [(s, known.get(s, s.rsplit("_k", 1)[0].replace("-", " ").title())) for s in slugs]


def main():
    parser = argparse.ArgumentParser(description="İtopya scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. notebook_k14 (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every leaf category of the site (category sitemap), not only TÜİK 08")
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

    base = all_categories(session) if args.all_categories else CATEGORIES
    if args.all_categories:
        log.info("category sitemap: %d leaf categories", len(base))
    categories = [c for c in base if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in base}]

    rows, seen, failed = [], set(), []
    for slug, label in categories:
        html = fetch_page(session, slug, 1)
        if html is None:
            failed.append(slug)
            continue
        cards, total = parse_cards(html)
        pages = math.ceil((total or 0) / PER_PAGE) or 1
        if args.limit:  # only as many pages as the limit needs
            pages = min(pages, math.ceil(max(args.limit - len(rows), 1) / PER_PAGE))
        if args.max_pages:
            pages = min(pages, args.max_pages)
        log.info("%s: %s products, reading pg=%d", slug, total, pages)
        if pages > 1:
            blockwait.pause(*PAGE_DELAY)
            html = fetch_page(session, slug, pages)
            if html is None:
                failed.append(f"{slug} pg {pages}")
            else:
                cards, _ = parse_cards(html)
        added = 0
        for card in cards:
            row = to_row(card, label, slug)
            if row is None:
                continue
            key = row["product_code"] or row["url"]
            if key in seen or not row["product_name"] or row["price"] is None:
                continue
            seen.add(key)
            rows.append(row)
            added += 1
        log.info("%s: %d cards, %d new (total %d)", slug, len(cards), added, len(rows))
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
