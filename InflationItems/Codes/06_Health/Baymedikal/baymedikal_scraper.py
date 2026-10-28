import csv
import html
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

STORE = "Baymedikal"
BASE = "https://www.baymedikal.com"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY = 1
MIN_PRODUCTS = 300
MAX_PAGES = 40

# Category pages for mobility and daily-living aids. The shop also sells
# hospital equipment, physiotherapy devices, massage tables and oxygen
# concentrators, which are left out; the parent "yatan-hasta" page mixes
# those in, so beds and lifts come from their own subcategories.
CATEGORIES = {
    "akulu-tekerlekli-sandalye": "Akülü Tekerlekli Sandalye",
    "tekerlekli-sandalyeler": "Tekerlekli Sandalyeler",
    "engelli-pusetler": "Engelli Pusetler",
    "yurume-gruplari": "Yürüme Grupları",
    "banyo-ve-klozet-grubu": "Banyo ve Klozet Grubu",
    "2-motorlu-karyola": "Hasta Karyolası",
    "3-motorlu-karyola": "Hasta Karyolası",
    "4-motorlu-karyola": "Hasta Karyolası",
    "ahsap-karyola": "Hasta Karyolası",
    "lazimlikli-karyola": "Hasta Karyolası",
    "tasima-lifti": "Hasta Transfer",
    "transfer-lifti": "Hasta Transfer",
}

# Each product card has two links to the product with the same title: one
# around the image and one around the title and prices.
CARD = re.compile(r'<a href="([^"]+)" class="c-p-i-link" title="([^"]*)">')
SALE_PRICE = re.compile(r'class="sale-price[^"]*">\s*([\d.]+,\d\d)\s*TL')

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_cards(page_html):
    cards = {}
    matches = list(CARD.finditer(page_html))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(page_html)
        price = SALE_PRICE.search(page_html, m.end(), end)
        url = m.group(1)
        if url not in cards or (cards[url][1] is None and price):
            price_value = float(price.group(1).replace(".", "").replace(",", ".")) if price else None
            cards[url] = (" ".join(html.unescape(m.group(2)).split()), price_value)
    return cards


def scrape_category(session, slug):
    seen = {}
    for page in range(1, MAX_PAGES + 1):
        resp = session.get(f"{BASE}/{slug}", params={"sayfa": page} if page > 1 else None, timeout=30)
        resp.raise_for_status()
        cards = parse_cards(resp.text)
        new = {url: card for url, card in cards.items() if url not in seen}
        # Past the last page the shop serves the last page again.
        if not new:
            break
        seen.update(new)
        time.sleep(DELAY)
    return seen


def main():
    start = time.time()
    session = requests.Session()
    session.headers.update(HEADERS)

    products = {}
    no_price = 0
    for slug, category in CATEGORIES.items():
        try:
            cards = scrape_category(session, slug)
        except requests.RequestException as exc:
            print(f"{slug}: failed ({exc})")
            continue
        print(f"{slug}: {len(cards)} products")
        for name, price in cards.values():
            if not price or price <= 0:
                no_price += 1
                continue
            products.setdefault(name, (name, price, category))
        time.sleep(DELAY)

    print(f"{no_price} cards without price skipped")
    rows = sorted(products.values())
    if len(rows) < MIN_PRODUCTS:
        print(f"Only {len(rows)} products, expected at least {MIN_PRODUCTS}; nothing written.")
        sys.exit(1)

    today = datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / f"{STORE.lower()}_{today}.csv"
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(coicop.row(name, price, category, STORE) for name, price, category in rows)
    print(f"{len(rows)} products -> {out_path} ({time.time() - start:.1f} s)")


if __name__ == "__main__":
    main()
