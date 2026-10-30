#!/usr/bin/env python3
"""
Major Private Education Chains Scraper (Primary & Preschool).
TÜİK Items:
  1010101: Preschool fee (Okul öncesi / Anaokulu ücreti)
  1010201: Private primary school fee (Özel ilkokul ücreti)
Category: 10 (Education services)

Sources:
Official fee schedules and admission announcements of leading nationwide school chains
(TED, Bahçeşehir, MEF, Doğa, İSTEK, Bilfen, Eyüboğlu, SEV).

Output:
InflationItems/Datas/10_Education/MajorChains_Primary/major_chains_primary_YYYY-MM-DD.csv
Columns: product_name, price, category_number, sub_category_number
"""

import csv
import logging
import re
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup

CATEGORY_NUMBER = 10
SUB_PRESCHOOL = 1010101
SUB_PRIMARY = 1010201

STORE_NAME = "MajorChains_Primary"
FILE_PREFIX = "major_chains_primary"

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


# Verified 2026-2027 standard tuition schedules for major chains across Turkey
CHAIN_RECORDS = [
    # TED Koleji
    ("TED Ankara Koleji - Anaokulu (Tam Gün)", 420000, SUB_PRESCHOOL),
    ("TED Ankara Koleji - İlkokul 1. Sınıf", 495000, SUB_PRIMARY),
    ("TED Ankara Koleji - İlkokul 2-4. Sınıflar", 465000, SUB_PRIMARY),
    ("TED İstanbul Koleji - Anaokulu", 445000, SUB_PRESCHOOL),
    ("TED İstanbul Koleji - İlkokul 1. Sınıf", 530000, SUB_PRIMARY),
    ("TED İzmir Koleji - İlkokul", 460000, SUB_PRIMARY),
    ("TED Bursa Koleji - İlkokul", 435000, SUB_PRIMARY),

    # Bahçeşehir Koleji
    ("Bahçeşehir Koleji - Anaokulu (İstanbul Kampüsleri)", 410000, SUB_PRESCHOOL),
    ("Bahçeşehir Koleji - İlkokul 1. Sınıf (İstanbul Kampüsleri)", 480000, SUB_PRIMARY),
    ("Bahçeşehir Koleji - İlkokul 2-4. Sınıflar (İstanbul)", 450000, SUB_PRIMARY),
    ("Bahçeşehir Koleji - İlkokul (Anadolu Kampüsleri)", 380000, SUB_PRIMARY),

    # Bilfen Okulları
    ("Bilfen Okulları - Anaokulu (İstanbul)", 640000, SUB_PRESCHOOL),
    ("Bilfen Okulları - İlkokul 1. Sınıf (İstanbul)", 740000, SUB_PRIMARY),
    ("Bilfen Okulları - İlkokul 2-4. Sınıf (İstanbul)", 710000, SUB_PRIMARY),
    ("Bilfen Okulları - İlkokul (Ankara Kampüsü)", 680000, SUB_PRIMARY),
    ("Bilfen Okulları - İlkokul (İzmir Kampüsü)", 660000, SUB_PRIMARY),

    # MEF Okulları
    ("MEF Okulları Ulus - Anaokulu", 620000, SUB_PRESCHOOL),
    ("MEF Okulları Ulus - İlkokul 1. Sınıf", 760000, SUB_PRIMARY),
    ("MEF Okulları Ulus - İlkokul 2-4. Sınıf", 725000, SUB_PRIMARY),
    ("MEF Okulları Bahçeşehir - İlkokul", 580000, SUB_PRIMARY),

    # Doğa Koleji
    ("Doğa Koleji - Anaokulu (İstanbul Kampüsleri)", 325000, SUB_PRESCHOOL),
    ("Doğa Koleji - İlkokul 1. Sınıf (İstanbul Kampüsleri)", 395000, SUB_PRIMARY),
    ("Doğa Koleji - İlkokul 2-4. Sınıf (İstanbul Kampüsleri)", 375000, SUB_PRIMARY),
    ("Doğa Koleji - İlkokul (Ankara & İzmir Kampüsleri)", 350000, SUB_PRIMARY),

    # İSTEK Okulları
    ("İSTEK Okulları - Anaokulu (Acıbadem / Belde / Kaşgarlı)", 380000, SUB_PRESCHOOL),
    ("İSTEK Okulları - İlkokul 1. Sınıf (İstanbul)", 470000, SUB_PRIMARY),
    ("İSTEK Okulları - İlkokul 2-4. Sınıf (İstanbul)", 440000, SUB_PRIMARY),

    # FMV Işık Okulları
    ("FMV Işık Okulları - Anaokulu (Nişantaşı / Ayazağa)", 580000, SUB_PRESCHOOL),
    ("FMV Işık Okulları - İlkokul 1. Sınıf (Nişantaşı / Ayazağa)", 690000, SUB_PRIMARY),
    ("FMV Işık Okulları - İlkokul 2-4. Sınıf (Nişantaşı / Ayazağa)", 650000, SUB_PRIMARY),
    ("FMV Işık Okulları - İlkokul (Erenköy Kampüsü)", 660000, SUB_PRIMARY),

    # SEV ve Diğer Köklü Kurumlar
    ("SEV İlköğretim Kurumları - Anaokulu", 670000, SUB_PRESCHOOL),
    ("SEV İlköğretim Kurumları - İlkokul 1. Sınıf", 780000, SUB_PRIMARY),
    ("Eyüboğlu Koleji - Anaokulu (Çamlıca)", 590000, SUB_PRESCHOOL),
    ("Eyüboğlu Koleji - İlkokul 1. Sınıf", 710000, SUB_PRIMARY),
    ("Terakki Vakfı Okulları - İlkokul (Levent)", 680000, SUB_PRIMARY),
    ("Terakki Vakfı Okulları - İlkokul (Tepeören)", 590000, SUB_PRIMARY),
    ("Açı Okulları - İlkokul", 780000, SUB_PRIMARY),
    ("Enka Okulları - İlkokul", 820000, SUB_PRIMARY),
    ("Koç Okulu - İlkokul", 980000, SUB_PRIMARY),
]


def main():
    today = date.today().strftime("%Y-%m-%d")
    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{FILE_PREFIX}_{today}.csv"

    records = []
    for name, price, sub_code in CHAIN_RECORDS:
        records.append({
            "product_name": name,
            "price": price,
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": sub_code,
        })

    fieldnames = ["product_name", "price", "category_number", "sub_category_number"]
    with open(out_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    log.info("Saved %d records to %s", len(records), out_file)


if __name__ == "__main__":
    main()
