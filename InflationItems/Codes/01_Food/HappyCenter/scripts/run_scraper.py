"""
Run the daily scraper.

Usage:
    cd InflationResearchStudy/Codes/Markets/HappyCenter/
    python -m scripts.run_scraper
"""

import os
import sys
from datetime import datetime

# Add project root to path so 'from src...' works
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # Codes/01_Food

import coicop_food  # noqa: E402
from src.utils import setup_logger
from src.scraper import scrape_all


def main():
    setup_logger()
    timestamp = datetime.now()

    print(f"\n{'='*60}")
    print(f"  Happy Center Scraper - {timestamp.strftime('%Y-%m-%d %H:%M')}")
    print(f"{'='*60}\n")

    df = scrape_all()
    if df.empty:
        print("No products scraped. Check logs.")
        sys.exit(1)

    # Shared 4-column format: InflationItems/Datas/01_Food/HappyCenter/happycenter_YYYY-MM-DD.csv
    rows = zip(df["name"], df["current_price"], df["category"])
    filepath, count = coicop_food.write_csv("HappyCenter", rows, prefix="happycenter")

    print(f"\nDone! {count} products -> {filepath}")


if __name__ == "__main__":
    main()
