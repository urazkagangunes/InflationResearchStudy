"""
Beymen Club scraper (03_Clothing)
=================================

Beymen Club category pages are server-side rendered, so no browser is needed.
The previous implementation relied on `scrapling`, which in turn requires the
`patchright` browser package that is not installed on the scraping server
(ModuleNotFoundError). This version uses `curl_cffi` (Chrome TLS fingerprint)
with a plain `requests` fallback, and parses the HTML with BeautifulSoup.

Pagination: `?sayfa=N` (50 products per page). We stop when a page returns no
product cards or no product we have not already seen.

Output:
    InflationItems/Datas/03_Clothing/beymenclub/<YYYY-MM-DD>.csv
    columns: Category, Product Name, Price
"""

import csv
import os
import random
import time
from datetime import datetime

from bs4 import BeautifulSoup

try:
    from curl_cffi import requests as http
    _IMPERSONATE = {"impersonate": "chrome120"}
except ImportError:  # pragma: no cover - fallback when curl_cffi is missing
    import requests as http
    _IMPERSONATE = {}

BASE_URL = "https://www.beymenclub.com"

# Top-level category listings (Men / Women).
CATEGORIES = [
    ("Erkek", f"{BASE_URL}/tr/erkek-30060"),
    ("Kadın", f"{BASE_URL}/tr/kadin-30058"),
]

MAX_PAGES = 200          # safety limit per category
REQUEST_TIMEOUT = 30
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

# Canonical COICOP data folder (resolved relative to this file, CWD-independent).
_INFLATION_ITEMS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DATA_DIR = os.path.join(_INFLATION_ITEMS, "Datas", "03_Clothing", "beymenclub")


def fetch(url: str, retries: int = 3) -> str | None:
    """GET a page with retries; returns HTML text or None."""
    for attempt in range(1, retries + 1):
        try:
            resp = http.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT, **_IMPERSONATE)
            if resp.status_code == 200:
                return resp.text
            print(f"  [WARN] HTTP {resp.status_code} for {url} (attempt {attempt})")
        except Exception as exc:  # network errors, timeouts
            print(f"  [WARN] {exc} for {url} (attempt {attempt})")
        time.sleep(3 * attempt)
    return None


def parse_cards(html: str):
    """Yields (product_name, price_text, product_key) tuples from a listing page."""
    soup = BeautifulSoup(html, "html.parser")
    for card in soup.select(".m-productCard"):
        name_el = card.select_one(".m-productCard__desc")
        name = name_el.get_text(" ", strip=True) if name_el else ""
        if not name:
            img = card.select_one("img[alt]")
            name = img.get("alt", "").strip() if img else ""

        price_el = (
            card.select_one(".m-productCard__newPrice")
            or card.select_one(".m-productCard__lastPrice")
            or card.select_one(".m-productPrice__new")
        )
        price = price_el.get_text(" ", strip=True) if price_el else ""

        link = card.select_one("a[href]")
        key = link.get("href") if link else f"{name}|{price}"

        if name and price:
            yield name, price, key


def scrape_category(label: str, url: str, seen: set) -> list[dict]:
    rows = []
    for page in range(1, MAX_PAGES + 1):
        page_url = url if page == 1 else f"{url}?sayfa={page}"
        html = fetch(page_url)
        if not html:
            break

        new_items = 0
        total_cards = 0
        for name, price, key in parse_cards(html):
            total_cards += 1
            if key in seen:
                continue
            seen.add(key)
            new_items += 1
            rows.append({"Category": label, "Product Name": name, "Price": price})

        print(f"[{label}] page {page}: {total_cards} cards, {new_items} new (total {len(rows)})")
        if total_cards == 0 or new_items == 0:
            break
        time.sleep(random.uniform(0.8, 1.6))
    return rows


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    out_path = os.path.join(DATA_DIR, f"{datetime.now().strftime('%Y-%m-%d')}.csv")

    seen: set = set()
    all_rows: list[dict] = []
    for label, url in CATEGORIES:
        all_rows.extend(scrape_category(label, url, seen))

    if not all_rows:
        raise SystemExit("No products scraped from Beymen Club.")

    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["Category", "Product Name", "Price"])
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Saved {len(all_rows)} products -> {out_path}")


if __name__ == "__main__":
    main()
