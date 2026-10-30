"""
civil_baby_scraper.py — Civil Baby & Kids Personal Effects Scraper
Covers:
  - 1329129: Baby diapers (Bebek bezi)
  - 1329114: Baby stroller (Bebek arabası)
  - 1329106: School bags & backpacks (Okul / sırt çantası)
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
import time
from datetime import date
from pathlib import Path

# Common imports
_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))
from personal_effects_common import (
    REPO_ROOT,
    classify_personal_effect,
    fetch_json,
    logger,
    make_session,
    parse_price,
    write_standard_csv,
)

BASE_URL = "https://www.civilim.com"
COLLECTIONS = [
    ("bebek-bezi", "1329129"),
    ("bebek-arabasi", "1329114"),
    ("canta", "1329106"),
]

OUT_DIR = REPO_ROOT / "InflationItems" / "Datas" / "13_Personal_Care" / "PersonalEffects" / "CivilBaby"


def scrape_civil_baby(target_date: str, overwrite: bool = False) -> None:
    csv_path = OUT_DIR / f"civil_baby_{target_date}.csv"
    if csv_path.exists() and not overwrite:
        logger.info("File '%s' already exists. Skipping (pass --overwrite to force).", csv_path)
        return

    session = make_session()
    all_rows = []

    for col_slug, default_code in COLLECTIONS:
        page = 1
        col_count = 0
        while page <= 10:  # Safety max pages
            url = f"{BASE_URL}/collections/{col_slug}/products.json?limit=250&page={page}"
            data = fetch_json(session, url, delay=1.2)
            if not data or not isinstance(data, dict):
                break
            products = data.get("products", [])
            if not products:
                break

            for p in products:
                title = p.get("title", "").strip()
                ptype = p.get("product_type", "").strip()
                variants = p.get("variants", [])
                if not title or not variants:
                    continue

                price = parse_price(variants[0].get("price"))
                if not price:
                    continue

                # Classify code
                code = classify_personal_effect(title, ptype) or default_code
                all_rows.append({
                    "product_name": title,
                    "price": price,
                    "category_number": "13",
                    "sub_category_number": code,
                })
                col_count += 1

            page += 1
            time.sleep(1.0)

        logger.info("  [%s] Collected %d items", col_slug, col_count)

    write_standard_csv(csv_path, all_rows)


def main():
    parser = argparse.ArgumentParser(description="Civil Baby Personal Effects Scraper")
    parser.add_argument("--date", default=str(date.today()), help="Target date YYYY-MM-DD")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing CSV")
    args = parser.parse_args()

    scrape_civil_baby(args.date, args.overwrite)


if __name__ == "__main__":
    main()
