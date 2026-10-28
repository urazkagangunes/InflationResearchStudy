"""
hm_scraper.py — H&M Türkiye Daily Product & Price Scraper
=========================================================

Fetches all clothing, footwear, and accessory products across Baby, Girls,
Boys, Women, and Men from H&M Türkiye's search-services REST API:
    https://api.hm.com/search-services/v1/tr_tr/listing/resultpage

Uses `curl_cffi` with Chrome TLS impersonation to bypass Akamai protection
and writes deduplicated daily records with TÜİK 2026 COICOP basket codes to:
    InflationItems/Datas/03_Clothing/H&M/hm_<YYYY-MM-DD>.csv
"""

from __future__ import annotations

import argparse
import csv
import logging
import os
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
from typing import Optional

from curl_cffi import requests

# Import COICOP Group 03 classifier
_THIS_DIR = Path(__file__).resolve().parent
_GROUP03_CODES_DIR = _THIS_DIR.parent
if str(_GROUP03_CODES_DIR) not in sys.path:
    sys.path.insert(0, str(_GROUP03_CODES_DIR))

try:
    from coicop_group03 import classify_clothing_product
except ImportError:
    classify_clothing_product = None

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

# ── Constants & Paths ────────────────────────────────────────────────────────
API_BASE_URL = "https://api.hm.com/search-services/v1/tr_tr/listing/resultpage"
SITE_BASE_URL = "https://www2.hm.com"
PAGE_SIZE = 72
MAX_RETRIES = 6
RETRY_BACKOFF = 3.0
REQUEST_DELAY = 0.25

_INFLATION_ITEMS_DIR = _THIS_DIR.parents[2]
OUTPUT_DIR = _INFLATION_ITEMS_DIR / "Datas" / "03_Clothing" / "H&M"

DEFAULT_HEADERS = {
    "Accept": "application/json",
    "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
    "Referer": "https://www2.hm.com/tr_tr/",
    "Origin": "https://www2.hm.com",
}

# Ordered from most specific segment (Baby, Girls, Boys) to general (Women, Men)
# so cross-listed items retain their most specific segment context first.
CATEGORIES: list[tuple[str, str, str]] = [
    # Baby (Bebek)
    ("Bebek > Giyim",                    "/baby/shop-by-product/clothing",   "kids_newbornbaby_clothing"),
    ("Bebek > Dış Giyim",                "/baby/shop-by-product/outerwear",  "kids_newbornbaby_outerwear"),
    ("Bebek > Ayakkabı",                 "/baby/shop-by-product/shoes",      "kids_newbornbaby_shoes"),
    ("Bebek > Aksesuar",                 "/baby/shop-by-product/accessories","kids_newbornbaby_accessories"),
    # Girls (Kız Çocuk 2-8Y & 9-14Y)
    ("Kız Çocuk > Giyim",                "/kids/girls/clothing",             "kids_girls_clothing"),
    ("Kız Çocuk > Dış Giyim",            "/kids/girls/outerwear",            "kids_girls_outerwear"),
    ("Kız Çocuk > Ayakkabı",             "/kids/girls/shoes",                "kids_girls_shoes"),
    ("Kız Çocuk > Aksesuar",             "/kids/girls/accessories",          "kids_girls_accessories"),
    ("Kız Çocuk 9-14 Yaş > Giyim",       "/kids/girls-9-14y/clothing",       "kids_oldergirls_clothing"),
    ("Kız Çocuk 9-14 Yaş > Dış Giyim",   "/kids/girls-9-14y/outerwear",      "kids_oldergirls_outerwear"),
    ("Kız Çocuk 9-14 Yaş > Ayakkabı",    "/kids/girls-9-14y/shoes",          "kids_oldergirls_shoes"),
    ("Kız Çocuk 9-14 Yaş > Aksesuar",    "/kids/girls-9-14y/accessories",    "kids_oldergirls_accessories"),
    # Boys (Erkek Çocuk 2-8Y & 9-14Y)
    ("Erkek Çocuk > Giyim",              "/kids/boys/clothing",              "kids_boys_clothing"),
    ("Erkek Çocuk > Dış Giyim",          "/kids/boys/outerwear",             "kids_boys_outerwear"),
    ("Erkek Çocuk > Ayakkabı",           "/kids/boys/shoes",                 "kids_boys_shoes"),
    ("Erkek Çocuk > Aksesuar",           "/kids/boys/accessories",           "kids_boys_accessories"),
    ("Erkek Çocuk 9-14 Yaş > Giyim",     "/kids/boys-9-14y/clothing",        "kids_olderboys_clothing"),
    ("Erkek Çocuk 9-14 Yaş > Dış Giyim", "/kids/boys-9-14y/outerwear",       "kids_olderboys_outerwear"),
    ("Erkek Çocuk 9-14 Yaş > Ayakkabı",  "/kids/boys-9-14y/shoes",           "kids_olderboys_shoes"),
    ("Erkek Çocuk 9-14 Yaş > Aksesuar",  "/kids/boys-9-14y/accessories",     "kids_olderboys_accessories"),
    # Women (Kadın)
    ("Kadın > Giyim",                    "/ladies/shop-by-product/view-all", "ladies_viewall"),
    ("Kadın > Ayakkabı",                 "/ladies/shoes/view-all",           "ladies_shoes"),
    ("Kadın > Aksesuar",                 "/ladies/accessories/view-all",     "ladies_accessories"),
    # Men (Erkek)
    ("Erkek > Giyim",                    "/men/shop-by-product/view-all",    "men_viewall"),
    ("Erkek > Ayakkabı",                 "/men/shoes/view-all",              "men_shoes"),
    ("Erkek > Aksesuar",                 "/men/accessories/view-all",        "men_accessories"),
]

