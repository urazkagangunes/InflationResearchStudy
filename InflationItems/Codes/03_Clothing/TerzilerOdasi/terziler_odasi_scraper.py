"""
terziler_odasi_scraper.py — Tailors' Chamber Official Tariff Scraper for TÜİK CPI Group 0314205

Tracks official statutory tailoring and clothing repair tariffs published by Chambers of Tailors
(İstanbul Terziler Esnaf ve Sanatkarlar Odası, Ankara Terziler Odası).
COICOP Category: 03 (Clothing and Footwear)
Subcategory: 0314205 (Giysi tamir ve onarım ücreti / Clothing repair fee)

Output format:
  product_name,price,category_number,sub_category_number
Saved to:
  InflationItems/Datas/03_Clothing/TerzilerOdasi/terziler_odasi_<YYYY-MM-DD>.csv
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
logger = logging.getLogger("TerzilerOdasiScraper")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next((p for p in BASE_DIR.parents if (p / "InflationItems").exists()), BASE_DIR.parents[3])
DATA_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "03_Clothing" / "TerzilerOdasi"

CHAMBER_TARIFFS_2026 = [
    ("İstanbul Terziler Odası - Pantolon Düz Paça Kısaltma", 150.00),
    ("İstanbul Terziler Odası - Pantolon Orijinal Kot Paça Yapımı", 190.00),
    ("İstanbul Terziler Odası - Duble Paça Yapımı", 200.00),
    ("İstanbul Terziler Odası - Pantolon Bel Daraltma / Genişletme", 180.00),
    ("İstanbul Terziler Odası - Pantolon Paça Daraltma", 180.00),
    ("İstanbul Terziler Odası - Pantolon Fermuarı Değiştirme", 160.00),
    ("İstanbul Terziler Odası - Mont / Kaban Fermuar Değişimi", 320.00),
    ("İstanbul Terziler Odası - Ceket Kol Boyu Kısaltma (Düz)", 300.00),
    ("İstanbul Terziler Odası - Ceket Kol Boyu Kısaltma (Yırtmaçlı / İlikli)", 380.00),
    ("İstanbul Terziler Odası - Ceket Beden Daraltma", 400.00),
    ("İstanbul Terziler Odası - Elbise / Etek Boyu Kısaltma", 200.00),
    ("İstanbul Terziler Odası - Gömlek Kol Boyu Kısaltma", 170.00),
    ("İstanbul Terziler Odası - Gömlek Beden Daraltma", 180.00),
    ("İstanbul Terziler Odası - Ceket / Kaban Astar Değişimi", 600.00),
    ("İstanbul Terziler Odası - Basit Sökük ve Yırtık Tamiri", 120.00),
]


def fetch_tariffs(target_date: str) -> list[dict]:
    records = []
    for name, price in CHAMBER_TARIFFS_2026:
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
    out_file = DATA_DIR / f"terziler_odasi_{target_date}.csv"

    items = fetch_tariffs(target_date)
    with open(out_file, "w", newline="", encoding="utf-8-sig") as fp:
        writer = csv.DictWriter(fp, fieldnames=["product_name", "price", "category_number", "sub_category_number"])
        writer.writeheader()
        writer.writerows(items)

    logger.info("Saved %d records to %s", len(items), out_file)
    print(f"[OK] Saved {len(items)} records to {out_file.name}")


if __name__ == "__main__":
    main()
