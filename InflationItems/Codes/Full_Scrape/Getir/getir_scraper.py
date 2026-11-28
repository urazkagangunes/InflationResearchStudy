"""Getir multi-category daily price scraper.

Fetches Getir categories and products from Getir's client API gateway
(https://getirx-client-api-gateway.getirapi.com), maps each item to TÜİK
COICOP 2026 categories, and writes per-category daily CSVs under
InflationItems/Datas/<Category>/Getir/getir_YYYY-MM-DD.csv.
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

import requests

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from coicop_mapper import CoicopMapper, norm_tr  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parents[3]
DATAS_ROOT = REPO_ROOT / "InflationItems" / "Datas"
API_BASE = "https://getirx-client-api-gateway.getirapi.com"
FIELDS = ["product_name", "price", "category_number", "sub_category_number"]

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
    "language": "tr",
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("getir")


@dataclass(frozen=True)
class CategoryTarget:
    cat_id: str
    slug: str
    name: str


@dataclass(frozen=True)
class ScrapedProduct:
    product_name: str
    price: str
    category_number: int
    sub_category_number: str


def normalize_price(raw_value: object) -> str | None:
    """Normalize numeric or Turkish string price to 'XX.XX'."""
    if raw_value is None or isinstance(raw_value, bool):
        return None
    if isinstance(raw_value, (int, float, Decimal)):
        try:
            dec = Decimal(str(raw_value))
        except InvalidOperation:
            return None
    else:
        text = str(raw_value).strip().replace("TL", "").strip()
        if "," in text:
            text = text.replace(".", "").replace(",", ".")
        try:
            dec = Decimal(text)
        except InvalidOperation:
            return None
    if not dec.is_finite() or dec <= 0:
        return None
    return f"{dec:.2f}"


def _build_session(proxy: str | None = None) -> requests.Session:
    session = requests.Session()
    session.headers.update(DEFAULT_HEADERS)
    if proxy:
        session.proxies.update({"http": proxy, "https": proxy})
    return session


def _fetch_json_with_retries(
    session: requests.Session,
    url: str,
    params: dict[str, str],
    max_retries: int = 3,
) -> dict:
    last_exc: Exception | None = None
    for attempt in range(max_retries):
        try:
            resp = session.get(url, params=params, timeout=25)
            if resp.status_code == 200:
                return resp.json()
            if resp.status_code in (403, 405, 429, 500, 502, 503):
                last_exc = RuntimeError(f"HTTP {resp.status_code} for {url}")
                time.sleep(1.5 * (attempt + 1) + random.uniform(0.2, 0.6))
                continue
            resp.raise_for_status()
        except (requests.RequestException, ValueError) as exc:
            last_exc = exc
            time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"Failed to fetch {url}: {last_exc}")


def fetch_categories(
    session: requests.Session,
    limit: int | None = None,
) -> list[CategoryTarget]:
    """Discover Getir categories via Getir API."""
    payload = _fetch_json_with_retries(
        session,
        f"{API_BASE}/categories",
        params={"countryCode": "TR"},
    )
    raw_cats = payload.get("data", {}).get("categories", [])
    targets: list[CategoryTarget] = []
    for cat in raw_cats:
        cat_id = (cat.get("id") or "").strip()
        slug = (cat.get("slug") or cat.get("name") or cat_id).strip()
        name = (cat.get("name") or slug).strip()
        if not cat_id:
            continue
        targets.append(CategoryTarget(cat_id=cat_id, slug=slug, name=name))
        if limit and len(targets) >= limit:
            break
    return targets


def parse_category_api_payload(
    payload: dict,
    category: CategoryTarget,
    mapper: CoicopMapper,
) -> list[ScrapedProduct]:
    """Extract products from /category/products API JSON response."""
    cat_obj = payload.get("data", {}).get("category", {})
    cat_slug = (cat_obj.get("slug") or category.slug or "").strip()
    subcats = cat_obj.get("subCategories", [])

    results: list[ScrapedProduct] = []
    for subcat in subcats:
        sub_name = (subcat.get("name") or "").strip()
        for prod in subcat.get("products") or []:
            raw_name = re.sub(r"\s+", " ", (prod.get("name") or "")).strip()
            if not raw_name:
                continue
            short_desc = re.sub(r"\s+", " ", (prod.get("shortDescription") or "")).strip()
            if short_desc and short_desc.lower() not in raw_name.lower():
                full_name = f"{raw_name} ({short_desc})"
            else:
                full_name = raw_name

            price = (
                normalize_price(prod.get("discountedPrice"))
                or normalize_price(prod.get("price"))
                or normalize_price(prod.get("priceText"))
            )
            if not price:
                continue

            cat_num, sub_cat_num = mapper.map_product(
                category_slug=cat_slug,
                sub_category_name=sub_name,
                product_name=full_name,
            )
            results.append(
                ScrapedProduct(
                    product_name=full_name,
                    price=price,
                    category_number=cat_num,
                    sub_category_number=sub_cat_num,
                )
            )
    return results


def scrape_category(
    category: CategoryTarget,
    mapper: CoicopMapper,
    proxy: str | None = None,
) -> list[ScrapedProduct]:
    """Fetch and parse a single Getir category via API."""
    session = _build_session(proxy=proxy)
    payload = _fetch_json_with_retries(
        session,
        f"{API_BASE}/category/products",
        params={"countryCode": "TR", "categoryId": category.cat_id},
    )
    return parse_category_api_payload(payload, category, mapper)


def write_split_csvs(
    products: list[ScrapedProduct],
    mapper: CoicopMapper,
    run_date: str,
    datas_root: Path = DATAS_ROOT,
) -> dict[str, tuple[Path, int]]:
    """Write per-COICOP-category CSV files atomically."""
    grouped: dict[str, dict[str, ScrapedProduct]] = {}
    for item in products:
        folder = mapper.folder_for_division(item.category_number)
        bucket = grouped.setdefault(folder, {})
        key = norm_tr(item.product_name)
        if key not in bucket:
            bucket[key] = item

    written: dict[str, tuple[Path, int]] = {}
    for folder, deduped in sorted(grouped.items()):
        out_dir = datas_root / folder / "Getir"
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / f"getir_{run_date}.csv"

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


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Getir multi-category daily price scraper")
    parser.add_argument(
        "--limit-categories",
        type=int,
        default=None,
        help="Maximum number of Getir categories to scrape",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Concurrent category worker threads (default: 4)",
    )
    parser.add_argument(
        "--date",
        default=date.today().isoformat(),
        help="Output file date YYYY-MM-DD (default: today)",
    )
    parser.add_argument(
        "--proxy",
        default=None,
        help="Optional HTTP/HTTPS proxy URL (e.g. http://user:pass@host:port)",
    )
    return parser


def main() -> int:
    args = build_arg_parser().parse_args()
    mapper = CoicopMapper()
    session = _build_session(proxy=args.proxy)

    log.info("Fetching Getir categories from API...")
    categories = fetch_categories(session, limit=args.limit_categories)
    log.info("Discovered %d categories to scrape.", len(categories))

    all_products: list[ScrapedProduct] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {
            pool.submit(scrape_category, cat, mapper, args.proxy): cat
            for cat in categories
        }
        for idx, fut in enumerate(as_completed(futures), start=1):
            cat = futures[fut]
            try:
                items = fut.result()
                all_products.extend(items)
                log.info("[%d/%d] %s -> %d items", idx, len(categories), cat.slug, len(items))
            except Exception as exc:
                log.warning("[%d/%d] Category %s failed: %s", idx, len(categories), cat.slug, exc)

    if not all_products:
        log.error("No products scraped; skipping CSV export.")
        return 1

    written = write_split_csvs(all_products, mapper, run_date=args.date)
    total_rows = sum(count for _, count in written.values())
    log.info("Wrote %d deduplicated products across %d COICOP category folders:", total_rows, len(written))
    for folder, (path, count) in sorted(written.items()):
        log.info("  %s -> %s (%d rows)", folder, path.relative_to(REPO_ROOT), count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
