"""
personal_effects_common.py — Shared utilities for Category 13 Personal Effects Scrapers
"""

from __future__ import annotations

import csv
import logging
import os
import re
import sys
import time
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlparse

# Setup paths
_THIS_DIR = Path(__file__).resolve().parent
REPO_ROOT = next((p for p in _THIS_DIR.parents if (p / "InflationItems").is_dir() and (p / "Inflations").is_dir()), _THIS_DIR.parents[3])
sys.path.insert(0, str(_THIS_DIR.parent))
from coicop_group13 import classify_personal_effect

# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("PersonalEffects")

import requests as http_requests

DEFAULT_STOREFRONT_TOKENS = {
    "www.bagmori.com": "614573184e9100ff00bde89d5602bb99",
    "www.derimod.com.tr": "c76d4523291fefd64f1dac101c4810f3",
    "www.civilim.com": "3b74a48770d291fa5cb31866174be91e",
}

COLLECTION_GQL_QUERY = """
query GetCollectionProducts($handle: String!, $cursor: String) {
  collection(handle: $handle) {
    products(first: 250, after: $cursor) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        title
        productType
        variants(first: 5) {
          nodes {
            price {
              amount
            }
          }
        }
      }
    }
  }
}
"""


def make_session():
    """Create session with standard browser headers."""
    session = http_requests.Session()
    session.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/123.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/html, */*",
        "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
    })
    session._gql_tokens = {}
    session._gql_collection_pages = {}
    return session


def _get_storefront_token(session, base_origin: str, host: str) -> str | None:
    if hasattr(session, "_gql_tokens") and host in session._gql_tokens:
        return session._gql_tokens[host]
    token = DEFAULT_STOREFRONT_TOKENS.get(host)
    try:
        r = session.get(base_origin, timeout=15)
        if r.status_code == 200:
            m = re.search(r'(?:storefrontAccessToken|accessToken)["\'\s:=]+([a-f0-9]{32})', r.text, re.I)
            if m:
                token = m.group(1)
    except Exception:
        pass
    if hasattr(session, "_gql_tokens") and token:
        session._gql_tokens[host] = token
    return token


def _fetch_shopify_collection_gql(session, base_origin: str, host: str, handle: str, page: int) -> dict | None:
    cache_key = (host, handle)
    if not hasattr(session, "_gql_collection_pages"):
        session._gql_collection_pages = {}

    if cache_key not in session._gql_collection_pages:
        token = _get_storefront_token(session, base_origin, host)
        if not token:
            return None
        gql_url = f"{base_origin.rstrip('/')}/api/2024-01/graphql.json"
        gql_headers = {
            "X-Shopify-Storefront-Access-Token": token,
            "Content-Type": "application/json",
        }
        pages = []
        cursor = None
        for _ in range(10):
            payload = {"query": COLLECTION_GQL_QUERY, "variables": {"handle": handle, "cursor": cursor}}
            resp = session.post(gql_url, headers=gql_headers, json=payload, timeout=25)
            if resp.status_code != 200:
                break
            body = resp.json()
            col = ((body.get("data") or {}).get("collection")) or {}
            prods_block = col.get("products") or {}
            nodes = prods_block.get("nodes") or []
            if not nodes:
                break
            converted = []
            for n in nodes:
                v_nodes = ((n.get("variants") or {}).get("nodes")) or []
                converted.append({
                    "title": n.get("title") or "",
                    "product_type": n.get("productType") or "",
                    "variants": [
                        {"price": (v.get("price") or {}).get("amount")}
                        for v in v_nodes
                    ],
                })
            pages.append(converted)
            page_info = prods_block.get("pageInfo") or {}
            if not page_info.get("hasNextPage"):
                break
            cursor = page_info.get("endCursor")
            time.sleep(0.2)
        session._gql_collection_pages[cache_key] = pages

    pages = session._gql_collection_pages.get(cache_key, [])
    if 1 <= page <= len(pages):
        return {"products": pages[page - 1]}
    return {"products": []}


def fetch_json(session, url: str, retries: int = 4, delay: float = 0.5) -> dict | list | None:
    """Fetch JSON endpoint with Shopify Storefront GraphQL support and REST fallback."""
    import json
    import urllib.request

    parsed = urlparse(url)
    base_origin = f"{parsed.scheme}://{parsed.netloc}/"
    col_match = re.match(r"^/collections/([^/]+)/products\.json$", parsed.path)
    if session and col_match:
        handle = col_match.group(1)
        qs = parse_qs(parsed.query)
        page = int(qs.get("page", ["1"])[0])
        try:
            gql_res = _fetch_shopify_collection_gql(session, base_origin, parsed.netloc, handle, page)
            if gql_res is not None:
                return gql_res
        except Exception:
            pass

    for attempt in range(1, retries + 1):
        try:
            if session:
                r = session.get(url, timeout=20)
                if r.status_code == 200:
                    try:
                        return r.json()
                    except Exception:
                        pass
                elif r.status_code in (429, 500, 502, 503, 504):
                    time.sleep(attempt * 2.0)
            else:
                req = urllib.request.Request(url, headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
                    "Accept": "application/json, text/plain, */*",
                    "Accept-Language": "tr-TR,tr;q=0.9",
                })
                with urllib.request.urlopen(req, timeout=20) as resp:
                    return json.loads(resp.read().decode("utf-8", errors="ignore"))
            time.sleep(delay)
        except Exception:
            time.sleep(attempt * 2.0)
    return None


def parse_price(val: any) -> float | None:
    """Safely parse float price from text or numbers."""
    if val is None:
        return None
    s = str(val).strip().replace("₺", "").replace("TL", "").replace("TRY", "").strip()
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        p = float(s)
        return p if p > 0 else None
    except ValueError:
        return None


def write_standard_csv(output_path: Path, rows: list[dict]) -> None:
    """
    Writes rows to CSV in standard 4-column schema:
      product_name,price,category_number,sub_category_number
    Ensures values with commas are quoted per Rule 2.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["product_name", "price", "category_number", "sub_category_number"]

    # Deduplicate by product_name
    dedup = {}
    for r in rows:
        name = r["product_name"].strip()
        if name and name not in dedup:
            dedup[name] = r

    unique_rows = sorted(dedup.values(), key=lambda x: x["product_name"])

    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(unique_rows)

    logger.info("✓ Saved %d valid products -> '%s'", len(unique_rows), output_path)
