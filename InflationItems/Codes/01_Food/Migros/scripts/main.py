"""
Migros Türkiye Product Scraper - Main Entry Point and Orchestration Layer
===========================================================================

This module serves as the primary interface for the Migros product scraping system,
providing CLI functionality and coordinating all scraping operations through
a modular architecture.

Core Responsibilities
----------------------
- Command-line argument parsing and validation
- Category discovery coordination via category_fetcher module
- Product extraction using ThreadPoolExecutor
- Incremental data persistence (the day's CSV is rewritten after each category)
- Cross-category product deduplication
- CSV export with standardized formatting

Execution Pipeline
-----------------
1. Category Discovery: Probes Migros REST API for the food sections' sub-categories
2. Processing: Dispatches categories to worker threads (one by default) with independent sessions
3. Incremental Persistence: Rewrites the day's CSV after each successful category
4. Retry: Failed categories are retried once, one at a time, after a pause
5. Export Generation: Final 4-column CSV (coicop_food), duplicates dropped
6. Report: Lists missing categories and exits with code 1 when any remain

There is no checkpoint or resume: an interrupted or incomplete run is started
again from the beginning.

Threading Model
---------------
- ThreadPoolExecutor manages concurrent category processing
- Each worker maintains an independent requests.Session object
- No session sharing across threads prevents race conditions
- Configurable worker count allows performance tuning

Output Management
-----------------
All file paths are resolved relative to the config.py location, ensuring
consistent operation regardless of execution directory:

- CSV Export: UTF-8 with BOM formatting for Excel compatibility

CLI Interface
-------------
The module provides comprehensive command-line options including:
- Category listing and selective scraping
- Output format selection (CSV)
- Performance tuning (workers, delays, limits)
- Debug mode with verbose logging

Usage Examples
--------------
```bash
# List all available categories
python main.py --list-categories

# Scrape single category with CSV output
python main.py --category 2

# Full food catalog extraction (one worker by default)
python main.py

# Rate-limited scraping with custom delay
python main.py --delay 1.0

# Testing with page limits
python main.py --category 2 --limit 2

  # Enable verbose / debug-level logging
  python main.py -v
"""

import argparse
import logging
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from tqdm import tqdm

import config

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))  # Codes/01_Food
import coicop_food  # noqa: E402

from category_fetcher import fetch_categories
from product_fetcher import fetch_products_for_category

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

# ── Thread-safety lock ───────────────────────────────────────────────────────
_csv_lock = threading.Lock()


# ── Output helper ────────────────────────────────────────────────────────────

def _write_csv(products: list[dict]) -> int:
    """Write the day's CSV from every product scraped so far in this run.

    Called after each successful category so that data is on disk even if the
    process is interrupted mid-run; the file is rewritten from scratch each
    time, so no other file is needed.  The format is the shared 4-column one
    (coicop_food); write_csv also drops repeated product names and rows
    without a price.

    Args
    ----
    products : list[dict]
        All product records of this run (``product_name``, ``price``,
        ``category``).  Nothing is written when the list is empty.

    Returns
    -------
    int
        Number of rows written.
    """
    if not products:
        return 0
    with _csv_lock:
        _, count = coicop_food.write_csv(
            "Migros",
            [(p["product_name"], p["price"], p["category"]) for p in products],
            prefix="migros",
            path=config.CSV_OUTPUT_FILE,
        )
    return count


def _previous_row_count() -> "tuple[str, int] | None":
    """Return (file name, row count) of the latest daily CSV before today, if any."""
    if not os.path.isdir(config.OUTPUT_DIR):
        return None
    today = os.path.basename(config.CSV_OUTPUT_FILE)
    pattern = re.compile(r"migros_\d{4}-\d{2}-\d{2}\.csv")
    earlier = sorted(
        name for name in os.listdir(config.OUTPUT_DIR)
        if pattern.fullmatch(name) and name < today
    )
    if not earlier:
        return None
    with open(os.path.join(config.OUTPUT_DIR, earlier[-1]), encoding="utf-8-sig") as f:
        return earlier[-1], max(sum(1 for _ in f) - 1, 0)


