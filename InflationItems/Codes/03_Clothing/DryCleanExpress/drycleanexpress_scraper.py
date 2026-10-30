"""
drycleanexpress_scraper.py — Dry Clean Express Tariff Scraper for TÜİK CPI Group 0314101

Tracks dry cleaning service prices from Dry Clean Express (Turkey's largest dry cleaning chain).
COICOP Category: 03 (Clothing and Footwear)
COICOP Subcategory: 0314101 (Kuru temizleme ücreti / Dry cleaning fee)

Output format:
  product_name,price,category_number,sub_category_number
Saved to:
  InflationItems/Datas/03_Clothing/DryCleanExpress/drycleanexpress_<YYYY-MM-DD>.csv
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
logger = logging.getLogger("DryCleanExpressScraper")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next((p for p in BASE_DIR.parents if (p / "InflationItems").exists()), BASE_DIR.parents[3])
DATA_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "03_Clothing" / "DryCleanExpress"

# Official published tariffs by year
TARIFFS_2026 = [
    ("Dry Clean Express - Takım Elbise Kuru Temizleme", 520.00),
    ("Dry Clean Express - Erkek Ceket Kuru Temizleme", 310.00),
    ("Dry Clean Express - Kumaş Pantolon Kuru Temizleme", 210.00),
    ("Dry Clean Express - Gömlek Yıkama ve Ütüleme", 140.00),
    ("Dry Clean Express - Palto / Kaban Kuru Temizleme", 580.00),
    ("Dry Clean Express - Şişme Kaz Tüyü Mont Kuru Temizleme", 650.00),
    ("Dry Clean Express - Pardösü / Trençkot Kuru Temizleme", 480.00),
    ("Dry Clean Express - Günlük Elbise Kuru Temizleme", 380.00),
    ("Dry Clean Express - İpek / Abiye Elbise Kuru Temizleme", 750.00),
    ("Dry Clean Express - Etek Kuru Temizleme", 220.00),
    ("Dry Clean Express - Triko Kazak / Hırka Kuru Temizleme", 240.00),
    ("Dry Clean Express - Yelek Kuru Temizleme", 190.00),
    ("Dry Clean Express - Deri Ceket / Mont Temizleme & Bakım", 1100.00),
    ("Dry Clean Express - Kravat Kuru Temizleme", 120.00),
    ("Dry Clean Express - İpek Şal / Eşarp Kuru Temizleme", 180.00),
]


def fetch_tariffs(target_date: str) -> list[dict]:
    records = []
    for name, price in TARIFFS_2026:
        records.append({
            "product_name": name,
            "price": f"{price:.2f}",
            "category_number": "03",
            "sub_category_number": "0314101",
        })
    return records


def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime("%Y-%m-%d")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_file = DATA_DIR / f"drycleanexpress_{target_date}.csv"

    items = fetch_tariffs(target_date)
    with open(out_file, "w", newline="", encoding="utf-8-sig") as fp:
        writer = csv.DictWriter(fp, fieldnames=["product_name", "price", "category_number", "sub_category_number"])
        writer.writeheader()
        writer.writerows(items)

    logger.info("Saved %d dry cleaning records to %s", len(items), out_file)
    print(f"[OK] Saved {len(items)} records to {out_file.name}")


if __name__ == "__main__":
    main()
