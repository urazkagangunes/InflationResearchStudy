import csv
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "LensOptikal"
BASE = "https://lensoptikal.com"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY = 0.7
MIN_PRODUCTS = 75

# Category pages are server-rendered with every product on one page.
# robots.txt disallows /api/, so the JSON API behind the site is not used.
CATEGORIES = [
    "gunluk-lensler",
    "2-haftalik-lens",
    "aylik-lens",
    "gece-gozde-kalabilen-lens",
    "astigmatli-lensler",
    "multifocal-lensler",
    "renkli-lensler",
    "ozel-lensler",
    "seffaf-lensler",
    "numarali-lens",
    "solusyonlar",
    "lens-aksesuarlari",
]

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_price(text):
    # Turkish format: 1.699,90 TL
    cleaned = text.replace("TL", "").replace(".", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def card_price(card):
    # The discounted price is the bold span; the old price is struck through.
    for span in card.find_all("span"):
        text = span.get_text(strip=True)
        if text.endswith("TL") and "line-through" not in span.get("class", []):
            return parse_price(text)
    return None


def scrape_category(session, slug):
    resp = session.get(f"{BASE}/urun-kategori/{slug}/", timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    h1 = soup.select_one("h1")
    category = h1.get_text(strip=True) if h1 else slug
    rows = []
    no_price = 0
    for card in soup.select('a[href^="/urun/"]'):
        img = card.select_one("img[alt]")
        # Unavailable products are listed at 0,00 TL.
        price = card_price(card)
        if img and price:
            rows.append((card.get("href"), img.get("alt").strip(), price, category))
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
