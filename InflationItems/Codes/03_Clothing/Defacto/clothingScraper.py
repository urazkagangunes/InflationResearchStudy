"""
DeFacto scraper (03_Clothing)
=============================

The previous implementation launched a Camoufox (Firefox) browser for every
category. On the server Camoufox tried to download/unpack its ~700 MB browser
bundle on each run and crashed with `OSError: [Errno 28] No space left on device`.

DeFacto listing pages are server-side rendered; plain `requests` gets HTTP 403
(bot protection by TLS fingerprint), but `curl_cffi` with a Chrome fingerprint
receives the full HTML. Each listing page contains 24 product cards and a hidden
`#totalCount` input with the total number of products in the category.

    card  -> `.product-card__details`
    name  -> `.product-card__title--name`
    price -> `div.first-line` (current selling price, e.g. "399.99 TL")
    page  -> `?page=N`

Output:
    InflationItems/Datas/03_Clothing/Defacto/defacto_<YYYY-MM-DD>.csv
    columns: Category, Product Title, Price (TL)
"""

import csv
import math
import os
import random
import re
import time
from datetime import datetime

from bs4 import BeautifulSoup
from curl_cffi import requests

BASE_URLS = [
    ("Kadın", "https://www.defacto.com.tr/app/yeni-sezon-secim-kadin"),
    ("Erkek", "https://www.defacto.com.tr/app/yeni-sezon-secim-erkek"),
    ("Çocuk & Bebek", "https://www.defacto.com.tr/app/yeni-sezon-secim-cocuk-bebek"),
    ("Çocuk & Bebek", "https://www.defacto.com.tr/indirim/cocuk-yeni-gelenler"),
    ("Ayakkabı", "https://www.defacto.com.tr/ayakkabi"),
]

PAGE_SIZE = 24
MAX_PAGES = 400          # safety limit per category
MAX_EMPTY_PAGES = 3      # stop after this many consecutive pages without new products

# Canonical COICOP data folder (resolved relative to this file, CWD-independent).
_INFLATION_ITEMS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DATA_DIR = os.path.join(_INFLATION_ITEMS, "Datas", "03_Clothing", "Defacto")

session = requests.Session(impersonate="chrome120")
session.headers.update({"Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8"})


def fetch(url: str, retries: int = 4) -> str | None:
    """GET a page with exponential backoff; returns HTML text or None."""
    for attempt in range(1, retries + 1):
        try:
            resp = session.get(url, timeout=40)
            if resp.status_code == 200:
                return resp.text
            print(f"  [WARN] HTTP {resp.status_code} for {url} (attempt {attempt})")
        except Exception as exc:
            print(f"  [WARN] {exc} for {url} (attempt {attempt})")
        time.sleep(5 * attempt)
    return None


def parse_price(text: str) -> float | None:
    """'1.299,99 TL' / '399.99 TL' -> float."""
    if not text:
        return None
    cleaned = text.replace("TL", "").replace("₺", "").replace("\xa0", " ").strip()
    cleaned = cleaned.split()[0] if cleaned.split() else cleaned
    if "," in cleaned:  # Turkish format: thousands '.', decimals ','
        cleaned = cleaned.replace(".", "").replace(",", ".")
    cleaned = re.sub(r"[^\d.]", "", cleaned)
    try:
        return float(cleaned) if cleaned else None
    except ValueError:
        return None


def parse_page(html: str):
    """Returns (total_count, [(name, price, key), ...]) for one listing page."""
    soup = BeautifulSoup(html, "html.parser")
    total_el = soup.select_one("#totalCount")
    try:
        total = int(total_el.get("value")) if total_el and total_el.get("value") else 0
    except ValueError:
        total = 0

    items = []
    for card in soup.select(".product-card__details"):
        name_el = card.select_one(".product-card__title--name")
        name = name_el.get_text(" ", strip=True) if name_el else ""
        price_el = card.select_one("div.first-line div") or card.select_one("div.first-line")
        price = parse_price(price_el.get_text(" ", strip=True) if price_el else "")
        link = card.find_parent("a") or card.select_one("a[href]")
        key = link.get("href") if link and link.get("href") else f"{name}|{price}"
        if name and price:
            items.append((name, price, key))
    return total, items


def scrape(label: str, url: str, seen: set) -> list[list]:
    rows = []
    first = fetch(url)
    if not first:
        print(f"[{label}] first page could not be fetched, skipping.")
        return rows

    total, items = parse_page(first)
    pages = min(MAX_PAGES, max(1, math.ceil(total / PAGE_SIZE))) if total else MAX_PAGES
    print(f"[{label}] total products: {total} -> {pages} pages")

    empty_streak = 0
    for page in range(1, pages + 1):
        if page > 1:
            html = fetch(f"{url}?page={page}")
            if not html:
                empty_streak += 1
                if empty_streak >= MAX_EMPTY_PAGES:
                    break
                continue
            _, items = parse_page(html)

        new_items = 0
        for name, price, key in items:
            if key in seen:
                continue
            seen.add(key)
            new_items += 1
            rows.append([label, name, price])

        empty_streak = 0 if new_items else empty_streak + 1
        if page % 10 == 0 or page == pages:
            print(f"[{label}] page {page}/{pages}: total collected {len(rows)}")
        if empty_streak >= MAX_EMPTY_PAGES:
            print(f"[{label}] {MAX_EMPTY_PAGES} pages without new products, stopping.")
            break
        time.sleep(random.uniform(0.6, 1.4))
    return rows


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    out_path = os.path.join(DATA_DIR, f"defacto_{datetime.now().strftime('%Y-%m-%d')}.csv")

    seen: set = set()
    all_rows: list[list] = []
    for label, url in BASE_URLS:
        all_rows.extend(scrape(label, url, seen))

    if not all_rows:
        raise SystemExit("No products scraped from DeFacto.")

    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Product Title", "Price (TL)"])
        writer.writerows(all_rows)
    print(f"Saved {len(all_rows)} products -> {out_path}")


if __name__ == "__main__":
    main()
