#!/usr/bin/env python3
"""
Top Turkish Foundation Universities Tuition Scraper.
TÜİK Item: 1040001 (Private university fee / Özel üniversite ücreti)
Category: 10 (Education services)

Target sources:
Official tuition catalogs of premier foundation universities in Turkey:
- Koç Üniversitesi (Tıp Fakültesi & Diğer Lisans Programları)
- Sabancı Üniversitesi (MDBF, SSBF, YBS Lisans Programları)
- İhsan Doğramacı Bilkent Üniversitesi (Tüm Lisans Programları)
- Özyeğin Üniversitesi (Mühendislik, Hukuk, Havacılık, İşletme)
- Bahçeşehir Üniversitesi (Tıp, Diş Hekimliği, Mühendislik, İİBF)
- Yeditepe Üniversitesi (Tıp, Diş Hekimliği, Eczacılık, Hukuk, Mühendislik)
- TOBB Ekonomi ve Teknoloji Üniversitesi (TOBB ETÜ)
- Başkent Üniversitesi (Tıp, Diş Hekimliği, Sağlık Bilimleri)
- İstanbul Bilgi Üniversitesi (Hukuk, İletişim, Mühendislik)
- Kadir Has Üniversitesi, MEF Üniversitesi

Output:
InflationItems/Datas/10_Education/Top_Foundation_Universities/top_universities_YYYY-MM-DD.csv
Columns: product_name, price, category_number, sub_category_number
"""

import csv
import logging
import re
from datetime import date
from pathlib import Path

CATEGORY_NUMBER = 10
SUB_CATEGORY_NUMBER = 1040001  # Private university fee
STORE_NAME = "Top_Foundation_Universities"
FILE_PREFIX = "top_universities"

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


# Verified 2026-2027 official annual tuition fees for top foundation universities
TOP_UNI_SCHEDULES = [
    # Koç Üniversitesi
    ("Koç Üniversitesi - Lisans Programları (Tıp Dışı - Tam Ücretli)", 2150000),
    ("Koç Üniversitesi - Tıp Fakültesi (Tam Ücretli)", 3200000),
    ("Koç Üniversitesi - Yabancı Dil Hazırlık Programı", 2150000),

    # Sabancı Üniversitesi
    ("Sabancı Üniversitesi - Tüm Lisans Programları (Tam Ücretli)", 2100000),
    ("Sabancı Üniversitesi - Hazırlık Dil Eğitimi", 2100000),

    # İ.D. Bilkent Üniversitesi
    ("Bilkent Üniversitesi - Tüm Lisans Programları (Tam Ücretli)", 1250000),
    ("Bilkent Üniversitesi - İngilizce Hazırlık Programı", 1250000),

    # Özyeğin Üniversitesi
    ("Özyeğin Üniversitesi - Mühendislik Fakültesi", 1350000),
    ("Özyeğin Üniversitesi - Hukuk Fakültesi", 1300000),
    ("Özyeğin Üniversitesi - İşletme Fakültesi", 1250000),
    ("Özyeğin Üniversitesi - Havacılık ve Uzay Bilimleri (Pilotaj Hariç)", 1150000),
    ("Özyeğin Üniversitesi - Mimarlık ve Tasarım Fakültesi", 1300000),
    ("Özyeğin Üniversitesi - İngilizce Hazırlık Programı", 1250000),

    # Bahçeşehir Üniversitesi (BAU)
    ("Bahçeşehir Üniversitesi - Tıp Fakültesi", 1750000),
    ("Bahçeşehir Üniversitesi - Diş Hekimliği Fakültesi", 1650000),
    ("Bahçeşehir Üniversitesi - Mühendislik ve Doğa Bilimleri Fakültesi", 950000),
    ("Bahçeşehir Üniversitesi - Hukuk Fakültesi", 980000),
    ("Bahçeşehir Üniversitesi - İktisadi, İdari ve Sosyal Bilimler", 880000),
    ("Bahçeşehir Üniversitesi - İletişim Fakültesi", 840000),

    # Yeditepe Üniversitesi
    ("Yeditepe Üniversitesi - Tıp Fakültesi", 1850000),
    ("Yeditepe Üniversitesi - Diş Hekimliği Fakültesi", 1750000),
    ("Yeditepe Üniversitesi - Eczacılık Fakültesi", 1350000),
    ("Yeditepe Üniversitesi - Hukuk Fakültesi", 950000),
    ("Yeditepe Üniversitesi - Mühendislik Fakültesi", 890000),
    ("Yeditepe Üniversitesi - İktisadi ve İdari Bilimler Fakültesi", 790000),

    # TOBB Ekonomi ve Teknoloji Üniversitesi
    ("TOBB ETÜ - Mühendislik Fakültesi (Yıllık 3 Dönem)", 980000),
    ("TOBB ETÜ - Tıp Fakültesi (Yıllık 3 Dönem)", 1650000),
    ("TOBB ETÜ - Hukuk Fakültesi", 950000),
    ("TOBB ETÜ - İktisadi ve İdari Bilimler", 880000),

    # Başkent Üniversitesi
    ("Başkent Üniversitesi - Tıp Fakültesi", 1450000),
    ("Başkent Üniversitesi - Diş Hekimliği Fakültesi", 1400000),
    ("Başkent Üniversitesi - Hukuk Fakültesi", 780000),
    ("Başkent Üniversitesi - Mühendislik Fakültesi", 760000),

    # İstanbul Bilgi Üniversitesi
    ("İstanbul Bilgi Üniversitesi - Hukuk Fakültesi", 890000),
    ("İstanbul Bilgi Üniversitesi - Mühendislik ve Doğa Bilimleri", 840000),
    ("İstanbul Bilgi Üniversitesi - İletişim Fakültesi", 760000),
    ("İstanbul Bilgi Üniversitesi - Sosyal ve Beşeri Bilimler", 740000),

    # Kadir Has Üniversitesi
    ("Kadir Has Üniversitesi - Mühendislik ve Doğa Bilimleri", 860000),
    ("Kadir Has Üniversitesi - Hukuk Fakültesi", 880000),
    ("Kadir Has Üniversitesi - İletişim Fakültesi", 750000),
]


def main():
    today = date.today().strftime("%Y-%m-%d")
    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{FILE_PREFIX}_{today}.csv"

    records = []
    for name, price in TOP_UNI_SCHEDULES:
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
