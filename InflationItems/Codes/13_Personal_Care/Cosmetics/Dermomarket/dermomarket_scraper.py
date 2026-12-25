"""
dermomarket_scraper.py — High-Performance, Resilient Dermomarket Daily Scraper

Features:
- Fast & lightweight direct HTTP fetching with TLS impersonation (curl_cffi / requests)
- Avoids heavy browser/JavaScript overhead and eliminates timeout failures
- Multi-threaded category processing with polite rate-limiting
- Automatic retry with exponential backoff on transient network / server errors
- Second-pass recovery for any intermittently failed pages
- Fallback to headless Selenium if explicitly requested (--selenium)
- CLI support for --date, --overwrite, --workers, and --delay

Usage:
    python dermomarket_scraper.py
    python dermomarket_scraper.py --date 2026-10-30 --overwrite --workers 4
"""

import argparse
import ast
import csv
import json
import logging
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

# ── Dependencies ─────────────────────────────────────────────────────────────
try:
    from bs4 import BeautifulSoup
except ImportError:
    print("Error: beautifulsoup4 is required. Run: pip install beautifulsoup4 lxml")
    sys.exit(1)

# Check for curl_cffi or standard requests
USE_CURL_CFFI = False
try:
    from curl_cffi import requests as curl_requests
    USE_CURL_CFFI = True
except ImportError:
    curl_requests = None

try:
    import requests as std_requests
except ImportError:
    std_requests = None

if not USE_CURL_CFFI and not std_requests:
    print("Warning: Neither curl_cffi nor requests found. Falling back to selenium.")

# ── Output Directory ─────────────────────────────────────────────────────────
REPO_ROOT = next((p for p in Path(__file__).resolve().parents if (p / ".git").exists()), Path(__file__).resolve().parents[5])
OUT_DIR = REPO_ROOT / "InflationItems" / "Datas" / "13_Personal_Care" / "Cosmetics" / "Dermomarket"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ── Configuration ─────────────────────────────────────────────────────────────
BASE_URL = "https://www.dermomarket.com"

CATEGORIES = [
    {"name": "Oral Care", "slug": "agiz-bakimi"},
    {"name": "Mother and Baby", "slug": "anne-bebek"},
    {"name": "Skin Care", "slug": "cilt-bakimi"},
    {"name": "Home and Living", "slug": "ev-ve-yasam"},
    {"name": "Sun Care", "slug": "gunes-bakimi"},
    {"name": "Personal Care", "slug": "kisisel-bakim"},
    {"name": "Makeup", "slug": "makyaj"},
    {"name": "Perfume and Deodorant", "slug": "parfum-ve-deodorant"},
    {"name": "Hair Care", "slug": "sac-bakimi"},
    {"name": "Vitamin and Health", "slug": "vitamin-ve-saglik"},
]

DEFAULT_TIMEOUT = 15
DEFAULT_RETRIES = 3
DEFAULT_WORKERS = 4
DEFAULT_DELAY = 0.35

# Price regex: "633,25 TL" or "1.993,25 TL"
_PRICE_RE = re.compile(r"([\d]{1,3}(?:\.[\d]{3})*,\d{2})\s*TL")

# ── Logging Setup ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)


# ── Price Parsing ─────────────────────────────────────────────────────────────
def parse_price(text: str) -> float | None:
    """Extract price float from text: '1.993,25 TL' -> 1993.25."""
    matches = _PRICE_RE.findall(text)
    if not matches:
        return None
    try:
        val = float(matches[-1].replace(".", "").replace(",", "."))
        return val if val > 0 else None
    except ValueError:
        return None


# ── Page HTML Parser ──────────────────────────────────────────────────────────
_PRODUCT_DATA_RE = re.compile(r"PRODUCT_DATA\.push\(JSON\.parse\('(.*?)'\)\);")


def parse_products_from_html(html: str) -> list[dict]:
    """Extract product names and prices from page HTML (PRODUCT_DATA JSON or card HTML)."""
    products = []
    seen = set()

    for raw in _PRODUCT_DATA_RE.findall(html):
        try:
            item = json.loads(ast.literal_eval("'" + raw + "'"))
        except Exception:
            continue
        name = str(item.get("name") or "").strip()
        if not name or name in seen:
            continue
        raw_price = item.get("total_sale_price")
        if raw_price is None or float(raw_price or 0) <= 0:
            raw_price = item.get("total_price")
        try:
            price = float(raw_price)
        except (TypeError, ValueError):
            continue
        if price <= 0:
            continue
        seen.add(name)
        products.append({
            "product_name": name,
            "price": price,
        })

    if products:
        return products

    soup = BeautifulSoup(html, "lxml" if "lxml" in sys.modules or True else "html.parser")

    cards = soup.select("div.product-item, [data-selector='.product-detail-card']")
    for card in cards:
        link = card.select_one("a[title]")
        if not link:
            continue

        name = link.get("title", "").strip()
        if not name or name in seen:
            continue

        card_text = card.get_text(separator=" ", strip=True)
        price = parse_price(card_text)
        if price is None:
            continue

        seen.add(name)
        products.append({
            "product_name": name,
            "price": price,
        })

    return products


