"""
Avva scraper (03_Clothing)
==========================

avva.com.tr runs on the Ticimax platform and renders product listings
server-side, so no browser is required. The previous implementation used
`undetected_chromedriver`, which failed on the server because the bundled
ChromeDriver version did not match the installed Chrome ("session not created").

Listing pages expose product cards as `.productItem`:
    name  -> `.productName` (fallback: `a.detailLink[title]`)
    price -> `.discountPriceSpan` (current selling price)
Pagination uses `?sayfa=N`; we stop when a page yields no new products.

Output:
    InflationItems/Datas/03_Clothing/Avva/avva_<YYYY-MM-DD>.csv
    columns: Date, Category, Product Name, Price
"""

import os
import random
import time
from datetime import datetime

import pandas as pd
from bs4 import BeautifulSoup

try:
    from curl_cffi import requests as http
    _IMPERSONATE = {"impersonate": "chrome120"}
except ImportError:  # pragma: no cover - fallback when curl_cffi is missing
    import requests as http
    _IMPERSONATE = {}

BASE_URL = "https://www.avva.com.tr"

# 1. Configuration & paths
CATEGORIES = [
    "https://www.avva.com.tr/erkek-ev-ve-ic-giyim",
    "https://www.avva.com.tr/erkek-canta-valiz",
    "https://www.avva.com.tr/erkek-saat",
    "https://www.avva.com.tr/erkek-aksesuar",
    "https://www.avva.com.tr/erkek-sort",
    "https://www.avva.com.tr/erkek-ayakkabi",
    "https://www.avva.com.tr/erkek-esofman-alti",
    "https://www.avva.com.tr/erkek-ceket",
    "https://www.avva.com.tr/takim-elbise",
    "https://www.avva.com.tr/erkek-esofman-takimi",
    "https://www.avva.com.tr/erkek-kazak",
    "https://www.avva.com.tr/polar",
    "https://www.avva.com.tr/erkek-sweatshirt",
    "https://www.avva.com.tr/erkek-pantolon",
    "https://www.avva.com.tr/erkek-triko-t-shirt",
    "https://www.avva.com.tr/erkek-t-shirt",
    "https://www.avva.com.tr/erkek-gomlek/gomlek-ceket",
    "https://www.avva.com.tr/erkek-mont",
]

MAX_PAGES = 60  # safety limit per category
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

# Canonical COICOP data folder (resolved relative to this file, CWD-independent).
_INFLATION_ITEMS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DATA_DIR = os.path.join(_INFLATION_ITEMS, "Datas", "03_Clothing", "Avva")
current_date = datetime.now().strftime("%Y-%m-%d")
file_path = os.path.join(DATA_DIR, f"avva_{current_date}.csv")


def fetch(url: str, retries: int = 3) -> str | None:
    """GET a page with retries; returns HTML text or None."""
    for attempt in range(1, retries + 1):
        try:
            resp = http.get(url, headers=HEADERS, timeout=30, **_IMPERSONATE)
            if resp.status_code == 200:
                return resp.text
            print(f"  [WARN] HTTP {resp.status_code} for {url} (attempt {attempt})")
        except Exception as exc:
            print(f"  [WARN] {exc} for {url} (attempt {attempt})")
        time.sleep(3 * attempt)
    return None


def parse_items(html: str):
    """Yields (product_url, name, price_text) for each product card on the page."""
    soup = BeautifulSoup(html, "html.parser")
    for item in soup.select(".productItem"):
        link = item.select_one("a.detailLink")
        href = link.get("href", "") if link else ""

        name_el = item.select_one(".productName")
        name = name_el.get_text(" ", strip=True) if name_el else ""
        if not name and link:
            name = (link.get("title") or "").strip()

        price_el = item.select_one(".discountPriceSpan") or item.select_one(".discountPrice")
        price = price_el.get_text(" ", strip=True) if price_el else ""
        # Drop the "KDV Dahil" (VAT included) suffix if present.
        price = price.replace("KDV Dahil", "").strip()

        if name and price:
            yield href or name, name, price


def scrape_avva():
    os.makedirs(DATA_DIR, exist_ok=True)
    all_products = []
    seen_global = set()

    for base_url in CATEGORIES:
        category_name = base_url.rstrip("/").split("/")[-1]
        print(f"--- Scraping Category: {category_name} ---")
        seen_in_category = set()

        for page in range(1, MAX_PAGES + 1):
            url = base_url if page == 1 else f"{base_url}?sayfa={page}"
            html = fetch(url)
            if not html:
                break

            new_items = 0
            for key, name, price in parse_items(html):
                if key in seen_in_category:
                    continue
                seen_in_category.add(key)
                new_items += 1
                # The same product may appear in several categories; keep the first one.
                if key in seen_global:
                    continue
                seen_global.add(key)
                all_products.append({
                    "Date": current_date,
                    "Category": category_name,
                    "Product Name": name,
                    "Price": price,
                })

            print(f"  page {page}: {new_items} new products (total {len(all_products)})")
            if new_items == 0:
                break
            time.sleep(random.uniform(1.0, 2.5))  # polite delay

    if not all_products:
        raise SystemExit("No products scraped from Avva.")

    df = pd.DataFrame(all_products)
    df.to_csv(file_path, index=False, encoding="utf-8-sig")
    print(f"Successfully saved {len(df)} products to {file_path}")


if __name__ == "__main__":
    scrape_avva()
