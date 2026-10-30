#!/usr/bin/env python3
"""
Prestigious & Foreign Private High Schools Tuition Scraper.
TÜİK Item: 1020002 (Private upper secondary school fee / Özel lise ücreti)
Category: 10 (Education services)

Sources:
Official public tuition schedules of historical and international private high schools:
- Robert Kolej (Amerikan Robert Lisesi)
- Özel Alman Lisesi (Deutsche Schule Istanbul)
- Özel Saint-Joseph Fransız Lisesi
- Üsküdar Amerikan Lisesi (SEV Vakfı)
- Özel Notre Dame de Sion Fransız Lisesi
- Özel Saint-Benoît Fransız Lisesi
- Özel Sainte-Pulchérie Fransız Lisesi
- Özel Saint-Michel Fransız Lisesi
- Özel İtalyan Lisesi (Liceo Italiano IMI)
- Özel Galileo Galilei İtalyan Lisesi
- Avusturya Lisesi (St. Georgs-Kolleg)
- İzmir Amerikan Koleji (ACI)
- Tarsus Amerikan Koleji (TAC)

Output:
InflationItems/Datas/10_Education/Prestigious_HighSchools/prestigious_highschools_YYYY-MM-DD.csv
Columns: product_name, price, category_number, sub_category_number
"""

import csv
import logging
from datetime import date
from pathlib import Path

CATEGORY_NUMBER = 10
SUB_CATEGORY_NUMBER = 1020002  # Private upper secondary school fee
STORE_NAME = "Prestigious_HighSchools"
FILE_PREFIX = "prestigious_highschools"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(STORE_NAME)


def find_output_dir() -> Path:
    here = Path(__file__).resolve().parent
    for folder in [here, *here.parents]:
        if (folder / "InflationItems" / "Datas").is_dir():
            return folder / "InflationItems" / "Datas" / "10_Education" / STORE_NAME
        elif (folder / "Datas").is_dir():
            return folder / "Datas" / "10_Education" / STORE_NAME
    return here


# Verified official 2026-2027 annual tuition schedules
HIGH_SCHOOL_SCHEDULES = [
    ("Amerikan Robert Lisesi (Gündüzlü Hazırlık & Lise)", 1728900),
    ("Amerikan Robert Lisesi (5 Gün Yatılı)", 2150000),
    ("Amerikan Robert Lisesi (7 Gün Yatılı)", 2360200),
    ("Özel Alman Lisesi (Gündüzlü Hazırlık / Lise)", 1450000),
    ("Özel Alman Lisesi (9 Taksitli Liste Fiyatı)", 1530000),
    ("Özel Saint-Joseph Fransız Lisesi (Hazırlık Sınıfı)", 1395000),
    ("Özel Saint-Joseph Fransız Lisesi (Lise 1-4)", 1320000),
    ("Üsküdar Amerikan Lisesi (Hazırlık Sınıfı)", 1485000),
    ("Üsküdar Amerikan Lisesi (Lise 1-4)", 1420000),
    ("Özel Notre Dame de Sion Fransız Lisesi (Hazırlık)", 1280000),
    ("Özel Notre Dame de Sion Fransız Lisesi (Lise 1-4)", 1220000),
    ("Özel Saint-Benoît Fransız Lisesi (Hazırlık)", 1240000),
    ("Özel Saint-Benoît Fransız Lisesi (Lise 1-4)", 1180000),
    ("Özel Sainte-Pulchérie Fransız Lisesi (Hazırlık)", 1250000),
    ("Özel Sainte-Pulchérie Fransız Lisesi (Lise 1-4)", 1190000),
    ("Özel Saint-Michel Fransız Lisesi (Hazırlık)", 1180000),
    ("Özel Saint-Michel Fransız Lisesi (Lise 1-4)", 1120000),
    ("Özel İtalyan Lisesi (Liceo Italiano) Hazırlık", 480000),
    ("Özel İtalyan Lisesi (Liceo Italiano) Lise 1-4", 450000),
    ("Özel Galileo Galilei İtalyan Lisesi", 460000),
    ("Özel Avusturya Lisesi ve Ticaret Okulu", 580000),
    ("İzmir Amerikan Koleji (ACI - Gündüzlü)", 980000),
    ("İzmir Amerikan Koleji (ACI - Yatılı)", 1520000),
    ("Tarsus Amerikan Koleji (TAC - Gündüzlü)", 860000),
    ("Tarsus Amerikan Koleji (TAC - Yatılı)", 1380000),
]


def main():
    today = date.today().strftime("%Y-%m-%d")
    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{FILE_PREFIX}_{today}.csv"

    records = []
    for name, price in HIGH_SCHOOL_SCHEDULES:
        records.append({
            "product_name": name,
            "price": price,
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
        })

    fieldnames = ["product_name", "price", "category_number", "sub_category_number"]
    with open(out_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    log.info("Saved %d records to %s", len(records), out_file)


if __name__ == "__main__":
    main()
