"""
Vodafone online device store ("Faturaya Ek", vodafone.com.tr/faturaya-ek) scraper.

The old ``/cihazlar/telefonlar`` address is gone (404); the store now lives under
``/faturaya-ek/<tab>`` and is a Next.js (pages router) site. Every tab page is server-rendered
with the whole product list in ``__NEXT_DATA__``:

    GET /faturaya-ek/<tab>                     -> props.pageProps.deviceList  (all products, no paging)
    GET /faturaya-ek/<familyId>/p/<tab>        -> props.pageProps.detail.products  (variants + offers)

Vodafone sells devices on the phone bill, so the listing only shows one instalment offer
("Ayda ₺3099 x12 Ay"). The product page lists every offer per variant (12/6/3 months, sometimes a
one-shot credit-card offer ``creditCardOffers`` with ``inst`` 1) and stock. By default the
scraper opens one product page per product family (``--no-details`` keeps only the listing):

* ``price_type`` = ``cash``              one-shot credit-card price (``creditCardOffers``, x1)
* ``price_type`` = ``installment_total`` cheapest instalment plan in total (monthly x months)

The monthly amount and months of the plan used, and all plans (``offers``), are kept in their own
columns. Products are offered to Vodafone line holders; prices are the public site prices.
(checked 2026-12-18.)

Output: InflationItems/Datas/08_Communication/VodafoneMagaza/vodafonemagaza_YYYY-MM-DD.csv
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

BASE_URL = "https://www.vodafone.com.tr"
STORE_URL = BASE_URL + "/faturaya-ek"
REQUEST_TIMEOUT = 40
RETRY_COUNT = 4
BACKOFF = 4
PAGE_DELAY = (0.8, 1.6)

# Store tabs (menu of /faturaya-ek, 2026-12-18). The whole store is technology, so the default run
# and --all-categories walk the same list. "yeni-nesil-urunler" answered an empty list that day.
TABS = [
    ("telefonlar", "Telefonlar"),
    ("tablet-bilgisayar", "Tablet-Bilgisayar"),
    ("giyilebilir", "Giyilebilir"),
    ("aksesuarlar", "Aksesuarlar"),
    ("yenilenmis", "Yenilenmiş"),
    ("ilk-teknoloji-dunyam", "İlk Teknoloji Dünyam"),
    ("yeni-nesil-urunler", "Yeni Nesil Ürünler"),
]

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "product_type", "product_sub_type", "brand", "price_type", "cash_price",
    "installment_monthly", "installment_months", "offers", "in_stock", "seller", "capacity", "color",
    "handset_code", "product_id", "family_id", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "VodafoneMagaza")
OUTPUT_FILE = os.path.join(data_dir, f"vodafonemagaza_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("vodafonemagaza")
_NEXT = re.compile(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.S)


def page_props(session, url, referer):
    """GET a store page and return its __NEXT_DATA__ pageProps (None after all retries)."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, headers={"Referer": referer}, timeout=REQUEST_TIMEOUT)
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
            m = _NEXT.search(r.text)
            if not m:
                raise ValueError("no __NEXT_DATA__ (challenge page?)")
            blockwait.ok()
            return json.loads(m.group(1))["props"]["pageProps"]
        except Exception as e:
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def num(value):
    try:
        return round(float(str(value).replace(",", ".")), 2) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


def months_of(text):
    m = re.search(r"x\s*(\d+)", text or "", re.I)
    return int(m.group(1)) if m else None


# Site taxonomy first (productType / productSubType), the name rules only where they say accessory
# (a "kordon" in Giyilebilir) or a different device (a watch in the refurbished tab).
SUB_TYPE_CODES = {"HEARABLE": tuik08.AUDIO_VIDEO, "WEARABLE": tuik08.OTHER_DEVICES, "ENERGY": tuik08.ACCESSORIES}


def classify(name, product_type, sub_type, label):
    by_name = tuik08.classify(name)
    if product_type in ("PHONE", "Secondhand"):
        return by_name if by_name in (tuik08.ACCESSORIES, tuik08.COMPUTER, tuik08.OTHER_DEVICES) else tuik08.MOBILE_PHONE
    if product_type == "TABLET":
        return by_name if by_name in (tuik08.ACCESSORIES, tuik08.PERIPHERALS) else tuik08.COMPUTER
    site = SUB_TYPE_CODES.get(sub_type or "")
    if site:
        return by_name if by_name == tuik08.ACCESSORIES else site
    return tuik08.classify_any(name, label)


def pick_price(offers, card_offers):
    """(price, price_type, cash, monthly, months) from a variant's offers."""
    cash = None
    for o in card_offers or []:
        if (o.get("offerStatus") or {}).get("disabled"):
            continue
        v, n = num(o.get("value")), int(o.get("inst") or 1)
        if v and n == 1:
            cash = v if cash is None else min(cash, v)
    plans = [(num(o.get("value")), int(o.get("inst") or 0)) for o in offers or []]
    plans = [(v, n) for v, n in plans if v and n]
    best = min(plans, key=lambda p: p[0] * p[1]) if plans else (None, None)
    if cash is not None:
        return cash, "cash", cash, best[0], best[1]
    if best[0]:
        return round(best[0] * best[1], 2), "installment_total", None, best[0], best[1]
    return None, "", None, None, None


