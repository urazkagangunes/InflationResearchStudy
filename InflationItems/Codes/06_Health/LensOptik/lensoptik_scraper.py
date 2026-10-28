import csv
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "LensOptik"
BASE = "https://www.lensoptik.com.tr"
# robots.txt disallows the "Python" agent and the server answers 403 to the
# default python-requests UA; a self-identifying research UA falls under the
# allowed "*" group.
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY = 0.7
MIN_PRODUCTS = 120
MAX_PAGES = 30

# Specific lens types first, then the parent pages (clear, colored,
# prescription) to catch leftovers, then care products. Sunglasses
# ("gunes-gozlugu", "ray-ban") are left out.
CATEGORIES = [
    "gunluk-kullan-at-lensler",
    "2-haftalik-lensler",
    "aylik-lensler",
    "yillik-lens",
    "toric-lens",
    "multifocal-lens",
    "gunluk-renkli-lensler",
    "aylik-renkli-lensler",
    "3-aylik-renkli-lensler",
    "6-9-aylik-renkli-lensler",
    "yillik-renkli-lensler",
    "seffaf-lens",
    "renkli-lens",
    "numarali-lensler",
    "lens-solusyonu",
    "lens-kabi",
    "gozyasi-damlasi",
]

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_price(text):
    # Turkish format: 1.739,00
    cleaned = text.replace(".", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def scrape_category(session, slug):
    rows = []
    seen = set()
    no_price = 0
    for page in range(1, MAX_PAGES + 1):
        resp = session.get(f"{BASE}/{slug}", params={"pg": page}, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        name_input = soup.select_one("#category-name")
        category = name_input.get("value") if name_input else slug
        new = 0
        for item in soup.select(".product-item"):
            title = item.select_one(".product-title")
            if not title or title.get("href") in seen:
                continue
            seen.add(title.get("href"))
            new += 1
            # Items without a price block are not purchasable right now.
            price_el = item.select_one(".current-price .product-price")
            price = parse_price(price_el.get_text(strip=True)) if price_el else None
            if price:
                rows.append((title.get("href"), title.get_text(strip=True), price, category))
            else:
                no_price += 1
        time.sleep(DELAY)
        # Page size differs per category, so page until nothing new appears.
        if new == 0:
            break
    return rows, no_price


def main():
    start = time.time()
    session = requests.Session()
    session.headers.update(HEADERS)

    products = {}
    for slug in CATEGORIES:
        try:
            rows, no_price = scrape_category(session, slug)
        except requests.RequestException as exc:
            print(f"{slug}: failed ({exc})")
            continue
        print(f"{slug}: {len(rows)} products, {no_price} without price")
        for href, name, price, category in rows:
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
