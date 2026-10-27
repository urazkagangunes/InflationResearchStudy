import csv
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "LensMarket"
BASE = "https://www.lensmarket.com"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY = 0.7
MIN_PRODUCTS = 95

# Each category page lists all of its products (no paging). Multi-box bundles
# ("Kombi Lens") go first so they keep that label; "kontakt-lens" is the
# parent of all clear lenses and catches anything the type pages miss.
CATEGORIES = [
    "kombi-lens",
    "gunluk-lens",
    "2-haftalik-lens",
    "aylik-lens",
    "toric-astigmat-lens",
    "multifocal-lens",
    "renkli-lens",
    "ozel-lens",
    "kontakt-lens",
    "solusyonlar",
]

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_price(text):
    # Turkish format: 1.789,90
    cleaned = text.replace("TL", "").replace(".", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def scrape_category(session, slug):
    resp = session.get(f"{BASE}/{slug}", timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    h1 = soup.select_one("h1")
    category = h1.get_text(strip=True) if h1 else slug
    rows = []
    no_price = 0
    for item in soup.select("div.myproduct"):
        link = item.select_one("a.card-title")
        # Discontinued items keep a stale data-price but show no price block.
        price_el = item.select_one(".item-value")
        price = parse_price(price_el.get_text(strip=True)) if price_el else None
        if link and price:
            rows.append((link.get("href"), link.get_text(strip=True), price, category))
        else:
            no_price += 1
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
        time.sleep(DELAY)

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
