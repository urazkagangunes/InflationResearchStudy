"""
Civil (civilim.com) scraper (03_Clothing)
=========================================

civilim.com is a Shopify store. Uses Shopify Storefront GraphQL API
(`/api/2024-01/graphql.json`) with cursor pagination to reliably fetch the
entire catalogue without REST `/products.json` HTTP 429 rate-limit blocks.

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
import requests as http

session = http.Session()

BASE_URL = "https://www.civilim.com"
GRAPHQL_URL = f"{BASE_URL}/api/2024-01/graphql.json"
DEFAULT_TOKEN = "3b74a48770d291fa5cb31866174be91e"
MAX_PAGES = 400
DELAY_SEC = 0.25

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}
session.headers.update(HEADERS)

PRODUCTS_QUERY = """
query GetProducts($cursor: String) {
  products(first: 250, after: $cursor) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      title
      handle
      productType
      vendor
      variants(first: 25) {
        nodes {
          availableForSale
          price {
            amount
          }
          compareAtPrice {
            amount
          }
        }
      }
    }
  }
}
"""

COLLECTION_QUERY = """
query GetCollectionProducts($handle: String!, $cursor: String) {
  collection(handle: $handle) {
    products(first: 250, after: $cursor) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        id
        title
        handle
        productType
        vendor
        variants(first: 25) {
          nodes {
            availableForSale
            price {
              amount
            }
            compareAtPrice {
              amount
            }
          }
        }
      }
    }
  }
}
"""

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
    ptype = normalize(product.get("productType", ""))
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


def get_storefront_token() -> str:
    try:
        r = session.get(f"{BASE_URL}/", timeout=15)
        if r.status_code == 200:
            m = re.search(r'(?:storefrontAccessToken|accessToken)["\'\s:=]+([a-f0-9]{32})', r.text, re.I)
            if m:
                return m.group(1)
    except Exception:
        pass
    return DEFAULT_TOKEN


def fetch_graphql_page(token: str, query: str, variables: dict, collection_mode: bool = False, retries: int = 5) -> dict | None:
    gql_headers = {
        "X-Shopify-Storefront-Access-Token": token,
        "Content-Type": "application/json",
    }
    for attempt in range(1, retries + 1):
        try:
            resp = session.post(GRAPHQL_URL, headers=gql_headers, json={"query": query, "variables": variables}, timeout=30)
            if resp.status_code == 200:
                body = resp.json()
                data = body.get("data") or {}
                if collection_mode:
                    col = data.get("collection") or {}
                    return col.get("products")
                if "products" in data:
                    return data["products"]
            print(f"  [WARN] HTTP {resp.status_code} (attempt {attempt})")
        except Exception as exc:
            print(f"  [WARN] {exc} (attempt {attempt})")
        time.sleep(2 * attempt)
    return None


def scrape_clothing_products() -> list[dict]:
    rows, seen = [], set()
    total_seen = 0
    token = get_storefront_token()

    sources = [
        ("all_products", PRODUCTS_QUERY, {}, False),
        ("collection:ayakkabi", COLLECTION_QUERY, {"handle": "ayakkabi"}, True),
    ]

    for source_name, query, base_vars, col_mode in sources:
        cursor = None
        for page in range(1, MAX_PAGES + 1):
            variables = dict(base_vars, cursor=cursor)
            block = fetch_graphql_page(token, query, variables, collection_mode=col_mode)
            if not block:
                break
            products = block.get("nodes") or []
            if not products:
                break
            total_seen += len(products)

            for p in products:
                pid = p.get("id")
                if pid in seen or not is_clothing(p):
                    continue
                seen.add(pid)
                variants = ((p.get("variants") or {}).get("nodes")) or []
                available = [v for v in variants if v.get("availableForSale")]
                pool = available or variants
                if not pool:
                    continue
                v = min(pool, key=lambda x: to_float((x.get("price") or {}).get("amount")) or float("inf"))
                price = to_float((v.get("price") or {}).get("amount"))
                if price is None:
                    continue
                cmp_price = to_float(((v.get("compareAtPrice") or {}).get("amount")))
                rows.append({
                    "product_name": (p.get("title") or "").strip(),
                    "price": price,
                    "compare_at_price": cmp_price,
                    "product_type": p.get("productType") or "",
                    "vendor": p.get("vendor") or "",
                    "available": bool(available),
                    "product_url": f"{BASE_URL}/products/{p.get('handle')}",
                })

            print(f"[{source_name}] page {page}: {len(products)} products | clothing kept so far: {len(rows)}")
            page_info = block.get("pageInfo") or {}
            if not page_info.get("hasNextPage"):
                break
            cursor = page_info.get("endCursor")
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
