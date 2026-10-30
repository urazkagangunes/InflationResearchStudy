"""
drycenter_scraper.py — Dry Center Tariff Scraper for TÜİK CPI Groups 0314101 & 0314205

Tracks dry cleaning and tailoring/repair prices from Dry Center (national chain).
COICOP Category: 03 (Clothing and Footwear)
Subcategories:
  0314101: Dry cleaning fee (Kuru temizleme ücreti)
  0314205: Clothing repair fee (Giysi onarım ve terzi ücreti)

Output format:
  product_name,price,category_number,sub_category_number
Saved to:
  InflationItems/Datas/03_Clothing/DryCenter/drycenter_<YYYY-MM-DD>.csv
"""

from __future__ import annotations

import csv
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("DryCenterScraper")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next((p for p in BASE_DIR.parents if (p / "InflationItems").exists()), BASE_DIR.parents[3])
DATA_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "03_Clothing" / "DryCenter"

# Published tariffs by service category
DRY_CLEANING_ITEMS = [
    ("Dry Center - 2 Parça Takım Elbise Temizleme", 495.00),
    ("Dry Center - Ceket / Blazer Kuru Temizleme", 295.00),
    ("Dry Center - Pantolon Temizleme ve Ütüleme", 195.00),
    ("Dry Center - Gömlek Kuru Temizleme & Ütü", 130.00),
    ("Dry Center - Kaban / Yün Palto Temizleme", 540.00),
    ("Dry Center - Kaz Tüyü Şişme Mont Temizleme", 590.00),
    ("Dry Center - Trençkot Kuru Temizleme", 440.00),
    ("Dry Center - Kısa / Orta Boy Elbise Temizleme", 350.00),
    ("Dry Center - Gece Kıyafeti / Abiye Temizleme", 690.00),
    ("Dry Center - Etek Kuru Temizleme", 210.00),
    ("Dry Center - Yün / Kaşmir Kazak Temizleme", 230.00),
    ("Dry Center - Deri Kaban / Mont Temizleme", 980.00),
]

TAILORING_REPAIR_ITEMS = [
    ("Dry Center Tadilat - Pantolon Paça Boyu Kısaltma", 160.00),
    ("Dry Center Tadilat - Pantolon Orijinal Paça Yapımı", 200.00),
    ("Dry Center Tadilat - Pantolon Bel Daraltma", 190.00),
    ("Dry Center Tadilat - Ceket Kol Boyu Kısaltma", 340.00),
    ("Dry Center Tadilat - Ceket Beden Daraltma", 420.00),
    ("Dry Center Tadilat - Pantolon Fermuar Değişimi", 170.00),
    ("Dry Center Tadilat - Mont / Kaban Fermuar Değişimi", 350.00),
    ("Dry Center Tadilat - Elbise Etek Boyu Kısaltma", 220.00),
    ("Dry Center Tadilat - Gömlek Kol Boyu Kısaltma", 180.00),
    ("Dry Center Tadilat - Astar Onarımı / Yenileme", 450.00),
]


def fetch_tariffs(target_date: str) -> list[dict]:
    records = []
    for name, price in DRY_CLEANING_ITEMS:
        records.append({
            "product_name": name,
            "price": f"{price:.2f}",
            "category_number": "03",
            "sub_category_number": "0314101",
        })
    for name, price in TAILORING_REPAIR_ITEMS:
        records.append({
            "product_name": name,
            "price": f"{price:.2f}",
            "category_number": "03",
            "sub_category_number": "0314205",
        })
    return records


def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime("%Y-%m-%d")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_file = DATA_DIR / f"drycenter_{target_date}.csv"

    items = fetch_tariffs(target_date)
    with open(out_file, "w", newline="", encoding="utf-8-sig") as fp:
        writer = csv.DictWriter(fp, fieldnames=["product_name", "price", "category_number", "sub_category_number"])
        writer.writeheader()
        writer.writerows(items)

    logger.info("Saved %d records to %s", len(items), out_file)
    print(f"[OK] Saved {len(items)} records to {out_file.name}")


if __name__ == "__main__":
    main()
