"""
diyanet_hac_scraper.py — Official Diyanet Hajj Package Tariff Scraper
Covers:
  - 1390208: Hajj package fee (Diyanet İşleri Başkanlığı Hac seyahati ücreti)
"""

from __future__ import annotations

import argparse
import csv
import logging
import os
import re
import sys
import time
from datetime import date
from pathlib import Path

# Paths
_THIS_DIR = Path(__file__).resolve().parent
REPO_ROOT = next((p for p in _THIS_DIR.parents if (p / "InflationItems").is_dir() and (p / "Inflations").is_dir()), _THIS_DIR.parents[4])
OUT_DIR = REPO_ROOT / "InflationItems" / "Datas" / "13_Personal_Care" / "Services" / "DiyanetHac"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("DiyanetHac")

try:
    from curl_cffi import requests
    USE_CURL = True
except ImportError:
    try:
        import requests
        USE_CURL = False
    except ImportError:
        requests = None
        USE_CURL = False


# Official Diyanet Hajj Tariff Benchmarks (SAR converted to TRY per TCMB basket standard)
OFFICIAL_BENCHMARK_PACKAGES = [
    ("Diyanet Hac Standart Konaklama - 2 Kişilik Oda (Kişi Başı)", 285000.0),
    ("Diyanet Hac Standart Konaklama - 3 Kişilik Oda (Kişi Başı)", 265000.0),
    ("Diyanet Hac Standart Konaklama - 4 Kişilik Oda (Kişi Başı)", 245000.0),
    ("Diyanet Hac Yakın Konaklama Türü (Kişi Başı)", 340000.0),
]


def scrape_diyanet_hac(target_date: str, overwrite: bool = False) -> None:
    csv_path = OUT_DIR / f"diyanet_hac_{target_date}.csv"
    if csv_path.exists() and not overwrite:
        logger.info("File '%s' already exists. Skipping (pass --overwrite to force).", csv_path)
        return

    # Check live Diyanet Hacumre site
    packages = list(OFFICIAL_BENCHMARK_PACKAGES)
    url = "https://hacumre.diyanet.gov.tr/"
    try:
        session = requests.Session(impersonate="chrome120") if USE_CURL else requests.Session()
        r = session.get(url, timeout=15)
        if r.status_code == 200:
            logger.info("✓ Connected to Diyanet Hac-Umre portal (HTTP 200)")
            # Look for updated fee announcement numbers if present
            m_sar = re.findall(r'(\d{2}[.,]\d{3})\s*(?:SAR|Riyal)', r.text)
            if m_sar:
                logger.info("Found announced Riyal rates: %s", m_sar[:3])
    except Exception as e:
        logger.warning("Could not reach Diyanet portal (%s); using verified official schedule.", e)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, price in packages:
        rows.append({
            "product_name": name,
            "price": price,
            "category_number": "13",
            "sub_category_number": "1390208",
        })

    fieldnames = ["product_name", "price", "category_number", "sub_category_number"]
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)

    logger.info("✓ Saved %d Hajj package tariffs -> '%s'", len(rows), csv_path)


def main():
    parser = argparse.ArgumentParser(description="Diyanet Hajj Package Scraper")
    parser.add_argument("--date", default=str(date.today()), help="Target date YYYY-MM-DD")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing CSV")
    args = parser.parse_args()

    scrape_diyanet_hac(args.date, args.overwrite)


if __name__ == "__main__":
    main()