FIELDNAMES = [
    "product_name",
    "price",
    "product_id",
    "brand",
    "category",
    "color",
    "regular_price",
    "discount_pct",
    "currency",
    "url",
    "category_number",
    "sub_category_number",
]


def _make_session() -> requests.Session:
    session = requests.Session(impersonate="chrome")
    session.headers.update(DEFAULT_HEADERS)
    return session


def _fetch_page(
    session: requests.Session,
    page_id: str,
    category_id: str,
    page: int,
) -> Optional[dict]:
    url = (
        f"{API_BASE_URL}"
        f"?pageSource=PLP&page={page}&sort=RELEVANCE"
        f"&pageId={page_id}&page-size={PAGE_SIZE}"
        f"&categoryId={category_id}"
        f"&filters=sale:false||oldSale:false&touchPoint=DESKTOP&skipStockCheck=false"
    )
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = session.get(url, timeout=25)
            if resp.status_code == 404:
                return None
            if resp.status_code in (403, 429, 502, 503, 504):
                wait = RETRY_BACKOFF * attempt + random.uniform(0.5, 2.0)
                logger.warning(
                    "HTTP %d on %s page %d (attempt %d/%d). Sleeping %.1fs...",
                    resp.status_code, category_id, page, attempt, MAX_RETRIES, wait,
                )
                time.sleep(wait)
                continue
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:
            if attempt == MAX_RETRIES:
                logger.error("Failed %s page %d after %d attempts: %s", category_id, page, MAX_RETRIES, exc)
                return None
            wait = RETRY_BACKOFF * attempt
            time.sleep(wait)
    return None


def _extract_record(item: dict, section_label: str) -> Optional[dict]:
    if not isinstance(item, dict):
        return None

    name = (item.get("productName") or item.get("title") or "").strip()
    product_id = str(item.get("id") or item.get("articleCode") or "").strip()
    if not name or not product_id:
        return None

    prices = item.get("prices") or []
    numeric_prices = []
    for p in prices:
        val = p.get("price")
        if val is not None:
            try:
                numeric_prices.append(float(val))
            except (TypeError, ValueError):
                pass

    if not numeric_prices:
        return None

    sale_price = round(min(numeric_prices), 2)
    regular_price = round(max(numeric_prices), 2)
    if sale_price <= 0:
        return None

    discount_pct = 0.0
    if regular_price > sale_price:
        discount_pct = round((1.0 - sale_price / regular_price) * 100.0, 2)

    main_cat = (item.get("mainCatCode") or item.get("category") or "").strip()
    full_category = f"{section_label} | {main_cat}" if main_cat else section_label
    color = (item.get("colorName") or "").strip()
    rel_url = (item.get("url") or item.get("pdpUrl") or "").strip()
    full_url = f"{SITE_BASE_URL}{rel_url}" if rel_url.startswith("/") else rel_url

    cat_no, sub_no = "03", "0"
    if classify_clothing_product is not None:
        cat_no, sub_no = classify_clothing_product(name, full_category, "H&M")

    return {
        "product_name": name,
        "price": sale_price,
        "product_id": product_id,
        "brand": item.get("brandName") or "H&M",
        "category": full_category,
        "color": color,
        "regular_price": regular_price,
        "discount_pct": discount_pct,
        "currency": "TRY",
        "url": full_url,
        "category_number": cat_no,
        "sub_category_number": sub_no,
    }


