"""Pazarama multi-category daily price scraper.

Discovers categories from Pazarama's sitemap, fetches paginated product
listings via HTTP (with Playwright fallback if blocked), maps each item to
TÜİK COICOP categories, and writes per-category daily CSVs under
InflationItems/Datas/<Category>/Pazarama/pazarama_YYYY-MM-DD.csv.
"""

from __future__ import annotations

import argparse
import csv
import logging
import os
import random
import re
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from coicop_mapper import CoicopMapper, norm_tr  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parents[3]
DATAS_ROOT = REPO_ROOT / "InflationItems" / "Datas"
SITEMAP_URL = "https://www.pazarama.com/sitemaps/kategoriler/sitemap_0.xml"
FIELDS = ["product_name", "price", "category_number", "sub_category_number"]

PRICE_RE = re.compile(r"(\d{1,3}(?:\.\d{3})*(?:,\d{2})?|\d+(?:,\d{2})?)\s*TL", re.IGNORECASE)
CAT_CODE_RE = re.compile(r"-k-([kK]\d{2})\d*$")

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("pazarama")


@dataclass(frozen=True)
class CategoryTarget:
    url: str
    slug: str
    prefix: str


@dataclass(frozen=True)
class ScrapedProduct:
    product_code: str
    product_name: str
    price: str
    category_number: int
    sub_category_number: str


def normalize_tr_price(raw_price: str) -> str | None:
    """Convert Turkish price string like '1.599,00' to '1599.00'."""
    cleaned = raw_price.strip().replace(".", "").replace(",", ".")
    try:
        dec = Decimal(cleaned)
    except InvalidOperation:
        return None
    if not dec.is_finite() or dec <= 0:
        return None
    return f"{dec:.2f}"


def parse_products_from_html(
    html_text: str,
    category: CategoryTarget,
    mapper: CoicopMapper,
) -> list[ScrapedProduct]:
    """Extract product cards from a Pazarama category page HTML."""
    soup = BeautifulSoup(html_text, "lxml")
    cards = soup.select("div.product-card")
    results: list[ScrapedProduct] = []

    for card in cards:
        product_code = (card.get("productcode") or "").strip()
        link = card.find("a", href=lambda h: h and "-p-" in h)
        if not link:
            continue
        name = re.sub(r"\s+", " ", (link.get("title") or link.get_text(" ", strip=True))).strip()
        if not name:
            continue

        # Prefer the last TL price in the card (captures "Sepette" discounted price when present).
        prices = PRICE_RE.findall(card.get_text(" ", strip=True))
        if not prices:
            continue
        norm_price = normalize_tr_price(prices[-1])
        if not norm_price:
            continue

        cat_num, sub_cat_num = mapper.map_category_and_product(
            category_slug=category.slug,
            category_prefix=category.prefix,
            product_name=name,
        )
        results.append(
            ScrapedProduct(
                product_code=product_code or norm_tr(name),
                product_name=name,
                price=norm_price,
                category_number=cat_num,
                sub_category_number=sub_cat_num,
            )
        )
    return results


def fetch_categories(
    session: requests.Session,
    prefixes: set[str] | None = None,
    limit: int | None = None,
) -> list[CategoryTarget]:
    """Fetch and parse category URLs from Pazarama's category sitemap."""
    resp: requests.Response | None = None
    for attempt in range(5):
        try:
            resp = session.get(SITEMAP_URL, timeout=30)
            if resp.status_code == 200:
                break
            if resp.status_code in (403, 429, 503):
                wait_s = 5.0 * (attempt + 1) + random.uniform(0.5, 2.0)
                log.warning("Sitemap returned HTTP %d; retrying in %.1fs...", resp.status_code, wait_s)
                time.sleep(wait_s)
                continue
            resp.raise_for_status()
        except requests.RequestException as exc:
            wait_s = 3.0 * (attempt + 1)
            log.warning("Sitemap request failed (%s); retrying in %.1fs...", exc, wait_s)
            time.sleep(wait_s)
    if resp is None or resp.status_code != 200:
        raise RuntimeError(f"Failed to fetch sitemap {SITEMAP_URL}: status={getattr(resp, 'status_code', None)}")
    locs = re.findall(r"<loc>(https://www\.pazarama\.com/[^<]+)</loc>", resp.text)

    targets: list[CategoryTarget] = []
    for url in locs:
        slug = urlparse(url).path.strip("/")
        m = CAT_CODE_RE.search(slug)
        if not m:
            continue
        prefix = m.group(1).upper()
        if prefixes and prefix not in prefixes:
            continue
        targets.append(CategoryTarget(url=url, slug=slug, prefix=prefix))
        if limit and len(targets) >= limit:
            break
    return targets


