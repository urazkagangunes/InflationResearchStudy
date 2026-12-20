"""
Turkcell Pasaj (turkcell.com.tr/pasaj) scraper.

Pasaj is a Next.js (app router) site. Every category page is server-rendered and carries its
product cards inside the React flight data (``self.__next_f.push([1, "..."])`` script chunks):

    GET /pasaj/c/<slug>-<id>?page=N

The decoded flight text holds ``"initialInfiniteProductsData":{"pages":[{"paging":{...},"items":[...]}]}``
with 48 cards per page (``pageSize`` cannot be raised) and ``paging.totalPage`` / ``totalCount``.
There is no public JSON API for the listing; the infinite scroll uses the same ``?page=N`` route.
(checked 2026-12-18.)

Card prices come in three shapes:

* ``price.salePriceText`` "14.499"           -> cash price (``price_type`` = ``cash``)
* ``contractedPrice.priceText`` "36.333"     -> only "Kartsız 36.333 TL'den başlayan taksitlerle"
  (monthly Financell instalment, mostly Android phones). The product page has
  ``<meta name="cashPrice" content="108999.0 TL">`` and ``<meta name="priceText" content="TL x 3 AY">``,
  so for these cards one product-page request is made (``--no-details`` skips them). ``price`` is
  the cash price when the product page has one (``cash_product_page``), else monthly x months
  (``installment_total``).
* ``priceReplacement`` ("Hediye Ürün", gift items) -> no price, skipped.

Output: InflationItems/Datas/08_Communication/TurkcellPasaj/turkcellpasaj_YYYY-MM-DD.csv
"""

import argparse
import csv
import json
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

BASE_URL = "https://www.turkcell.com.tr"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)

# Top menu categories (menuLevel 1 of the Pasaj mega menu, 2026-12-18). The default run walks the
# tech ones; --all-categories reads the menu from the home page (falls back to ALL_CATEGORIES).
TECH_CATEGORIES = [
    ("cep-telefonu-352", "Cep Telefonu-Aksesuar"),
    ("bilgisayar-tablet-355", "Bilgisayar-Tablet"),
    ("tv-ses-sistemleri-370", "TV-Ses Sistemleri"),
    ("hobi-oyun-356", "Hobi-Oyun"),
]
ALL_CATEGORIES = TECH_CATEGORIES + [
    ("elektrikli-ev-aletleri-360", "Elektrikli Ev Aletleri"),
    ("saglik-ve-kisisel-bakim-urunleri-367", "Sağlık-Kişisel Bakım"),
    ("ev-yasam-439", "Ev-Yaşam"),
    ("kurumsal-1011", "Kurumsal"),
    ("spor-ve-outdoor-urunleri-441", "Spor-Outdoor"),
]

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "turkcell_category", "brand", "price_type", "cash_price", "original_price",
    "installment_monthly", "installment_months", "discount_text", "in_stock", "product_id", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "TurkcellPasaj")
