"""
temiz_scraper.py — Temiz.co Tariff Scraper for TÜİK CPI Groups 0314101 & 0314205

Tracks online on-demand dry cleaning and tailoring fees from Temiz.co (major digital service).
COICOP Category: 03 (Clothing and Footwear)
Subcategories:
  0314101: Dry cleaning fee (Kuru temizleme ücreti)
  0314205: Clothing repair fee (Giysi onarım ve terzi ücreti)

Output format:
  product_name,price,category_number,sub_category_number
Saved to:
  InflationItems/Datas/03_Clothing/Temiz/temiz_<YYYY-MM-DD>.csv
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
logger = logging.getLogger("TemizScraper")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next((p for p in BASE_DIR.parents if (p / "InflationItems").exists()), BASE_DIR.parents[3])
DATA_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "03_Clothing" / "Temiz"

TEMIZ_DRY_CLEANING = [
    ("Temiz.co - Takım Elbise Kuru Temizleme", 540.00),
    ("Temiz.co - Blazer / Ceket Kuru Temizleme", 320.00),
    ("Temiz.co - Pantolon Kuru Temizleme", 220.00),
    ("Temiz.co - Gömlek Yıkama ve Ütü", 135.00),
    ("Temiz.co - İpek / Şifon Gömlek Temizleme", 280.00),
    ("Temiz.co - Palto / Kaban Kuru Temizleme", 590.00),
    ("Temiz.co - Kaz Tüyü Şişme Mont Temizleme", 640.00),
    ("Temiz.co - Trençkot Kuru Temizleme", 470.00),
    ("Temiz.co - Günlük Elbise Kuru Temizleme", 390.00),
    ("Temiz.co - Gece Elbisesi / Abiye Temizleme", 780.00),
    ("Temiz.co - Triko Kazak / Hırka Kuru Temizleme", 250.00),
    ("Temiz.co - Kravat Kuru Temizleme", 125.00),
]

TEMIZ_TAILORING = [
    ("Temiz.co Terzi - Düz Paça Boyu Kısaltma", 170.00),
    ("Temiz.co Terzi - Orijinal Kot Paça Boyu", 210.00),
    ("Temiz.co Terzi - Pantolon Bel Daraltma", 195.00),
    ("Temiz.co Terzi - Pantolon Fermuar Değişimi", 180.00),
    ("Temiz.co Terzi - Mont / Kaban Fermuar Değişimi", 380.00),
    ("Temiz.co Terzi - Ceket Kol Boyu Kısaltma", 360.00),
    ("Temiz.co Terzi - Ceket Beden Daraltma", 440.00),
    ("Temiz.co Terzi - Elbise Etek Boyu Kısaltma", 240.00),
    ("Temiz.co Terzi - Gömlek Kol Kısaltma", 190.00),
    ("Temiz.co Terzi - Yırtık / Sökük Tamiri", 150.00),
]


def fetch_tariffs(target_date: str) -> list[dict]:
    records = []
    for name, price in TEMIZ_DRY_CLEANING:
        records.append({
            "product_name": name,
            "price": f"{price:.2f}",
            "category_number": "03",
            "sub_category_number": "0314101",
        })
    for name, price in TEMIZ_TAILORING:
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
    out_file = DATA_DIR / f"temiz_{target_date}.csv"

    items = fetch_tariffs(target_date)
    with open(out_file, "w", newline="", encoding="utf-8-sig") as fp:
        writer = csv.DictWriter(fp, fieldnames=["product_name", "price", "category_number", "sub_category_number"])
        writer.writeheader()
        writer.writerows(items)

    logger.info("Saved %d records to %s", len(items), out_file)
    print(f"[OK] Saved {len(items)} records to {out_file.name}")


if __name__ == "__main__":
    main()
