"""
Vestel (vestel.com.tr) scraper.

vestel.com.tr renders its product listing pages (PLP) on the server. Category URLs look like
``/<slug>-c-<id>``; the grid's own infinite-scroll script fetches the next batch with

    GET /<slug>-c-<id>?page=N&dropListingPageSize=S&contentOnly=true

and ``contentOnly=true`` returns only the grid section (smaller HTML). The page size is honoured
(``dropListingPageSize=96`` works), and the grid carries ``data-total-pages``.

Each card is ``<div class="plp-card ..." data-product-id=".." data-an-product-code=".."
data-an-product-name=".." data-an-brand=".." data-an-product-type=".." data-an-sub-product-type=".."
data-an-original-price=".." data-an-quantity=".." ...>`` (analytics attributes), with the price shown
to everyone in ``.plp-card-price__sale`` ("58.699 TL"), the members-only price in
``.plp-card-price__member-amount`` and a struck-through list price in ``.plp-card-price__list``.

Top-level tabs (``tv-ses-c-2``, ``beyaz-esya-c-1`` ...) are landing pages without a grid, so the
scraper walks the column-title categories of the mega menu instead. Vestel no longer sells phones,
tablets or computers on its site (2026-12-18); TÜİK 08 coverage is TVs, headphones, speakers,
smart watches and TV accessories. ``--all-categories`` walks the whole store (white goods, built-in,
small appliances, air conditioning, spare parts ...).

Output: InflationItems/Datas/08_Communication/Vestel/vestel_YYYY-MM-DD.csv
"""

import argparse
import csv
import html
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

BASE_URL = "https://www.vestel.com.tr"
REQUEST_TIMEOUT = 60
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)
PAGE_SIZE = 96
DEFAULT_MAX_PAGES = 50

# TÜİK 08 categories (mega menu "Elektronik" + "Akıllı Ürünler", 2026-12-18).
CATEGORIES = [
    ("televizyonlar-c-26", "Televizyonlar"),
    ("tum-kulakliklar-c-2039", "Kulaklıklar"),
    ("hoparlorler-c-23", "Bluetooth Hoparlörler"),
    ("akilli-saat-c-992", "Akıllı Saatler"),
    ("akilli-saat-kordonu-c-1983", "Akıllı Saat Kordonu"),
    ("televizyon-aksesuar-ve-bakim-urunleri-c-2569", "Televizyon Aksesuar ve Bakım Ürünleri"),
    ("hareketli-televizyon-standi-c-2447", "Hareketli Televizyon Stantları"),
]

# The rest of the store (mega menu column titles + leaves that have no column title).
OTHER_CATEGORIES = [
    ("buzdolabi-c-13", "Buzdolapları"),
    ("derin-dondurucular-c-15", "Derin Dondurucular"),
    ("camasir-makineleri-c-14", "Çamaşır Makineleri"),
    ("kurutma-makineleri-c-16", "Kurutma Makineleri"),
    ("bulasik-makineleri-c-11", "Bulaşık Makineleri"),
    ("firinlar-c-2031", "Fırınlar"),
    ("tum-ocaklar-c-1996", "Ocaklar"),
    ("aspiratorler-c-10", "Aspiratörler"),
    ("su-sebilleri-c-21", "Su Sebilleri"),
    ("ankastre-setler-c-33", "Ankastre Setler"),
    ("ankastre-firinlar-c-30", "Ankastre Fırınlar"),
    ("ankastre-ocaklar-c-32", "Ankastre Ocaklar"),
    ("ankastre-davlumbazlar-c-29", "Ankastre Davlumbazlar"),
    ("ankastre-bulasik-makineleri-c-28", "Ankastre Bulaşık Makineleri"),
    ("ankastre-buzdolabi-c-1312", "Ankastre Buzdolabı"),
    ("kahve-makineleri-c-1350", "Kahve Makineleri"),
    ("icecek-hazirlama-c-1978", "İçecek Hazırlama"),
    ("karistirici-ve-dograyici-c-1988", "Karıştırıcı ve Doğrayıcılar"),
    ("mixgo-blenderlar-c-36", "MIX&GO"),
    ("elektrikli-pisiriciler-c-1979", "Elektrikli Pişiriciler"),
    ("elektrikli-supurgeler-c-34", "Süpürgeler"),
    ("utuler-c-38", "Ütüler"),
    ("kisisel-bakim-urunleri-c-35", "Kişisel Bakım"),
    ("vesplus-c-9", "Temizlik ve Bakım Ürünleri"),
    ("klimalar-c-40", "Klimalar"),
    ("isiticilar-c-39", "Elektrikli Isıtıcılar"),
    ("termosifonlar-c-41", "Termosifonlar"),
    ("vantilatorler-c-42", "Vantilatörler"),
    ("akilli-kameralar-c-1402", "Akıllı Kameralar"),
    ("akilli-priz-c-1345", "Akıllı Prizler"),
    ("akilli-kapi-zili-c-1991", "Akıllı Kapı Zilleri"),
    ("odeme-sistemleri-c-2554", "Yazarkasa POS Cihazları"),
    ("elektrikli-arac-sarj-istasyonu-c-1620", "Elektrikli Araç Şarj İstasyonları"),
    ("yedek-parca-ve-aksesuarlar-c-991", "Yedek Parça ve Aksesuarlar"),
]

