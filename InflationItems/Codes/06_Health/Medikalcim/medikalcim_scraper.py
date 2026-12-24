import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "Medikalcim"
BASE = "https://www.medikalcim.com"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
# robots.txt asked for Crawl-delay: 30 before the December 2026 redesign; the
# delay is kept, so a full run takes about 10 minutes.
DELAY = 30
MIN_PRODUCTS = 300
MAX_PAGES = 20

# Mobility and daily-living categories of a general medical shop. Specific
# categories come first; "tekerlekli-sandalye" (about 390 items) also holds
# commode and transfer chairs.
CATEGORIES = [
    "rolator-rollator",
    "walker-hasta-yuruteci",
    "yurutec",
    "baston",
    "tutunma-bari-1",
    "klozet-yukseltici-1",
    "hasta-tuvalet-banyo-urunu",
    "hasta-banyo-urunleri",
    "tekerlekli-sandalye",
]

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_price(text):
    # Turkish format: 6.802,01 TL
    cleaned = text.replace("TL", "").replace(".", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def scrape_category(session, slug):
    rows = []
    seen = set()
    category = slug
    for page in range(1, MAX_PAGES + 1):
        # The December 2026 redesign pages with ?s=N (before: ?tp=N).
        params = {"s": page} if page > 1 else None
        resp = session.get(f"{BASE}/kategori/{slug}", params=params, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        # Only the first page carries the category heading.
        h1 = soup.select_one("h1")
        if page == 1 and h1:
            category = h1.get_text(strip=True)
        new = 0
        for item in soup.select("article.mt-ukart"):
            link = item.select_one("a.mt-ukart-ad")
            price_el = item.select_one(".mt-ukart-yeni")
            if not link or link.get("href") in seen:
                continue
            seen.add(link.get("href"))
            new += 1
            price = parse_price(price_el.get_text(strip=True)) if price_el else None
            if price:
                rows.append((link.get("href"), link.get_text(strip=True), price, category))
        time.sleep(DELAY)
        pages = {int(m) for a in soup.select("a[href]") for m in re.findall(r"[?&]s=(\d+)", a["href"])}
        if new == 0 or page + 1 not in pages:
            break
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
            time.sleep(DELAY)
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