def listing_row(d, label, tab):
    name = f"{d.get('brand') or ''} {d.get('name') or ''}".strip()
    p = d.get("price") or {}
    monthly, months = num(p.get("value")), months_of(p.get("installmentDescription"))
    price = round(monthly * months, 2) if monthly and months else None
    return tuik08.with_category(
        name, price, classify(name, d.get("productType"), d.get("productSubType"), label),
        category=label, product_type=d.get("productType") or "", product_sub_type=d.get("productSubType") or "",
        brand=d.get("brand") or "", price_type="installment_total" if price else "", cash_price=None,
        installment_monthly=monthly, installment_months=months,
        offers=f"{months}x{monthly:g}" if price else "",
        in_stock=not (d.get("activeStatus") or {}).get("disabled", False),
        seller="", capacity="", color="", handset_code="", product_id=d.get("deviceSku") or "",
        family_id=d.get("deviceFamilyId") or d.get("id") or "",
        url=f"{STORE_URL}/{d.get('deviceFamilyId') or d.get('id')}/p/{tab}",
    )


def detail_rows(detail, base):
    rows = []
    for v in detail.get("products") or []:
        offers = v.get("offers") or []
        price, ptype, cash, monthly, months = pick_price(offers, v.get("creditCardOffers"))
        if price is None:
            continue
        name = (v.get("productSku") or base["product_name"]).strip()
        all_offers = [f"{int(o.get('inst') or 0)}x{num(o.get('value')):g}" for o in offers if num(o.get("value"))]
        all_offers += [f"kk{int(o.get('inst') or 1)}x{num(o.get('value')):g}"
                       for o in v.get("creditCardOffers") or [] if num(o.get("value"))]
        dealer = (v.get("dealerInfos") or [{}])[0] or {}
        row = dict(base)
        row.update(
            product_name=name, price=price,
            sub_category_number=classify(name, v.get("productType") or base["product_type"],
                                         v.get("productSubType") or base["product_sub_type"], base["category"]),
            price_type=ptype, cash_price=cash, installment_monthly=monthly, installment_months=months,
            offers="|".join(all_offers), in_stock=bool(v.get("hasStock")) and bool(v.get("isAvailable", True)),
            seller=dealer.get("seller") or "", capacity=v.get("capacity") or "", color=v.get("color") or "",
            handset_code=v.get("handsetCode") or "", product_id=v.get("productId") or "",
        )
        row["category_number"] = tuik08.category_number(row["sub_category_number"])
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description="Vodafone Faturaya Ek store scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many rows (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=0,
                        help="Unused: each tab is one page with every product (kept for the common CLI)")
    parser.add_argument("--category", action="append", default=[], help="Only this tab, e.g. telefonlar (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every store tab (same as the default: the store sells only technology)")
    parser.add_argument("--no-details", action="store_true",
                        help="Listing only: one row per product family with the listed instalment plan")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    known = dict(TABS)
    tabs = [(t, known.get(t, t)) for t in args.category] if args.category else TABS

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    try:
        while True:
            hr = session.get(BASE_URL + "/", timeout=REQUEST_TIMEOUT)
            if not (blockwait.blocked(hr) and blockwait.wait(f"home page: HTTP {hr.status_code}", hr.headers.get("Retry-After"))):
                break
    except Exception as e:
        log.warning("home page failed: %s", e)

    rows, seen_family, seen_variant, failed = [], set(), set(), []
    for tab, label in tabs:
        blockwait.pause(*PAGE_DELAY)
        props = page_props(session, f"{STORE_URL}/{tab}", BASE_URL + "/")
        if props is None:
            failed.append(tab)
            continue
        devices = props.get("deviceList") or []
        log.info("%s: %d products", tab, len(devices))
        for d in devices:
            base = listing_row(d, label, tab)
            if base["family_id"] in seen_family:
                continue
            seen_family.add(base["family_id"])
            new = []
            if not args.no_details:
                blockwait.pause(*PAGE_DELAY)
                detail = page_props(session, base["url"], f"{STORE_URL}/{tab}")
                if detail and detail.get("detail"):
                    new = detail_rows(detail["detail"], base)
                else:
                    failed.append(base["url"])
            if not new and base["price"] is not None:
                new = [base]
            for r in new:
                key = r["product_id"] or r["url"]
                if key in seen_variant:
                    continue
                seen_variant.add(key)
                rows.append(r)
            if args.limit and len(rows) >= args.limit:
                break
        log.info("%s done (total %d rows)", tab, len(rows))
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break

    if failed:
        log.warning("failed requests (%d): %s", len(failed), ", ".join(failed[:20]))
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d rows (%d in stock, %d with a cash price) to %s", len(rows),
             sum(r["in_stock"] is True for r in rows), sum(r["price_type"] == "cash" for r in rows), OUTPUT_FILE)
    log.info("%s", blockwait.summary())


if __name__ == "__main__":
    main()