# Vestel's own taxonomy (data-an-product-type) where it maps cleanly; the name rule still wins when it
# says accessory (a TV wall mount listed under "Televizyonlar").
SITE_CODES = {
    "televizyonlar-c-26": tuik08.TELEVISION,
    "tum-kulakliklar-c-2039": tuik08.AUDIO_VIDEO,
    "hoparlorler-c-23": tuik08.AUDIO_VIDEO,
    "akilli-saat-c-992": tuik08.OTHER_DEVICES,
    "akilli-saat-kordonu-c-1983": tuik08.ACCESSORIES,
    "televizyon-aksesuar-ve-bakim-urunleri-c-2569": tuik08.ACCESSORIES,
    "hareketli-televizyon-standi-c-2447": tuik08.ACCESSORIES,
}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "product_type_group", "product_type", "sub_product_type", "brand", "regular_price",
    "member_price", "original_price", "quantity", "product_id", "product_code", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Vestel")
OUTPUT_FILE = os.path.join(data_dir, f"vestel_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("vestel")

CARD_SPLIT = re.compile(r'<div\s+class="plp-card plp-card')
RE_AN = re.compile(r'data-an-([a-z\-]+)="([^"]*)"')
RE_SALE = re.compile(r'plp-card-price__sale[^>]*>\s*([^<]*)<')
RE_MEMBER = re.compile(r'plp-card-price__member-amount[^>]*>\s*([^<]*)<')
RE_LIST = re.compile(r'plp-card-price__list[^>]*>\s*([^<]*)<')
RE_URL = re.compile(r'href="([^"]*-p-\d+)"')
RE_TOTAL_PAGES = re.compile(r'data-plp-grid[^>]*data-total-pages="(\d+)"')
REQUEST_TIMES = []


def get(session, url, params=None):
    """GET with retries; returns the text or None. Waits on a block (blockwait), stops the run on a 429
    that outlasts the block-wait budget."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            t = time.time()
            r = session.get(url, params=params, timeout=REQUEST_TIMEOUT)
            REQUEST_TIMES.append(time.time() - t)
            if blockwait.blocked(r) and blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 429:
                log.error("429 Too Many Requests at %s, stopping", url)
                sys.exit(2)
            if r.status_code == 404:
                log.warning("%s: 404, category slug may have changed", url)
                return None
            r.raise_for_status()
            blockwait.ok()
            return r.content.decode("utf-8", "replace")
        except SystemExit:
            raise
        except Exception as e:
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tl(text):
    """'58.699 TL' / '1.299,90 TL' / '58699.00' -> float."""
    if not text:
        return None
    t = re.sub(r"[^\d,\.]", "", text)
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        return round(float(t), 2)
    except ValueError:
        return None


def classify(name, hint, slug):
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, hint) not in {tuik08.ACCESSORIES}:
        return site
    return tuik08.classify_any(name, hint)


def parse_cards(page_html, slug, label):
    rows = []
    for card in CARD_SPLIT.split(page_html)[1:]:
        an = {k: html.unescape(v) for k, v in RE_AN.findall(card[:4000])}
        pid = re.search(r'data-product-id="(\d+)"', card[:4000])
        name = re.sub(r"\s+", " ", an.get("product-name", "")).strip()
        if not name:
            continue
        sale = RE_SALE.search(card)
        member = RE_MEMBER.search(card)
        listp = RE_LIST.search(card)
        url = RE_URL.search(card)
        price = tl(sale.group(1)) if sale else tl(an.get("original-price"))
        hint = f"{an.get('product-type', '')} {an.get('sub-product-type', '')} {label}"
        rows.append(tuik08.with_category(
            name, price, classify(name, hint, slug),
            category=label,
            product_type_group=an.get("product-type-group", ""),
            product_type=an.get("product-type", ""),
            sub_product_type=an.get("sub-product-type", ""),
            brand=an.get("brand", ""),
            regular_price=tl(listp.group(1)) if listp else price,
            member_price=tl(member.group(1)) if member else None,
            original_price=tl(an.get("original-price")),
            quantity=an.get("quantity", ""),
            product_id=pid.group(1) if pid else "",
            product_code=an.get("product-code", ""),
            url=BASE_URL + url.group(1) if url and url.group(1).startswith("/") else (url.group(1) if url else ""),
        ))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Vestel scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Pages ({PAGE_SIZE} products each) per category, 0 = all (default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. televizyonlar-c-26 (repeatable)")
    parser.add_argument("--all-categories", action="store_true", help="Walk the whole store, not only TÜİK 08")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    every = CATEGORIES + OTHER_CATEGORIES
    if args.category:
        labels = dict(every)
        categories = [(s, labels.get(s, s)) for s in args.category]
    else:
        categories = every if args.all_categories else list(CATEGORIES)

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
            blockwait.pause(*PAGE_DELAY)
            params = {"page": page, "dropListingPageSize": PAGE_SIZE, "contentOnly": "true"}
            text = get(session, f"{BASE_URL}/{slug}", params=params)
            if text is None:
                failed.append(f"{slug} page {page}")
                break
            tp = RE_TOTAL_PAGES.search(text)
            total_pages = int(tp.group(1)) if tp else 1
            products = parse_cards(text, slug, label)
            if not products:
                break
            added = 0
            for row in products:
                key = row["product_id"] or row["url"]
                if key in seen or row["price"] is None:
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d/%d: %d cards, %d new (total %d)", slug, page, total_pages, len(products), added, len(rows))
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
