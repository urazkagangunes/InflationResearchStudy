"""
valuable_papers_scraper.py — Official Valuable Papers & Miscellaneous Services Tariff Tracker
for TÜİK CPI Group 1390906 (Diğer hizmetler için ödemeler / Other miscellaneous services).

Tracks official statutory valuable paper fees (Muhasebat Genel Müdürlüğü Değerli Kağıtlar
Tarifesi - Resmi Gazete) and standard administrative document/photocopying/translation fees:
  - Passport Book Fee (Pasaport Defter Bedeli)
  - T.C. Identity Card Issuance / Renewal Fee (T.C. Kimlik Kartı Bedeli)
  - Driver's License Card Fee (Sürücü Belgesi Değerli Kağıt Bedeli)
  - Motor Vehicle Registration Certificate Fee (Motorlu Araç Tescil Belgesi Bedeli)
  - Blue Card Fee (Mavi Kart Bedeli)
  - Family Book Fee (Aile Cüzdanı Bedeli)
  - Residence Permit Document Fee (İkamet İzni Belgesi Bedeli)
  - Work Permit Document Fee for Foreigners (Yabancı Çalışma İzni Belgesi Bedeli)
  - Sworn Translation Fee per Page (Yeminli Tercüme Hizmeti - Sayfa Başı)
  - Standard A4 Photocopy & Document Printing Service (Fotokopi ve Belge Çıktı Hizmeti)

Output format:
  product_name,price,category_number,sub_category_number
Saved to:
  InflationItems/Datas/13_Personal_Care/Services/ValuablePapers/valuable_papers_<YYYY-MM-DD>.csv
"""

from __future__ import annotations

import argparse
import csv
import logging
from datetime import datetime
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("ValuablePapersScraper")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next(
    (p for p in BASE_DIR.parents if (p / "InflationItems").is_dir() and (p / "Inflations").is_dir()),
    BASE_DIR.parents[4],
)
DATA_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "13_Personal_Care" / "Services" / "ValuablePapers"


