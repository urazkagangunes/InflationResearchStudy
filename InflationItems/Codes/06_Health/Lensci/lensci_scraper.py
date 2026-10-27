import csv
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "Lensci"
BASE = "https://www.lensci.com"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY = 0.7
MIN_PRODUCTS = 40

# Lens categories come first so a lens listed in several categories keeps
# its lens type; solutions and accessories follow. "mucize-Indirimler" is a
# promo page that only repeats products from these categories.
CATEGORIES = [
    "gunluk-lens",
    "15-gunluk-lens",
    "aylik-lens",
    "gece-gunduz-lens",
    "toric-lens",
    "uzak-yakin-lens",
    "renkli-lens",
    "renk-korlugu-Icin-lens",
    "goz-damlasi",
    "lens-kabi-vantuzlar",
    "lens-solusyonu",
    "solusyonlar-ve-aksesuarlar",
    "gozluk-aksesuarlari",
]

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_price(text):
    # Site uses the English format: ₺1,699.90
    cleaned = text.replace("₺", "").replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def breadcrumb(soup):
    parts = [el.get_text(strip=True) for el in soup.select(".breadcrumb a, .breadcrumb strong")]
    return " > ".join(p for p in parts if p and p != "Ana sayfa")


def scrape_category(session, slug):
    url = f"{BASE}/{slug}"
    rows = []
    while url:
        resp = session.get(url, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        category = breadcrumb(soup)
        for item in soup.select(".product-item"):
            title = item.select_one(".product-title a")
            price_el = item.select_one(".price.actual-price")
            if not title or not price_el:
                continue
            # The first price is the single-box price; the second is the
            # per-box price when buying 4 boxes.
            for tag in price_el.find_all("i"):
                tag.decompose()
            price = parse_price(price_el.get_text(strip=True))
            if price:
                rows.append((title.get("href"), title.get_text(strip=True), price, category))
        next_link = soup.select_one(".pager .next-page a")
        url = BASE + next_link["href"] if next_link else None
        time.sleep(DELAY)
    return rows


def main():
    start = time.time()
    session = requests.Session()
    session.headers.update(HEADERS)

    products = {}
    for slug in CATEGORIES:
        try:
            rows = scrape_category(session, slug)
        except requests.RequestException as exc:
            print(f"{slug}: failed ({exc})")
            continue
        print(f"{slug}: {len(rows)} products")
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
