"""
LC Waikiki Scraper (03_Clothing)
================================
Queries LC Waikiki's internal catalog JSON endpoint:
    https://www.lcw.com/tr/ajax/ProductList/ProductListPageData?xhrKeys=q,xhrKeys&q=<query>&PageIndex=<page>
using `curl_cffi` (impersonate="chrome120").

Collects 4,000 products each across 5 core demographic categories:
    - kadin       (Women)
    - erkek       (Men)
    - kiz-cocuk   (Girls)
    - erkek-cocuk (Boys)
    - bebek       (Baby)
Targeting ~20,000 total unique products.

Output:
    InflationItems/Datas/03_Clothing/LCWaikiki/LCWaikiki_<YYYY-MM-DD>.csv
"""

import csv
import json
import os
import re
import time
from datetime import datetime

try:
    from curl_cffi import requests as http
    _IMPERSONATE = {"impersonate": "chrome120"}
except ImportError:
    import requests as http
    _IMPERSONATE = {}


# ── Configuration ──────────────────────────────────────────────────────────────

SEARCH_TARGETS = {
    "kadin": "kadin",
    "erkek": "erkek",
    "kiz-cocuk": "kiz-cocuk",
    "erkek-cocuk": "erkek-cocuk",
    "bebek": "bebek",
}

TARGET_COUNT  = 4000    # 4,000 unique products per category -> 20,000 total
MAX_PAGES     = 120     # max pagination pages to try (100 items/page)
REQUEST_DELAY = 0.15    # polite delay between JSON requests
OUTPUT_FILE   = f"LCWaikiki_{datetime.now().strftime('%Y-%m-%d')}.csv"

AJAX_URL = "https://www.lcw.com/tr/ajax/ProductList/ProductListPageData"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://www.lcw.com/",
}


# ── Helpers ────────────────────────────────────────────────────────────────────

def parse_price(raw: str | float | int | None) -> str:
    """'1.299,99 TL' -> '1299.99'"""
    if raw is None:
        return ""
    if isinstance(raw, (int, float)):
        return f"{float(raw):.2f}".rstrip("0").rstrip(".") if float(raw) > 0 else ""
    s = re.sub(r"[^\d,.]", "", str(raw).strip())
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        val = float(s)
        return str(raw) if val <= 0 else s
    except ValueError:
        return s


def extract_item_price(item: dict) -> str:
    """
    Matches the storefront priority:
    1. Active cart discount ('Sepette İndirim' in CampaignBadges -> .price-in-cart)
    2. DiscountedPrice / DiscountedPriceValue
    3. Price / PriceValue (.current-price)
    """
    for badge in item.get("CampaignBadges") or []:
        if not isinstance(badge, dict):
            continue
        if badge.get("ShowDiscountedPrice"):
            txt = badge.get("DiscountedPriceWithCurrency")
            if txt:
                p = parse_price(txt)
                if p:
                    return p
            val = badge.get("DiscountedPrice")
            if val and float(val) > 0:
                return parse_price(val)

    disc_txt = item.get("DiscountedPrice")
    if disc_txt:
        p = parse_price(disc_txt)
        if p:
            return p

    price_txt = item.get("Price")
    if price_txt:
        p = parse_price(price_txt)
        if p:
            return p

    price_val = item.get("PriceValue")
    if price_val:
        return parse_price(price_val)

    return ""


def extract_item_name(item: dict) -> str:
    brand = (item.get("Brand") or item.get("BrandPropertyDescription") or "").strip()
    desc = (item.get("ProductDescription") or item.get("SubTitleDescription") or "").strip()
    parts = [p for p in (brand, desc) if p]
    return " - ".join(parts) if parts else "N/A"


def extract_item_category(item: dict, fallback_category: str) -> str:
    bc = item.get("BreadCrump") or {}
    parts = [
        str(bc.get(k) or "").strip()
        for k in ("Level1", "Level2", "Level3", "Level4")
        if bc.get(k)
    ]
    if not parts:
        for k in ("Gender", "ProductGroup", "Category"):
            v = (item.get(k) or "").strip()
            if v and v not in parts:
                parts.append(v)
    if not parts:
        parts.append(fallback_category)
    return " > ".join(parts)


def fetch_page_items(session, query: str, page_num: int, retries: int = 3) -> list[dict]:
    params = {
        "xhrKeys": "q,xhrKeys",
        "q": query,
        "PageIndex": str(page_num),
    }
    for attempt in range(1, retries + 1):
        try:
            resp = session.get(AJAX_URL, params=params, headers=HEADERS, timeout=30, **_IMPERSONATE)
            if resp.status_code == 200:
                data = resp.json()
                cat_list = data.get("CatalogList") or data
                return cat_list.get("Items") or []
            print(f"    [WARN] HTTP {resp.status_code} on page {page_num} (attempt {attempt})")
        except Exception as exc:
            print(f"    [WARN] Error on page {page_num} (attempt {attempt}): {exc}")
        time.sleep(2 * attempt)
    return []


# ── Per-category orchestration ─────────────────────────────────────────────────

def scrape_category(session, category: str, query: str, seen_global: set[tuple]) -> list[dict]:
    print(f"\n{'='*60}")
    print(f"  Category : {category.upper()}")
    print(f"  Query    : q={query}")
    print(f"  Target   : {TARGET_COUNT} products")
    print(f"{'='*60}")

    unique_products: list[dict] = []
    consecutive_empty = 0

    for page_num in range(1, MAX_PAGES + 1):
        items = fetch_page_items(session, query, page_num)
        if not items:
            print(f"    Page {page_num:>3}: no items — stopping")
            break

        new_count = 0
        for item in items:
            name = extract_item_name(item)
            price = extract_item_price(item)
            if name == "N/A" and not price:
                continue

            key = (name, price)
            if key not in seen_global:
                seen_global.add(key)
                unique_products.append({
                    "name": name,
                    "price_tl": price,
                    "category": extract_item_category(item, category),
                })
                new_count += 1
                if len(unique_products) >= TARGET_COUNT:
                    break

        print(f"    Page {page_num:>3}: +{new_count:>3} new  (category total: {len(unique_products)})")

        if new_count == 0:
            consecutive_empty += 1
            if consecutive_empty >= 8:
                print("    No new products on 8 consecutive pages — category exhausted")
                break
        else:
            consecutive_empty = 0

        if len(unique_products) >= TARGET_COUNT:
            print(f"    Target of {TARGET_COUNT} reached for '{category}'")
            break

        time.sleep(REQUEST_DELAY)

    print(f"  => {len(unique_products)} unique products for '{category}'")
    return unique_products


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    all_products: list[dict] = []
    seen_global: set[tuple] = set()
    session = http.Session()

    for category, query in SEARCH_TARGETS.items():
        products = scrape_category(session, category, query, seen_global)
        all_products.extend(products)

    if not all_products:
        raise SystemExit("No products scraped from LC Waikiki.")

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
    output_path = os.path.join(
        project_root,
        "InflationItems", "Datas", "03_Clothing", "LCWaikiki",
        OUTPUT_FILE,
    )
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "price_tl", "category"])
        writer.writeheader()
        writer.writerows(all_products)

    print(f"\nSaved {len(all_products)} products to {output_path}")


if __name__ == "__main__":
    main()