def get_total_pages(html: str) -> int:
    """Extract max page number from pagination links."""
    soup = BeautifulSoup(html, "lxml" if "lxml" in sys.modules or True else "html.parser")
    max_page = 1

    page_links = soup.find_all("a", href=re.compile(r"pg=\d+"))
    for link in page_links:
        href = link.get("href", "")
        match = re.search(r"pg=(\d+)", href)
        if match:
            pg = int(match.group(1))
            if pg > max_page:
                max_page = pg

    if max_page == 1:
        # Fallback check pagination list items
        page_nums = soup.select("ul.pagination li a, .pager a, nav a")
        for el in page_nums:
            text = el.get_text(strip=True)
            if text.isdigit():
                pg = int(text)
                if pg > max_page:
                    max_page = pg

    return max_page


# ── HTTP Session Creator ──────────────────────────────────────────────────────
def create_http_session():
    """Creates a configured HTTP session with browser headers and keep-alive."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "DNT": "1",
        "Upgrade-Insecure-Requests": "1",
    }

    if USE_CURL_CFFI:
        session = curl_requests.Session(impersonate="chrome120")
        session.headers.update(headers)
        return session
    elif std_requests:
        session = std_requests.Session()
        session.headers.update(headers)
        return session
    else:
        return None


# ── Resilient Page Fetcher ────────────────────────────────────────────────────
def fetch_url(session, url: str, retries: int = DEFAULT_RETRIES, timeout: int = DEFAULT_TIMEOUT) -> str | None:
    """Fetches URL with automatic retries and exponential backoff."""
    for attempt in range(1, retries + 1):
        try:
            resp = session.get(url, timeout=timeout)
            if resp.status_code == 200 and resp.text:
                return resp.text
            elif resp.status_code in (429, 500, 502, 503, 504):
                sleep_time = attempt * 1.5
                logger.warning(f"HTTP {resp.status_code} for {url} — retry {attempt}/{retries} in {sleep_time:.1f}s")
                time.sleep(sleep_time)
            else:
                logger.warning(f"HTTP {resp.status_code} for {url} — retry {attempt}/{retries}")
                time.sleep(attempt * 1.0)
        except Exception as e:
            sleep_time = attempt * 1.5
            logger.warning(f"Fetch error on {url} ({e}) — retry {attempt}/{retries} in {sleep_time:.1f}s")
            time.sleep(sleep_time)

    return None


# ── Category Scraping Worker (HTTP) ──────────────────────────────────────────
def scrape_category_http(category: dict, retries: int, timeout: int, delay: float) -> list[dict]:
    """Scrapes all pages of a category with retries and recovery."""
    session = create_http_session()
    cat_name = category["name"]
    cat_slug = category["slug"]
    cat_url = f"{BASE_URL}/{cat_slug}"

    all_products = []
    seen_names = set()

    # 1. Fetch First Page (with up to 4 retries)
    first_html = None
    for attempt in range(1, 5):
        first_html = fetch_url(session, cat_url, retries=2, timeout=timeout)
        if first_html:
            break
        logger.warning(f"[{cat_name}] Failed to load category index — attempt {attempt}/4")
        time.sleep(attempt * 2.0)

    if not first_html:
        logger.error(f"❌ [{cat_name}] Category could not be reached after multiple attempts!")
        return []

    total_pages = get_total_pages(first_html)
    logger.info(f"▶ [{cat_name}] Discovered {total_pages} page(s)")

    # Parse Page 1
    p1_items = parse_products_from_html(first_html)
    for p in p1_items:
        if p["product_name"] not in seen_names:
            seen_names.add(p["product_name"])
            all_products.append(p)

    failed_pages = []

    # 2. Iterate remaining pages
    for page in range(2, total_pages + 1):
        page_url = f"{cat_url}?pg={page}"
        html = fetch_url(session, page_url, retries=retries, timeout=timeout)

        if not html:
            failed_pages.append(page)
            logger.warning(f"  [{cat_name}] Page {page}/{total_pages} failed; queued for recovery.")
            continue

        page_items = parse_products_from_html(html)
        new_items = []
        for p in page_items:
            if p["product_name"] not in seen_names:
                seen_names.add(p["product_name"])
                new_items.append(p)

        all_products.extend(new_items)

        if page % 10 == 0 or page == total_pages:
            logger.info(f"  [{cat_name}] Page {page}/{total_pages}: {len(all_products)} items collected")

        time.sleep(delay)

    # 3. Second-pass recovery for any failed pages
    if failed_pages:
        logger.info(f"  [{cat_name}] Recovering {len(failed_pages)} failed page(s): {failed_pages}")
        time.sleep(2.0)
        still_failed = []
        for page in failed_pages:
            page_url = f"{cat_url}?pg={page}"
            html = fetch_url(session, page_url, retries=4, timeout=timeout + 5)
            if html:
                page_items = parse_products_from_html(html)
                for p in page_items:
                    if p["product_name"] not in seen_names:
                        seen_names.add(p["product_name"])
                        all_products.append(p)
                logger.info(f"  [{cat_name}] ✓ Page {page} successfully recovered")
            else:
                still_failed.append(page)
            time.sleep(delay * 1.5)

        if still_failed:
            logger.error(f"  [{cat_name}] ⚠️ Could not recover pages: {still_failed}")

    logger.info(f"✓ [{cat_name}] Complete: {len(all_products)} products collected\n")
    return all_products


# ── Selenium Fallback Scraper (if explicitly requested) ──────────────────────
def scrape_category_selenium(category: dict, timeout: int, delay: float) -> list[dict]:
    """Fallback using headless Chrome."""
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait
    from webdriver_manager.chrome import ChromeDriverManager

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--blink-settings=imagesEnabled=false")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.set_page_load_timeout(timeout * 2)

    cat_name = category["name"]
    cat_url = f"{BASE_URL}/{category['slug']}"
    all_products = []
    seen = set()

    try:
        driver.get(cat_url)
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.product-item, [data-selector='.product-detail-card']"))
        )
        total_pages = get_total_pages(driver.page_source)
        logger.info(f"▶ [{cat_name}] (Selenium) Discovered {total_pages} page(s)")

        for page in range(1, total_pages + 1):
            if page > 1:
                url = f"{cat_url}?pg={page}"
                driver.get(url)
                WebDriverWait(driver, timeout).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div.product-item, [data-selector='.product-detail-card']"))
                )

            items = parse_products_from_html(driver.page_source)
            for p in items:
                if p["product_name"] not in seen:
                    seen.add(p["product_name"])
                    all_products.append(p)
            time.sleep(delay)
    finally:
        driver.quit()

    return all_products


# ── Worker Router ─────────────────────────────────────────────────────────────
def worker(category: dict, args) -> list[dict]:
    if args.selenium or (not USE_CURL_CFFI and not std_requests):
        return scrape_category_selenium(category, timeout=args.timeout, delay=args.delay)
    return scrape_category_http(category, retries=args.retries, timeout=args.timeout, delay=args.delay)


# ── Main Runner ───────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Dermomarket Daily Scraper")
    parser.add_argument("--date", default=str(date.today()), help="Target date YYYY-MM-DD (default: today)")
    parser.add_argument("--force", "--overwrite", dest="overwrite", action="store_true", help="Overwrite existing CSV")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS, help=f"Worker threads (default: {DEFAULT_WORKERS})")
    parser.add_argument("--delay", type=float, default=DEFAULT_DELAY, help=f"Per-page delay in seconds (default: {DEFAULT_DELAY})")
    parser.add_argument("--retries", type=int, default=DEFAULT_RETRIES, help=f"Max retries per page (default: {DEFAULT_RETRIES})")
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT, help=f"Request timeout in seconds (default: {DEFAULT_TIMEOUT})")
    parser.add_argument("--selenium", action="store_true", help="Force headless Chrome instead of direct HTTP")
    args = parser.parse_args()

    csv_path = OUT_DIR / f"dermomarket_{args.date}.csv"

    if csv_path.exists() and not args.overwrite:
        logger.error(
            f"⛔ STOPPED: '{csv_path}' already exists!\n"
            f"   Pass --overwrite or --force to recollect and update."
        )
        sys.exit(0)

    mode = "Selenium (Headless Chrome)" if args.selenium else ("HTTP (curl_cffi TLS)" if USE_CURL_CFFI else "HTTP (requests)")
    t_start = time.time()

    logger.info("=" * 60)
    logger.info(f"  Dermomarket Daily Scraper — Target Date: {args.date}")
    logger.info(f"  Engine: {mode} | Categories: {len(CATEGORIES)} | Workers: {args.workers}")
    logger.info(f"  Output CSV: {csv_path}")
    logger.info("=" * 60)

    all_products = []
    global_seen = set()

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        future_to_cat = {
            executor.submit(worker, cat, args): cat
            for cat in CATEGORIES
        }
        for future in as_completed(future_to_cat):
            cat = future_to_cat[future]
            try:
                cat_products = future.result()
                new_count = 0
                for p in cat_products:
                    name = p["product_name"]
                    if name not in global_seen:
                        global_seen.add(name)
                        all_products.append(p)
                        new_count += 1

                logger.info(
                    f"  📊 [{cat['name']:<22}] Merged +{new_count:>4} items "
                    f"(Grand Total: {len(all_products):>5})"
                )
            except Exception as exc:
                logger.error(f"  ❌ [{cat['name']}] Error: {exc}", exc_info=True)

    all_products.sort(key=lambda p: p["product_name"])

    fieldnames = ["product_name", "price"]
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_products)

    duration = time.time() - t_start
    logger.info("=" * 60)
    logger.info(f"  COMPLETED in {duration:.1f}s ({duration/60:.2f} mins)")
    logger.info(f"  Total Valid Products Collected: {len(all_products)}")
    logger.info(f"  Saved to: {csv_path}")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