def _fetch_html_with_retries(
    session: requests.Session,
    url: str,
    max_retries: int = 4,
    delay_range: tuple[float, float] = (0.6, 1.4),
) -> str | None:
    for attempt in range(max_retries):
        try:
            resp = session.get(url, timeout=25)
            if resp.status_code == 200 and "product-card" in resp.text:
                return resp.text
            if resp.status_code == 429:
                wait_s = 15.0 * (attempt + 1) + random.uniform(1.0, 5.0)
                log.warning("HTTP 429 for %s; backing off %.1fs", url, wait_s)
                time.sleep(wait_s)
                continue
            if resp.status_code in (403, 503):
                time.sleep(3.0 * (attempt + 1) + random.uniform(*delay_range))
                continue
            return resp.text if resp.status_code == 200 else None
        except requests.RequestException:
            time.sleep(2.0 * (attempt + 1))
    return None


def _fetch_html_playwright(url: str) -> str | None:
    """Optional Playwright fallback if HTTP requests are blocked by Cloudflare."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        log.warning("Playwright not installed; cannot use browser fallback for %s", url)
        return None

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(user_agent=DEFAULT_HEADERS["User-Agent"])
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_selector("div.product-card", timeout=10000)
            html_text = page.content()
            browser.close()
            return html_text
    except Exception as exc:
        log.warning("Playwright fallback failed for %s: %s", url, exc)
        return None


def scrape_category(
    category: CategoryTarget,
    mapper: CoicopMapper,
    max_pages: int,
    use_playwright_fallback: bool = False,
    delay_range: tuple[float, float] = (2.0, 3.5),
) -> list[ScrapedProduct]:
    """Scrape up to max_pages of a single Pazarama category."""
    session = requests.Session()
    session.headers.update(DEFAULT_HEADERS)

    collected: list[ScrapedProduct] = []
    first_page_codes: set[str] = set()

    for page_num in range(1, max_pages + 1):
        page_url = category.url if page_num == 1 else f"{category.url}?sayfa={page_num}"
        html_text = _fetch_html_with_retries(session, page_url)
        if not html_text and use_playwright_fallback:
            html_text = _fetch_html_playwright(page_url)
        if not html_text:
            break

        items = parse_products_from_html(html_text, category, mapper)
        if not items:
            break

        page_codes = {item.product_code for item in items}
        if page_num == 1:
            first_page_codes = page_codes
        elif page_codes == first_page_codes:
            # Pazarama falls back to page 1 when page_num exceeds the last page.
            break

        collected.extend(items)
        time.sleep(random.uniform(*delay_range))

    return collected


def write_split_csvs(
    products: list[ScrapedProduct],
    mapper: CoicopMapper,
    run_date: str,
    datas_root: Path = DATAS_ROOT,
    output_tag: str = "",
) -> dict[str, tuple[Path, int]]:
    """Write per-COICOP-category CSV files atomically."""
    grouped: dict[str, dict[str, ScrapedProduct]] = {}

    for item in products:
        folder = mapper.folder_for_division(item.category_number)
        bucket = grouped.setdefault(folder, {})
        key = norm_tr(item.product_name)
        if key not in bucket:
            bucket[key] = item

    suffix = f"_{output_tag}" if output_tag else ""
    written: dict[str, tuple[Path, int]] = {}
    for folder, deduped in sorted(grouped.items()):
        out_dir = datas_root / folder / "Pazarama"
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / f"pazarama_{run_date}{suffix}.csv"

        tmp_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                "w",
                encoding="utf-8-sig",
                newline="",
                dir=out_dir,
                delete=False,
            ) as fh:
                tmp_path = Path(fh.name)
                writer = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
                writer.writeheader()
                for row in deduped.values():
                    writer.writerow(
                        {
                            "product_name": row.product_name,
                            "price": row.price,
                            "category_number": row.category_number,
                            "sub_category_number": row.sub_category_number,
                        }
                    )
            os.replace(tmp_path, target)
            written[folder] = (target, len(deduped))
        finally:
            if tmp_path is not None and tmp_path.exists():
                tmp_path.unlink(missing_ok=True)

    return written


def merge_shard_csvs(run_date: str, datas_root: Path = DATAS_ROOT) -> dict[str, tuple[Path, int]]:
    """Merge pazarama_<run_date>_s*.csv shard files into pazarama_<run_date>.csv."""
    merged: dict[str, tuple[Path, int]] = {}
    for pazarama_dir in sorted(datas_root.glob("*/Pazarama")):
        shard_files = sorted(pazarama_dir.glob(f"pazarama_{run_date}_s*.csv"))
        if not shard_files:
            continue
        deduped: dict[str, dict[str, str]] = {}
        for sf in shard_files:
            with open(sf, encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    pname = (row.get("product_name") or "").strip()
                    if not pname:
                        continue
                    key = norm_tr(pname)
                    if key not in deduped:
                        deduped[key] = {
                            "product_name": pname,
                            "price": (row.get("price") or "").strip(),
                            "category_number": (row.get("category_number") or "").strip(),
                            "sub_category_number": (row.get("sub_category_number") or "").strip(),
                        }
        target = pazarama_dir / f"pazarama_{run_date}.csv"
        tmp_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                "w",
                encoding="utf-8-sig",
                newline="",
                dir=pazarama_dir,
                delete=False,
            ) as fh:
                tmp_path = Path(fh.name)
                writer = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
                writer.writeheader()
                writer.writerows(deduped.values())
            os.replace(tmp_path, target)
            for sf in shard_files:
                sf.unlink(missing_ok=True)
            merged[pazarama_dir.parent.name] = (target, len(deduped))
        finally:
            if tmp_path is not None and tmp_path.exists():
                tmp_path.unlink(missing_ok=True)
    return merged


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pazarama multi-category price scraper")
    parser.add_argument(
        "--prefix",
        nargs="*",
        help="Optional Pazarama category prefixes to scrape (e.g. K04 K08 K11)",
    )
    parser.add_argument(
        "--limit-categories",
        type=int,
        default=None,
        help="Maximum number of sitemap categories to scrape",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=2,
        help="Maximum pagination pages per category (default: 2)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Concurrent category worker threads (default: 1)",
    )
    parser.add_argument(
        "--delay-min",
        type=float,
        default=2.0,
        help="Minimum delay in seconds between requests (default: 2.0)",
    )
    parser.add_argument(
        "--delay-max",
        type=float,
        default=3.5,
        help="Maximum delay in seconds between requests (default: 3.5)",
    )
    parser.add_argument(
        "--date",
        default=date.today().isoformat(),
        help="Output file date YYYY-MM-DD (default: today)",
    )
    parser.add_argument(
        "--playwright-fallback",
        action="store_true",
        help="Enable Playwright fallback when HTTP requests fail",
    )
    parser.add_argument(
        "--shard-index",
        type=int,
        default=0,
        help="0-based shard index when splitting across servers (default: 0)",
    )
    parser.add_argument(
        "--shard-count",
        type=int,
        default=1,
        help="Total number of shards (default: 1)",
    )
    parser.add_argument(
        "--output-tag",
        default="",
        help="Optional filename suffix before .csv (e.g. s0 -> pazarama_YYYY-MM-DD_s0.csv)",
    )
    parser.add_argument(
        "--merge-date",
        default=None,
        help="Merge existing pazarama_<DATE>_s*.csv shards into pazarama_<DATE>.csv and exit",
    )
    return parser


def main() -> int:
    args = build_arg_parser().parse_args()
    if args.merge_date:
        merged = merge_shard_csvs(args.merge_date)
        total_rows = sum(count for _, count in merged.values())
        log.info("Merged %d deduplicated products across %d COICOP folders for %s:", total_rows, len(merged), args.merge_date)
        for folder, (path, count) in sorted(merged.items()):
            log.info("  %s -> %s (%d rows)", folder, path.relative_to(REPO_ROOT), count)
        return 0 if merged else 1

    prefixes = {p.upper() for p in args.prefix} if args.prefix else None

    mapper = CoicopMapper()
    session = requests.Session()
    session.headers.update(DEFAULT_HEADERS)

    log.info("Fetching Pazarama category sitemap...")
    categories = fetch_categories(session, prefixes=prefixes, limit=args.limit_categories)
    if args.shard_count > 1:
        categories = [c for i, c in enumerate(categories) if i % args.shard_count == args.shard_index]
        log.info("Shard %d/%d selected %d categories.", args.shard_index + 1, args.shard_count, len(categories))
    else:
        log.info("Discovered %d categories to scrape.", len(categories))

    all_products: list[ScrapedProduct] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {
            pool.submit(
                scrape_category,
                cat,
                mapper,
                args.max_pages,
                args.playwright_fallback,
                (args.delay_min, max(args.delay_min, args.delay_max)),
            ): cat
            for cat in categories
        }
        for idx, fut in enumerate(as_completed(futures), start=1):
            cat = futures[fut]
            try:
                items = fut.result()
                all_products.extend(items)
            except Exception as exc:
                log.warning("Category %s failed: %s", cat.slug, exc)
            if idx % 25 == 0 or idx == len(categories):
                log.info("Progress: %d/%d categories, %d raw rows", idx, len(categories), len(all_products))

    if not all_products:
        log.error("No products scraped; skipping CSV export.")
        return 1

    written = write_split_csvs(all_products, mapper, run_date=args.date, output_tag=args.output_tag)
    total_rows = sum(count for _, count in written.values())
    log.info("Wrote %d deduplicated products across %d COICOP category folders:", total_rows, len(written))
    for folder, (path, count) in sorted(written.items()):
        log.info("  %s -> %s (%d rows)", folder, path.relative_to(REPO_ROOT), count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
