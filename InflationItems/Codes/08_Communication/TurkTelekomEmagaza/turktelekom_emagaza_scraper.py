"""
Türk Telekom eMağaza (emagaza.turktelekom.com.tr) device scraper.

The device shop is a Drupal Commerce site. No JSON listing path was found: ``/jsonapi`` answers but
lists no resources, and ``?_format=json`` on a product page needs a Drupal permission ("view any
unpublished content"). Category pages are server-rendered HTML, so this scraper parses them
(HTML fallback):

    GET /tr/<category>?page=N        (N is 0-based, 15 products per page)

Card markup (checked live 2026-12-18): each card is an ``a.dls-device-card`` with
``href="/tr/<type>/<brand>/<slug>?v=<variationId>"`` (type: products, tablets, wifi-devices,
accessories), an ``<h3>`` name (e.g. "APPLE IPHONE 18 PRO MAX 512GB") and the price text, e.g.

    "166.999 TL Kredi Kartı ile Peşin"                                  -> cash price
    "Faturaya Ek 6.100 TL x6 Ay Taksitli"                               -> bill instalment only
    "Faturaya Ek 12.000 TL Kredi Kartı ile Peşin 2.000 TL x6 Ay ..."    -> both: cash price is used

The device count is in ``.plp-device-count .count-span`` ("57 Cihaz görüntüleniyor"); pages =
ceil(count / 15). "Popular searches" and footer links to products are not cards and are ignored.

Cash rows get ``price`` = the cash price. Bill-instalment-only rows get ``price`` = monthly x months,
with ``payment_type`` = "faturaya_ek" and the monthly amount and month count in their own columns.

The telecom tariff scraper already writes ``Datas/08_Communication/TurkTelekom/turktelekom_*.csv``, so
this one writes to its own folder:

Output: InflationItems/Datas/08_Communication/TurkTelekomEmagaza/turktelekom_emagaza_YYYY-MM-DD.csv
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
from urllib.parse import parse_qs, urlsplit

from bs4 import BeautifulSoup
from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://emagaza.turktelekom.com.tr"
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
PER_PAGE = 15

# (path, label): the whole device shop. /tr/dijital-servisler (Muud, McAfee, ... service pages) has no
# price on its listing, so it is left out.
CATEGORIES = [
    ("/tr/akilli-telefon", "Akıllı Telefon"),
    ("/tr/tablet", "Tablet"),
    ("/tr/modem", "Modem"),
    ("/tr/aksesuarlar", "Aksesuarlar"),
]

# Site category -> TÜİK code. The name rule wins when it says accessory / peripheral / not-in-basket;
# "Aksesuarlar" holds watches, headphones and chargers alike, so it is classified by name only.
SITE_CODES = {
    "/tr/akilli-telefon": tuik08.MOBILE_PHONE,
    "/tr/tablet": tuik08.COMPUTER,
    "/tr/modem": tuik08.PERIPHERALS,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "brand", "payment_type", "monthly_price", "months", "product_code", "url",
]

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "TurkTelekomEmagaza")
OUTPUT_FILE = os.path.join(data_dir, f"turktelekom_emagaza_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("turktelekom_emagaza")

_AMOUNT = r"(\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?|\d+(?:,\d{1,2})?)"
_CASH_RX = re.compile(_AMOUNT + r"\s*TL\s*Kredi\s*Kart", re.I)
_INSTALMENT_RX = re.compile(_AMOUNT + r"\s*TL\s*x\s*(\d+)\s*Ay", re.I)
_ANY_TL_RX = re.compile(_AMOUNT + r"\s*TL")


def fetch_page(session, path, page):
    """Returns the HTML of ``<path>?page=N`` or None after all retries fail."""
    url = BASE_URL + path
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, params={"page": page} if page else None, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r) and blockwait.wait(f"{path} page {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                attempt -= 1  # a block does not use up an error retry
                continue
            if r.status_code == 404:
                log.warning("%s: 404, category path may have changed", path)
                return None
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors, 5xx
            log.warning("%s page %d attempt %d/%d failed: %s", path, page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def tl(text):
    """'166.999' -> 166999.0, '5.916,58' -> 5916.58"""
    try:
        return round(float(text.replace(".", "").replace(",", ".")), 2)
    except (AttributeError, ValueError):
        return None


def card_nodes(html):
    """([(href, card)], device count or None). Cards are ``a.dls-device-card``; the "popular searches"
    and footer links to products are not cards and are ignored."""
    soup = BeautifulSoup(html, "lxml")
    out, seen = [], set()
    for a in soup.select("a.dls-device-card[href]"):
        if a["href"] not in seen:
            seen.add(a["href"])
            out.append((a["href"], a))
    count = soup.select_one(".plp-device-count .count-span")
    total = int(count.get_text(strip=True)) if count and count.get_text(strip=True).isdigit() else None
    return out, total


def classify(name, hint, path):
    site = SITE_CODES.get(path)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def to_row(href, node, label, path):
    heading = node.find(["h3", "h2", "h4"])
    name = " ".join((heading.get_text(" ") if heading else "").split())
    if not name:
        return None
    text = " ".join(node.get_text(" ").replace("\xa0", " ").split())
    payment, price, monthly, months = "", None, None, None
    m = _CASH_RX.search(text)
    if m:
        payment, price = "pesin", tl(m.group(1))
    else:
        m = _INSTALMENT_RX.search(text)
        if m:
            monthly, months = tl(m.group(1)), int(m.group(2))
            payment = "faturaya_ek" if "fatura" in text.lower() else "taksit"
            price = round(monthly * months, 2) if monthly is not None and months else None
        else:
            m = _ANY_TL_RX.search(text)
            if m:
                payment, price = "bilinmiyor", tl(m.group(1))
    parts = urlsplit(href)
    segs = [s for s in parts.path.split("/") if s]
    brand = segs[2].upper() if len(segs) > 2 else ""
    variation = (parse_qs(parts.query).get("v") or [""])[0]
    return tuik08.with_category(
        name, price, classify(name, label, path),
        category=label,
        brand=brand,
        payment_type=payment,
        monthly_price=monthly,
        months=months,
        product_code=variation or (segs[-1] if segs else ""),
        url=(BASE_URL + href) if href.startswith("/") else href,
    )


def main():
    parser = argparse.ArgumentParser(description="Türk Telekom eMağaza device scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=0,
                        help=f"Pages ({PER_PAGE} products each) per category, 0 = all the site reports (default)")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this path, e.g. /tr/akilli-telefon (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole shop (same as the default: /tr/dijital-servisler lists no prices)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(p, p) for p in args.category if p not in {c[0] for c in CATEGORIES}]

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)

    try:
        while True:
            hr = session.get(BASE_URL + "/tr", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page: %s", e)
    blockwait.pause(*PAGE_DELAY)

    rows, seen, failed, no_price, totals = [], set(), [], 0, {}
    for path, label in categories:
        page, pages = 0, None
        while (pages is None or page < pages) and (not args.max_pages or page < args.max_pages):
            html = fetch_page(session, path, page)
            if html is None:
                failed.append(f"{path} page {page}")
                break
            cards, total = card_nodes(html)
            if pages is None:
                totals[path] = total
                pages = math.ceil(total / PER_PAGE) if total else None
            added = 0
            for href, node in cards:
                row = to_row(href, node, label, path)
                if row is None:
                    continue
                key = row["product_code"] or row["url"]
                if key in seen:
                    continue
                if row["price"] is None:
                    no_price += 1
                    continue
                seen.add(key)
                rows.append(row)
                added += 1
            log.info("%s page %d: %d cards, %d new (total %d)", path, page, len(cards), added, len(rows))
            if not cards or not added:  # past the last page Drupal repeats the last page or shows none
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
        log.warning("%d cards had no price and were skipped", no_price)
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products (%d cash, %d bill instalment) to %s", len(rows),
             sum(r["payment_type"] == "pesin" for r in rows),
             sum(r["payment_type"] == "faturaya_ek" for r in rows), OUTPUT_FILE)
    log.info("%s", blockwait.summary())


if __name__ == "__main__":
    main()
