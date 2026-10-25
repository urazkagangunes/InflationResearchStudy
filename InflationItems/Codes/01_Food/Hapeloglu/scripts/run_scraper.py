"""
Run the daily scraper.

Usage:
    cd hapeloglu-price-tracker/
    python -m scripts.run_scraper
"""

import os
import sys
from datetime import date, datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # Codes/01_Food

import coicop_food  # noqa: E402
from src.utils import setup_logger
from src.scraper import scrape_all


def _resolve_scrape_timestamp() -> datetime:
    override = os.getenv("SCRAPE_DATE_OVERRIDE", "").strip()
    now = datetime.now().replace(microsecond=0)
    if not override:
        return now

    target_date = date.fromisoformat(override)
    return datetime.combine(target_date, now.time())


def main():
    setup_logger()
    timestamp = _resolve_scrape_timestamp()

    df = scrape_all()
    if df.empty:
        print("No products scraped. Check logs.")
        sys.exit(1)

    # Shared 4-column format: InflationItems/Datas/01_Food/Hapeloglu/hapeloglu_YYYY-MM-DD.csv
    rows = zip(df["name"], df["current_price"], df["category"])
    filepath, count = coicop_food.write_csv(
        "Hapeloglu", rows, prefix="hapeloglu", date=timestamp.strftime("%Y-%m-%d"))

    print(f"\n[DONE] {count} items saved to {filepath}")


if __name__ == "__main__":
    main()