# ── Per-worker session factory ───────────────────────────────────────────────────

def _make_session() -> requests.Session:
    """Create a new ``requests.Session`` pre-loaded with the required HTTP headers.

    Each worker thread calls this to obtain its own independent session,
    preventing cross-thread state sharing.

    Returns
    -------
    requests.Session
        A session with ``config.DEFAULT_HEADERS`` already applied.
    """
    session = requests.Session()
    session.headers.update(config.DEFAULT_HEADERS)
    return session


# ── Worker function (runs in a thread) ────────────────────────────────────────────

def _scrape_category_worker(cat: dict, delay: float, page_limit: int) -> list[dict]:
    """Scrape one category in an isolated worker thread.

    Creates a private ``requests.Session`` so it does not share connection
    state with the other workers, then delegates to
    ``fetch_products_for_category``.

    Args
    ----
    cat : dict
        Category dict as returned by ``fetch_categories``.
    delay : float
        Base inter-page sleep in seconds (jitter applied inside the fetcher).
    page_limit : int
        Maximum pages to scrape per category (``0`` = unlimited).

    Returns
    -------
    list[dict]
        Normalised product records for all pages of ``cat``.
    """
    session = _make_session()
    return fetch_products_for_category(
        category=cat,
        session=session,
        delay=delay,
        page_limit=page_limit,
    )


# ── Core scraping logic ──────────────────────────────────────────────────────


def _scrape_categories(
    categories: list[dict],
    args: argparse.Namespace,
    products: list[dict],
    workers: int,
    desc: str,
) -> list[dict]:
    """Scrape ``categories`` into ``products`` and return the ones that failed.

    A category counts as done (added to ``products`` and written to the CSV)
    only when its scrape finished without error and returned products; a
    category that raised, or came back empty although Migros listed products
    for it, is returned so it can be retried and reported.
    """
    failed: list[dict] = []

    futures = {}
    with ThreadPoolExecutor(max_workers=workers) as executor:
        for cat in categories:
            future = executor.submit(_scrape_category_worker, cat, args.delay, args.limit)
            futures[future] = cat

        with tqdm(total=len(futures), unit="category", desc=desc) as pbar:
            for future in as_completed(futures):
                cat = futures[future]
                pbar.set_postfix_str(cat["name"])
                try:
                    cat_products = future.result()
                except Exception as exc:
                    logger.error("Category '%s' failed: %s", cat["name"], exc)
                    failed.append(cat)
                    pbar.update(1)
                    continue

                if not cat_products and cat.get("product_count"):
                    logger.error(
                        "Category '%s' returned no products although Migros lists %d.",
                        cat["name"], cat["product_count"],
                    )
                    failed.append(cat)
                    pbar.update(1)
                    continue

                # Save immediately after each category — no data lost on interruption
                products.extend(cat_products)
                _write_csv(products)

                logger.info(
                    "Category '%s': +%d products (total so far: %d)",
                    cat["name"], len(cat_products), len(products),
                )
                pbar.update(1)

    return failed


