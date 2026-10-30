"""
Civil (civilim.com) scraper (03_Clothing)
=========================================

civilim.com is a Shopify store. The previous implementation discovered
collections via the sitemap and then requested every single product page
(~20k requests). After a few hundred requests Shopify answered with
`429 Too Many Requests` and the job hit the 2-hour runner timeout.

Shopify exposes the full public catalogue through the paginated JSON endpoint
`/products.json?limit=250&page=N`, so the whole store is fetched in a few dozen
requests. Products are then filtered to clothing only, using the Shopify
`product_type` (e.g. "Kız Çocuk Sweatshirt") and, when that is empty, the title.

Output:
    InflationItems/Datas/03_Clothing/Civil/civilim_<YYYY-MM-DD>.csv
    columns: product_name, price, compare_at_price, product_type, vendor,
             available, product_url
"""

import csv
import os
import re
import time
from datetime import datetime

try:
    from curl_cffi import requests as http
    _IMPERSONATE = {"impersonate": "chrome120"}
except ImportError:  # pragma: no cover - fallback when curl_cffi is missing
    import requests as http
    _IMPERSONATE = {}

BASE_URL = "https://www.civilim.com"
PAGE_LIMIT = 250        # Shopify maximum page size
MAX_PAGES = 400         # safety limit (100k products)
DELAY_SEC = 1.0         # polite delay between pages (avoids 429)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

# Clothing & footwear keywords (matched on the normalised product_type / title).
CLOTHING_KEYWORDS = [
    "sweatshirt", "esofman", "takim", "body", "badi", "hirka", "yelek", "kazak",
    "sueter", "suveter", "tulum", "salopet", "mont", "kaban", "yagmurluk",
    "elbise", "jile", "pantolon", "jean", "gomlek", "tayt", "zibin", "tisort",
    "t shirt", "sort", "kapri", "ic giyim", "pijama", "corap", "plaj", "mayo",
    "bikini", "etek", "bolero", "atlet", "kulot", "boxer", "hastane cikisi",
    "ceket", "bluz", "polar", "bere", "eldiven", "ayakkabi", "sneaker", "bot",
    "cizme", "sandalet", "panduf", "babet", "terlik", "patik",
]

# Non-clothing items that may still match a keyword above (toys, baby care...).
EXCLUDE_KEYWORDS = [
    "oyuncak", "araba", "pelus", "bebek arabasi",
    "mama sandalyesi", "oto koltugu", "ana kucagi", "park yatak", "mendil",
    " bez ", "bantli bez", "devam sut", "gogus pedi", "biberon", "emzik", "battaniye", "kundak",
    "bornoz", "havlu", "nevresim", "canta", "destek minderi", "manken",
    "oyun seti", "kumandali", "puzzle", "kitap",
]

# Canonical COICOP data folder (resolved relative to this file, CWD-independent).
_INFLATION_ITEMS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DATA_DIR = os.path.join(_INFLATION_ITEMS, "Datas", "03_Clothing", "Civil")

_TR_MAP = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


def normalize(text: str) -> str:
    """Lower-case, strip Turkish diacritics and punctuation -> single spaces."""
    text = (text or "").translate(_TR_MAP).lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return f" {text.strip()} "


def is_clothing(product: dict) -> bool:
    ptype = normalize(product.get("product_type", ""))
    title = normalize(product.get("title", ""))
    basis = ptype if ptype.strip() else title
    if any(k in basis for k in EXCLUDE_KEYWORDS):
        return False
    return any(k in basis for k in CLOTHING_KEYWORDS)


def to_float(value) -> float | None:
    try:
        return round(float(value), 2) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


def fetch_page(url: str, retries: int = 5) -> list[dict] | None:
    for attempt in range(1, retries + 1):
        try:
            resp = http.get(url, headers=HEADERS, timeout=40, **_IMPERSONATE)
            if resp.status_code == 200:
                return resp.json().get("products", [])
            if resp.status_code == 429:
                wait = 20 * attempt
                print(f"  [429] rate limited on {url}, sleeping {wait}s")
                time.sleep(wait)
                continue
            print(f"  [WARN] HTTP {resp.status_code} on {url} (attempt {attempt})")
        except Exception as exc:
            print(f"  [WARN] {exc} on {url} (attempt {attempt})")
        time.sleep(5 * attempt)
    return None


def scrape_clothing_products() -> list[dict]:
    rows, seen = [], set()
    total_seen = 0

    endpoints = [
        f"{BASE_URL}/products.json?limit={PAGE_LIMIT}&page={{page}}",
        f"{BASE_URL}/collections/ayakkabi/products.json?limit={PAGE_LIMIT}&page={{page}}",
    ]

    for ep_template in endpoints:
        for page in range(1, MAX_PAGES + 1):
            url = ep_template.format(page=page)
            products = fetch_page(url)
            if products is None:
                print(f"URL {url} could not be fetched, skipping rest of this endpoint.")
                break
            if not products:
                break
            total_seen += len(products)

            for p in products:
                if p.get("id") in seen or not is_clothing(p):
                    continue
                seen.add(p.get("id"))
                variants = p.get("variants") or []
                # Use the cheapest available variant as the shelf price (fallback: first variant).
                available = [v for v in variants if v.get("available")]
                pool = available or variants
                if not pool:
                    continue
                v = min(pool, key=lambda x: to_float(x.get("price")) or float("inf"))
                price = to_float(v.get("price"))
                if price is None:
                    continue
                rows.append({
                    "product_name": (p.get("title") or "").strip(),
                    "price": price,
                    "compare_at_price": to_float(v.get("compare_at_price")),
                    "product_type": p.get("product_type") or "",
                    "vendor": p.get("vendor") or "",
                    "available": bool(available),
                    "product_url": f"{BASE_URL}/products/{p.get('handle')}",
                })

            print(f"page {page}: {len(products)} products | clothing kept so far: {len(rows)}")
            time.sleep(DELAY_SEC)

    print(f"Catalogue size: {total_seen} | clothing products: {len(rows)}")
    return rows


def save_to_csv(rows: list[dict]) -> str:
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, f"civilim_{datetime.now().strftime('%Y-%m-%d')}.csv")
    fieldnames = ["product_name", "price", "compare_at_price", "product_type",
                  "vendor", "available", "product_url"]
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"CSV saved: {path}")
    return path


if __name__ == "__main__":
    data = scrape_clothing_products()
    if not data:
        raise SystemExit("No clothing products scraped from civilim.com.")
    save_to_csv(data)
    print(f"Total rows: {len(data)}")