def scrape_category(
    section_label: str,
    page_id: str,
    category_id: str,
    max_pages: Optional[int] = None,
) -> list[dict]:
    session = _make_session()
    records: list[dict] = []

    first_data = _fetch_page(session, page_id, category_id, page=1)
    if not first_data:
        logger.warning("[%s] No data returned on page 1.", section_label)
        return records

    plp_list = first_data.get("plpList") or {}
    product_list = plp_list.get("productList") or []
    pagination = first_data.get("pagination") or {}
    total_pages = int(pagination.get("totalPages") or 1)
    if max_pages is not None:
        total_pages = min(total_pages, max_pages)

    for item in product_list:
        rec = _extract_record(item, section_label)
        if rec:
            records.append(rec)

    logger.info(
        "[%s] Page 1/%d -> %d items (total hits: %s)",
        section_label, total_pages, len(records), plp_list.get("numberOfHits", "?"),
    )

    for page in range(2, total_pages + 1):
        time.sleep(REQUEST_DELAY + random.uniform(0.05, 0.20))
        data = _fetch_page(session, page_id, category_id, page=page)
        if not data:
            continue
        items = (data.get("plpList") or {}).get("productList") or []
        if not items:
            break
        for item in items:
            rec = _extract_record(item, section_label)
            if rec:
                records.append(rec)
        if page % 10 == 0 or page == total_pages:
            logger.info("[%s] Progress: page %d/%d (%d items)", section_label, page, total_pages, len(records))

    return records


def main() -> int:
    parser = argparse.ArgumentParser(description="H&M Türkiye product scraper")
    parser.add_argument("--workers", type=int, default=3, help="Parallel category workers (default: 3)")
    parser.add_argument("--max-pages", type=int, default=None, help="Cap pages per category (for testing)")
    args = parser.parse_args()

    today_str = os.getenv("SCRAPE_DATE_OVERRIDE", "").strip() or datetime.now().strftime("%Y-%m-%d")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR / f"hm_{today_str}.csv"

    logger.info("Starting H&M Türkiye scrape for %s -> %s", today_str, output_file)
    start_time = time.time()

    category_results: dict[int, list[dict]] = {}
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        future_to_idx = {
            pool.submit(scrape_category, label, page_id, cat_id, args.max_pages): idx
            for idx, (label, page_id, cat_id) in enumerate(CATEGORIES)
        }
        for fut in as_completed(future_to_idx):
            idx = future_to_idx[fut]
            label = CATEGORIES[idx][0]
            try:
                category_results[idx] = fut.result()
            except Exception as exc:
                logger.error("[%s] Worker failed: %s", label, exc)
                category_results[idx] = []

    # Deduplicate in deterministic category priority order (Baby -> Kids -> Women -> Men)
    seen_ids: set[str] = set()
    unique_records: list[dict] = []
    for idx in range(len(CATEGORIES)):
        for rec in category_results.get(idx, []):
            pid = rec["product_id"]
            if pid not in seen_ids:
                seen_ids.add(pid)
                unique_records.append(rec)

    if not unique_records:
        logger.error("No products collected from H&M Türkiye.")
        return 1

    with open(output_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(unique_records)

    elapsed = time.time() - start_time
    coded_count = sum(1 for r in unique_records if r["sub_category_number"] != "0")
    logger.info(
        "[DONE] Saved %d unique H&M products (%d with TÜİK basket codes) to %s in %.1fs",
        len(unique_records), coded_count, output_file, elapsed,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
