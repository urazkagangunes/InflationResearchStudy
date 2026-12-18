"""
watsons_scraper.py — Watsons Daily Product Price Scraper

Fetches the live product sitemap from Watsons and queries the SAP Commerce
OCC v2 product API for live prices across all active products.
"""

from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
import csv
import gzip
import json
import os
import re
import threading
import time

from curl_cffi import requests

# --- File paths ---
_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = next((p for p in _THIS_DIR.parents if (p / ".git").exists()), _THIS_DIR.parents[4])
DATAS_DIR = os.path.join(_PROJECT_ROOT, "InflationItems", "Datas", "13_Personal_Care", "Cosmetics", "Watsons")
os.makedirs(DATAS_DIR, exist_ok=True)
MASTER_DB_PATH = os.path.join(DATAS_DIR, "watsons_master_db.json")
SITEMAP_CACHE_PATH = os.path.join(DATAS_DIR, "sitemap_cache.json")

SITEMAP_URL = "https://www.watsons.com.tr/api/v2/wtctr/sitemaps/Product-tr_TR-TRY"
PRODUCT_API_URL = "https://api.watsons.com.tr/api/v2/wtctr/products/{code}?fields=DEFAULT"
MAX_WORKERS = 4

_thread_local = threading.local()


def _get_session() -> requests.Session:
    """Return a thread-local curl_cffi Session reusing TCP connections."""
    session = getattr(_thread_local, "session", None)
    if session is None:
        session = requests.Session(impersonate="chrome")
        _thread_local.session = session
    return session


def fetch_live_sitemap() -> dict[str, str]:
    """Download and parse the live Watsons product sitemap, falling back to cache on error."""
    try:
        resp = _get_session().get(SITEMAP_URL, timeout=30)
        resp.raise_for_status()
        raw = resp.content
        if raw[:2] == b"\x1f\x8b":
            xml_text = gzip.decompress(raw).decode("utf-8", errors="ignore")
        else:
            xml_text = resp.text

        sitemap_data: dict[str, str] = {}
        for block in re.findall(r"<url>(.*?)</url>", xml_text, flags=re.DOTALL):
            loc_m = re.search(r"<loc>(.*?)</loc>", block)
            if not loc_m:
                continue
            url = loc_m.group(1).strip()
            mod_m = re.search(r"<lastmod>(.*?)</lastmod>", block)
            lastmod = mod_m.group(1).strip() if mod_m else ""
            if "/p/" in url:
                sitemap_data[url] = lastmod

        if sitemap_data:
            with open(SITEMAP_CACHE_PATH, "w", encoding="utf-8") as f:
                json.dump(sitemap_data, f, indent=2, ensure_ascii=False)
            print(f"🗺️  Fetched live sitemap: {len(sitemap_data)} product URLs")
            return sitemap_data
    except Exception as e:
        print(f"⚠️  Live sitemap fetch failed ({e}); trying cached sitemap...")

    if os.path.exists(SITEMAP_CACHE_PATH):
        with open(SITEMAP_CACHE_PATH, "r", encoding="utf-8") as f:
            cached = json.load(f)
        print(f"📂 Loaded fallback sitemap cache: {len(cached)} URLs")
        return cached

    return {}


def fetch_product(item: tuple[str, str]) -> dict | None:
    """Fetch live name and price for a single product URL via the OCC API."""
    url, lastmod = item
    code = url.split("/p/")[-1].strip()
    if not code:
        return None

    api_url = PRODUCT_API_URL.format(code=code)
    headers = {"Accept": "application/json"}

    for attempt in range(4):
        try:
            resp = _get_session().get(api_url, headers=headers, timeout=15)
            if resp.status_code in (400, 404):
                return None
            if resp.status_code in (403, 429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            resp.raise_for_status()
            data = resp.json()
            time.sleep(0.05)

            name = (data.get("name") or "").strip()
            price_obj = data.get("price") or {}
            price = (price_obj.get("formattedValue") or "").strip()
            if not price and price_obj.get("value") is not None:
                price = f"{float(price_obj['value']):.2f} ₺".replace(".", ",")

            if not name or not price:
                return None

            return {
                "product_name": name,
                "price": price,
                "url": url,
                "lastmod": lastmod,
            }
        except Exception:
            if attempt < 2:
                time.sleep(0.8 * (attempt + 1))
    return None


def run_scraper():
    sitemap_data = fetch_live_sitemap()
    if not sitemap_data:
        print("❌ No product URLs available. Aborting.")
        return

    today_str = datetime.now().strftime("%Y-%m-%d")
    csv_file = os.path.join(DATAS_DIR, f"watsons_{today_str}.csv")

    items = list(sitemap_data.items())
    total_items = len(items)
    print(f"🚀 Watsons live API scraper started ({today_str}) — {total_items} products, {MAX_WORKERS} workers")

    results: list[dict] = []
    processed = 0

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [executor.submit(fetch_product, it) for it in items]
        for fut in as_completed(futures):
            processed += 1
            res = fut.result()
            if res:
                results.append(res)
            if processed % 1000 == 0 or processed == total_items:
                print(f"  Progress: {processed}/{total_items} checked, {len(results)} priced")

    if not results:
        print("❌ No products collected.")
        return

    # Sort deterministically by URL so diffs are clean
    results.sort(key=lambda r: r["url"])

    with open(csv_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["product_name", "price", "url"])
        writer.writeheader()
        for r in results:
            writer.writerow({"product_name": r["product_name"], "price": r["price"], "url": r["url"]})

    master_db = {
        r["url"]: {"lastmod": r["lastmod"], "name": r["product_name"], "price": r["price"]}
        for r in results
    }
    with open(MASTER_DB_PATH, "w", encoding="utf-8") as db_f:
        json.dump(master_db, db_f, indent=2, ensure_ascii=False)

    print(f"\n🎉 Scraping finished: {len(results)} live products saved -> {csv_file}")


if __name__ == "__main__":
    run_scraper()