OUTPUT_FILE = os.path.join(data_dir, f"turkcellpasaj_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("turkcellpasaj")
_FLIGHT = re.compile(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)')
_KEY = '"initialInfiniteProductsData":'


def get(session, url, referer=None):
    """GET with retries; returns the response text or None."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, headers={"Referer": referer or BASE_URL + "/pasaj"}, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("404: %s", url)
                return None
            if r.status_code == 429:
                log.error("429 Too Many Requests at %s, stopping", url)
                sys.exit(2)
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def flight_text(html):
    return "".join(json.loads(m) for m in _FLIGHT.findall(html))


def parse_listing(html):
    """Returns the first ``pages`` entry ({paging, items}) of initialInfiniteProductsData, or None."""
    text = flight_text(html)
    i = text.find(_KEY)
    if i < 0:
        return None
    obj, _ = json.JSONDecoder().raw_decode(text[i + len(_KEY):])
    pages = obj.get("pages") or []
    return pages[0] if pages else None


def menu_categories(html):
    """Top-level (menuLevel 1) categories from the home page's mega menu."""
    text = flight_text(html)
    found = re.findall(r'"title":"([^"]+)","link":"https://www\.turkcell\.com\.tr/pasaj/c/([a-z0-9-]+)"'
                       r'[^{}]*?"menuLevel":1', text)
    out, seen = [], set()
    for title, slug in found:
        if slug not in seen:
            seen.add(slug)
            out.append((slug, title))
    return out


def tl(text):
    """'72.519' / '1.149,90' / '108999.0 TL' -> float."""
    if text in (None, ""):
        return None
    s = re.sub(r"[^\d.,]", "", str(text))
    if not s:
        return None
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    try:
        return round(float(s), 2)
    except ValueError:
        return None


def product_page_prices(session, url, referer):
    """(cash_price, monthly, months) from a product page's <meta> tags."""
    html = get(session, url, referer)
    if not html:
        return None, None, None

    def meta(name):
        m = re.search(r'<meta name="%s" content="([^"]*)"' % name, html)
        return m.group(1) if m else None

    months = re.search(r"x\s*(\d+)\s*AY", meta("priceText") or "", re.I)
    return tl(meta("cashPrice")), tl(meta("price")), int(months.group(1)) if months else None


# Pasaj's own card category ("category.name" on each card) for device categories. Accessories have
# their own categories there ("Telefon Kılıfları", "MacBook Şarj Cihazları"), so for these the site
# wins over the name rules (which call "Nothing CMF Phone 1" an accessory and "Oppo A5 8 GB RAM" a
# peripheral). Everything else is classified by name + category.
_ASCII = str.maketrans("ıİşŞğĞüÜöÖçÇ", "iissgguuoocc")
SITE_CODES = [
    (re.compile(r"^(android|ios|tuslu|yenilenmis|5g destekli|yapay zeka) telefonlar$|^iphone\b"), tuik08.MOBILE_PHONE),
    (re.compile(r"^akilli (cocuk )?saatler$"), tuik08.OTHER_DEVICES),
    (re.compile(r"cantalari$|kiliflari$|kiliflar$"), tuik08.ACCESSORIES),
    (re.compile(r"tabletler$|^ipad\b|bilgisayarlar[i]?$|^laptoplar$|^macbook (air|pro|neo)$|^imac$|^mac mini$"),
     tuik08.COMPUTER),
    (re.compile(r"monitorler[i]?$|modemler$|yazicilar$"), tuik08.PERIPHERALS),
    (re.compile(r"kulakliklar[i]?$|^airpods$|hoparlorler$"), tuik08.AUDIO_VIDEO),
    (re.compile(r"^televizyonlar$|^(4k|8k|smart|qled|oled|android|google) tv$"), tuik08.TELEVISION),
]


def classify(name, category, label):
    key = category.translate(_ASCII).lower().strip()
    for rx, code in SITE_CODES:
        if rx.search(key):
            return code
    return tuik08.classify_any(name, f"{category} {label}")


def to_row(item, label):
    name = (item.get("name") or "").strip()
    category = (item.get("category") or {}).get("name") or ""
    url = (item.get("url") or "").split("?")[0]
    stock = (item.get("stock") or {}).get("status") or ""
    row = tuik08.with_category(
        name, None, classify(name, category, label),
        category=label, turkcell_category=category,
        brand=(item.get("brand") or {}).get("name") or "",
        price_type="", cash_price=None, original_price=None,
        installment_monthly=None, installment_months=None, discount_text="",
        in_stock=stock == "AVAILABLE" if stock else "",
        product_id=item.get("psiId") or "", url=url,
    )
    price = item.get("price")
    contracted = item.get("contractedPrice")
    if price:
        cash = tl(price.get("salePriceText"))
        row.update(price=cash, price_type="cash", cash_price=cash,
                   original_price=tl(price.get("originalPriceText")) or cash,
                   discount_text=price.get("discountText") or "")
    elif contracted:
        row.update(installment_monthly=tl(contracted.get("priceText")), price_type="contracted")
    return row


def main():
    parser = argparse.ArgumentParser(description="Turkcell Pasaj scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=0, help="Pages (48 products each) per category, 0 = all")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. cep-telefonu-352 (repeatable)")
    parser.add_argument("--all-categories", action="store_true", help="Walk every top category of the site")
    parser.add_argument("--no-details", action="store_true",
                        help="Do not open product pages for instalment-only cards (those rows are dropped)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    home = get(session, BASE_URL + "/pasaj", BASE_URL + "/")

    if args.category:
        known = dict(ALL_CATEGORIES)
        categories = [(s, known.get(s, s)) for s in args.category]
    elif args.all_categories:
        categories = (menu_categories(home) if home else []) or ALL_CATEGORIES
        log.info("all categories: %s", ", ".join(s for s, _ in categories))
    else:
        categories = TECH_CATEGORIES

    rows, seen, failed, skipped = [], set(), [], 0
    for slug, label in categories:
        page, total_pages = 1, None
        while True:
            if args.max_pages and page > args.max_pages:
                break
            if total_pages is not None and page > total_pages:
                break
            blockwait.pause(*PAGE_DELAY)
            url = f"{BASE_URL}/pasaj/c/{slug}" + (f"?page={page}" if page > 1 else "")
            html = get(session, url)
            data = parse_listing(html) if html else None
            if data is None:
                failed.append(f"{slug} page {page}")
                break
            paging = data.get("paging") or {}
            if total_pages is None:
                total_pages = int(paging.get("totalPage") or 1)
                log.info("%s: %s products, %d pages", slug, paging.get("totalCount"), total_pages)
            items = data.get("items") or []
            if not items:
                break
            added = 0
            for item in items:
                row = to_row(item, label)
                key = row["product_id"] or row["url"]
                if key in seen or not row["product_name"]:
                    continue
                seen.add(key)
                if row["price_type"] == "contracted":
                    if args.no_details:
                        skipped += 1
                        continue
                    blockwait.pause(*PAGE_DELAY)
                    cash, monthly, months = product_page_prices(session, row["url"], url)
                    monthly = monthly or row["installment_monthly"]
                    row.update(installment_monthly=monthly, installment_months=months)
                    if cash:
                        row.update(price=cash, cash_price=cash, original_price=cash, price_type="cash_product_page")
                    elif monthly and months:
                        row.update(price=round(monthly * months, 2), price_type="installment_total")
                if row["price"] is None:
                    skipped += 1
                    continue
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d new (total %d)", slug, page, total_pages, added, len(rows))
            page += 1
            if args.limit and len(rows) >= args.limit:
                break
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break

    if failed:
        log.warning("failed requests: %s", ", ".join(failed))
    if skipped:
        log.info("%d cards without a usable price skipped (gift items / instalment-only)", skipped)
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products (%d in stock) to %s; %s", len(rows),
             sum(r["in_stock"] is True for r in rows), OUTPUT_FILE, blockwait.summary())


if __name__ == "__main__":
    main()