def run_scraper(args: argparse.Namespace) -> None:
    """Execute the full scraping pipeline according to parsed CLI arguments.

    Steps
    -----
    1. Fetch the food category list (single-threaded bootstrap).
    2. Optionally filter to a single ``--category`` ID.
    3. Scrape the categories; rewrite the day's CSV after every successful
       category.
    4. Retry the failed categories once, one at a time, after a pause.
    5. Report what is missing.  Exits with code 1 when any category is
       still missing, so schedulers see the failure.

    Args
    ----
    args : argparse.Namespace
        Parsed command-line arguments as produced by ``_build_parser().parse_args()``.
        Expected attributes: ``category``, ``workers``, ``delay``, ``limit``.
    """
    # 1. Fetch categories (single-threaded bootstrap)
    logger.info("Fetching category list...")
    bootstrap_session = _make_session()
    categories, failed_sections = fetch_categories(session=bootstrap_session)

    if not categories:
        logger.error("No categories found. Exiting.")
        sys.exit(1)

    # 2. Filter to a single category if requested
    if args.category:
        categories = [c for c in categories if c["id"] == args.category]
        failed_sections = []
        if not categories:
            logger.error(
                "Category ID '%s' not found. "
                "Use --list-categories to see available IDs.",
                args.category,
            )
            sys.exit(1)

    logger.info(
        "Scraping %d categor%s with %d worker(s)...",
        len(categories),
        "y" if len(categories) == 1 else "ies",
        args.workers,
    )
    # 3. Main pass
    products: list[dict] = []
    failed = _scrape_categories(categories, args, products, args.workers, "Categories")

    # 4. One more, slower pass over the failures
    if failed:
        logger.warning(
            "%d categor%s failed. Waiting %ds before retrying them one at a time...",
            len(failed), "y" if len(failed) == 1 else "ies", config.FAILED_RETRY_PAUSE,
        )
        time.sleep(config.FAILED_RETRY_PAUSE)
        failed = _scrape_categories(failed, args, products, 1, "Retrying")

    # 5. Final file and report
    final_count = _write_csv(products)
    if final_count:
        logger.info("Output → %s (%d unique products)", config.CSV_OUTPUT_FILE, final_count)
    else:
        logger.error("No products scraped; %s was not written.", config.CSV_OUTPUT_FILE)

    previous = _previous_row_count()
    if previous and not args.category and not args.limit:
        name, count = previous
        if final_count < count * config.MIN_ROW_RATIO:
            logger.warning(
                "Only %d rows today vs %d in %s; the scrape may be incomplete.",
                final_count, count, name,
            )

    missing = [s["name"] + " (section)" for s in failed_sections] + [c["name"] for c in failed]
    if missing:
        logger.error(
            "ERROR: %d categor%s missing: %s",
            len(missing), "y is" if len(missing) == 1 else "ies are", ", ".join(missing),
        )
        logger.error("Run the scraper again from the beginning.")
        sys.exit(1)
    if not final_count:
        sys.exit(1)

    logger.info("Done! Total unique products: %d", final_count)


# ── CLI ──────────────────────────────────────────────────────────────────────

def _build_parser() -> argparse.ArgumentParser:
    """Construct and return the CLI argument parser.

    Returns
    -------
    argparse.ArgumentParser
        Configured parser with arguments: ``--list-categories``, ``--category``,
        ``--workers``, ``--delay``, ``--limit``, ``-v``.
    """
    parser = argparse.ArgumentParser(
        prog="migros-scraper",
        description="Scrape all product data from Migros Türkiye (migros.com.tr) and output to CSV.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--list-categories",
        action="store_true",
        help="Print all available categories and exit.",
    )
    parser.add_argument(
        "--category",
        metavar="ID",
        default=None,
        help="Scrape only this category ID (e.g. '2'). Omit to scrape all categories.",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=config.DEFAULT_WORKERS,
        metavar="N",
        help=f"Number of parallel category workers (default: {config.DEFAULT_WORKERS}).",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=config.REQUEST_DELAY,
        metavar="SECONDS",
        help=f"Delay between page requests per worker in seconds (default: {config.REQUEST_DELAY}).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        metavar="PAGES",
        help="Maximum pages to scrape per category (0 = unlimited, useful for testing).",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable debug-level logging.",
    )
    return parser


def main() -> None:
    """Parse CLI arguments and run the appropriate action.

    Enables debug logging when ``-v`` / ``--verbose`` is passed, then either
    prints the category list (``--list-categories``) or delegates to
    ``run_scraper()`` for a full scrape.
    """
    parser = _build_parser()
    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    if args.list_categories:
        session = _make_session()
        categories, failed_sections = fetch_categories(session=session)

        print(f"\n{'ID':<12} {'Section':<20} {'Name'}")
        print("-" * 60)
        for cat in categories:
            print(f"{cat['id']:<12} {cat['parent_name'] or '':<20} {cat['name']}")
        print(f"\nTotal: {len(categories)} categories")
        if failed_sections:
            print("Failed sections: " + ", ".join(s["name"] for s in failed_sections))
            sys.exit(1)
        return

    run_scraper(args)


if __name__ == "__main__":
    main()
