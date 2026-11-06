from pathlib import Path
"""
eveshop_scraper.py — Eve Shop Daily Product Price Scraper

Uses Shopify Storefront GraphQL API (/api/2024-01/graphql.json) with cursor
pagination to reliably fetch the full catalog without REST /products.json 429 blocks.
"""

import csv
import os
import re
import sys
import time
from datetime import datetime
import requests

BASE_URL = "https://www.eveshop.com.tr"
GRAPHQL_URL = f"{BASE_URL}/api/2024-01/graphql.json"
DEFAULT_TOKEN = "0922c823144cd3ec45f3ea99a85f6a3e"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

PRODUCTS_QUERY = """
query GetProducts($cursor: String) {
  products(first: 250, after: $cursor) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      title
      productType
      variants(first: 50) {
        nodes {
          id
          sku
          title
          price {
            amount
          }
        }
      }
    }
  }
}
"""


def get_save_path():
    this_dir = Path(__file__).resolve()
    project_root = next((p for p in this_dir.parents if (p / ".git").exists() or (p / "InflationItems").exists()), this_dir.parents[5])
    datas_dir = os.path.join(project_root, "InflationItems", "Datas", "13_Personal_Care", "Cosmetics", "Eveshop")
    os.makedirs(datas_dir, exist_ok=True)
    today = datetime.now().strftime("%Y-%m-%d")
    return os.path.join(datas_dir, f"eveshop_{today}.csv")


def get_storefront_token(session: requests.Session) -> str:
    try:
        r = session.get(f"{BASE_URL}/", timeout=15)
        if r.status_code == 200:
            m = re.search(r'(?:storefrontAccessToken|accessToken)["\'\s:=]+([a-f0-9]{32})', r.text, re.I)
            if m:
                return m.group(1)
    except Exception:
        pass
    return DEFAULT_TOKEN


def fetch_graphql_page(session: requests.Session, token: str, cursor: str | None, max_retries: int = 5):
    gql_headers = {
        "X-Shopify-Storefront-Access-Token": token,
        "Content-Type": "application/json",
    }
    payload = {"query": PRODUCTS_QUERY, "variables": {"cursor": cursor}}
    for attempt in range(1, max_retries + 1):
        try:
            resp = session.post(GRAPHQL_URL, headers=gql_headers, json=payload, timeout=30)
            if resp.status_code == 200:
                body = resp.json()
                if "data" in body and body["data"] and "products" in body["data"]:
                    return body["data"]["products"]
                print(f"  GraphQL errors (attempt {attempt}): {body.get('errors')}")
            else:
                print(f"  HTTP {resp.status_code} (attempt {attempt}/{max_retries})")
        except Exception as e:
            print(f"  Error (attempt {attempt}/{max_retries}): {e}")
        time.sleep(2 * attempt)
    return None


def run():
    save_path = get_save_path()

    all_items = []
    seen = set()
    page = 1
    cursor = None

    print("🚀 Eveshop scraper started (Storefront GraphQL)...")

    session = requests.Session()
    session.headers.update(HEADERS)
    token = get_storefront_token(session)

    while True:
        products_block = fetch_graphql_page(session, token, cursor)
        if products_block is None:
            if len(all_items) < 6000:
                print(f"❌ ERROR: Scraper aborted prematurely on page {page} with only {len(all_items)} products. Not saving truncated file.")
                sys.exit(1)
            break

        nodes = products_block.get("nodes", [])
        if not nodes:
            break

        for p in nodes:
            title = (p.get("title") or "N/A").strip()
            product_type = p.get("productType") or ""
            variants = (p.get("variants") or {}).get("nodes") or []
            for v in variants:
                raw_id = str(v.get("id") or "").split("/")[-1]
                sku = v.get("sku") or raw_id
                key = f"{title}|{sku}"
                if key in seen:
                    continue
                seen.add(key)
                try:
                    price = float((v.get("price") or {}).get("amount", 0))
                except (ValueError, TypeError):
                    price = 0.0

                all_items.append({
                    "product_name": title,
                    "variant": v.get("title") or "",
                    "category": product_type,
                    "price": price,
                })

        print(f"  Page {page}: {len(nodes)} products (total: {len(all_items)})")
        page_info = products_block.get("pageInfo") or {}
        if not page_info.get("hasNextPage"):
            print(f"  Finished after {page} pages.")
            break
        cursor = page_info.get("endCursor")
        page += 1
        time.sleep(0.25)

    if not all_items:
        print("❌ No products collected.")
        sys.exit(1)

    with open(save_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["product_name", "price", "variant", "category"])
        writer.writeheader()
        writer.writerows(all_items)

    print(f"\n✅ {len(all_items)} records saved → {save_path}")


if __name__ == "__main__":
    run()