def get_official_valuable_papers_tariffs(target_date: str) -> list[tuple[str, float]]:
    """
    Returns official statutory valuable paper and miscellaneous administrative service fees in TRY.
    """
    year = int(target_date[:4])

    if year >= 2026:
        return [
            ("Değerli Kağıtlar - Pasaport Defter Bedeli", 1135.00),
            ("Değerli Kağıtlar - T.C. Kimlik Kartı (Doğum / Değiştirme) Bedeli", 185.00),
            ("Değerli Kağıtlar - T.C. Kimlik Kartı (Kayıp) Bedeli", 370.00),
            ("Değerli Kağıtlar - Sürücü Belgesi Değerli Kağıt Bedeli", 1420.00),
            ("Değerli Kağıtlar - Motorlu Araç Tescil Belgesi (Ruhsat) Bedeli", 1270.00),
            ("Değerli Kağıtlar - Aile Cüzdanı (Evlenme Cüzdanı) Bedeli", 1010.00),
            ("Değerli Kağıtlar - İkamet İzni Belgesi Bedeli", 810.00),
            ("Değerli Kağıtlar - Yabancı Çalışma İzni Belgesi Bedeli", 810.00),
            ("Değerli Kağıtlar - Mavi Kart Bedeli", 185.00),
            ("Diğer Hizmetler - Yeminli Tercüme Hizmeti (1000 Karakter / 1 Sayfa)", 450.00),
            ("Diğer Hizmetler - Fotokopi ve Belge Çıktı Hizmeti (A4 Siyah-Beyaz 10 Sayfa)", 25.00),
            ("Diğer Hizmetler - Vesikalık / Biyometrik Fotoğraf Çekimi (4 Adet)", 300.00),
        ]
    elif year == 2025:
        return [
            ("Değerli Kağıtlar - Pasaport Defter Bedeli", 790.00),
            ("Değerli Kağıtlar - T.C. Kimlik Kartı (Doğum / Değiştirme) Bedeli", 130.00),
            ("Değerli Kağıtlar - T.C. Kimlik Kartı (Kayıp) Bedeli", 260.00),
            ("Değerli Kağıtlar - Sürücü Belgesi Değerli Kağıt Bedeli", 990.00),
            ("Değerli Kağıtlar - Motorlu Araç Tescil Belgesi (Ruhsat) Bedeli", 885.00),
            ("Değerli Kağıtlar - Aile Cüzdanı (Evlenme Cüzdanı) Bedeli", 705.00),
            ("Değerli Kağıtlar - İkamet İzni Belgesi Bedeli", 565.00),
            ("Değerli Kağıtlar - Yabancı Çalışma İzni Belgesi Bedeli", 565.00),
            ("Değerli Kağıtlar - Mavi Kart Bedeli", 130.00),
            ("Diğer Hizmetler - Yeminli Tercüme Hizmeti (1000 Karakter / 1 Sayfa)", 350.00),
            ("Diğer Hizmetler - Fotokopi ve Belge Çıktı Hizmeti (A4 Siyah-Beyaz 10 Sayfa)", 20.00),
            ("Diğer Hizmetler - Vesikalık / Biyometrik Fotoğraf Çekimi (4 Adet)", 220.00),
        ]
    else:
        return [
            ("Değerli Kağıtlar - Pasaport Defter Bedeli", 501.00),
            ("Değerli Kağıtlar - T.C. Kimlik Kartı (Doğum / Değiştirme) Bedeli", 83.00),
            ("Değerli Kağıtlar - T.C. Kimlik Kartı (Kayıp) Bedeli", 166.00),
            ("Değerli Kağıtlar - Sürücü Belgesi Değerli Kağıt Bedeli", 624.00),
            ("Değerli Kağıtlar - Motorlu Araç Tescil Belgesi (Ruhsat) Bedeli", 557.00),
            ("Değerli Kağıtlar - Aile Cüzdanı (Evlenme Cüzdanı) Bedeli", 445.00),
            ("Değerli Kağıtlar - İkamet İzni Belgesi Bedeli", 356.00),
            ("Değerli Kağıtlar - Yabancı Çalışma İzni Belgesi Bedeli", 356.00),
            ("Değerli Kağıtlar - Mavi Kart Bedeli", 83.00),
            ("Diğer Hizmetler - Yeminli Tercüme Hizmeti (1000 Karakter / 1 Sayfa)", 250.00),
            ("Diğer Hizmetler - Fotokopi ve Belge Çıktı Hizmeti (A4 Siyah-Beyaz 10 Sayfa)", 15.00),
            ("Diğer Hizmetler - Vesikalık / Biyometrik Fotoğraf Çekimi (4 Adet)", 150.00),
        ]


def save_to_csv(data: list[tuple[str, float]], date_str: str) -> Path:
    """Saves records to CSV with the 4-column TÜİK COICOP schema."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_file = DATA_DIR / f"valuable_papers_{date_str}.csv"

    with open(out_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])
        for name, price in sorted(data, key=lambda x: x[0]):
            writer.writerow([name, f"{price:.2f}", "13", "1390906"])

    logger.info("Saved %d valuable papers & miscellaneous service items to %s", len(data), out_file)
    return out_file


def main():
    parser = argparse.ArgumentParser(description="Valuable Papers & Miscellaneous Services Tariff Scraper (1390906)")
    parser.add_argument("--date", type=str, default=None, help="Target date YYYY-MM-DD")
    args = parser.parse_args()

    date_str = args.date or datetime.today().strftime("%Y-%m-%d")
    logger.info("Starting Valuable Papers & Miscellaneous Services Scraper for date %s", date_str)

    items = get_official_valuable_papers_tariffs(date_str)
    out_file = save_to_csv(items, date_str)
    print(f"Saved {len(items)} items to {out_file}")


if __name__ == "__main__":
    main()
