import csv
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "GozumOptik"
BASE = "https://www.gozumoptiklens.com"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
MIN_PRODUCTS = 20

# robots.txt sets Crawl-delay: 30 and disallows "?sayfa=" (the paging
# parameter), so only the first listing page of optical frames is read:
# one request a day, about 48 frames.
LISTING = "/optik-cerceve"

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_price(text):
    # Turkish format: 5.130,00
    cleaned = text.replace(".", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def main():
    start = time.time()
    resp = requests.get(BASE + LISTING, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    crumbs = [a.get_text(strip=True) for a in soup.select(".breadcrumb li")]
    category = " > ".join(c for c in crumbs if c != "Ana Sayfa") or "Optik Çerçeve"

    products = {}
    for item in soup.select(".product-list .product-item"):
        name_el = item.select_one(".detail .name")
        # <del> holds the list price, <strong> the discounted one.
        price_el = item.select_one(".price strong")
        if not name_el or not price_el:
            continue
        price = parse_price(price_el.get_text(strip=True))
        if price:
            name = " ".join(name_el.get_text(" ", strip=True).split())
            products.setdefault(name, (name, price, category))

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
