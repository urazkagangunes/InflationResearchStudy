import csv
import re
import sys
import time
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup


URL_4_4LUK = (
    "https://www.akbank.com/sigorta-emeklilik/sigortalar/"
    "saglik-sigortalari/4-4luk-saglik-paketi"
)
URL_AMELIYAT = (
    "https://www.akbank.com/sigorta-emeklilik/sigortalar/"
    "saglik-sigortalari/ameliyat-destek-sigortasi"
)
URL_HAYATA_DEVAM = (
    "https://www.akbank.com/sigorta-emeklilik/sigortalar/"
    "saglik-sigortalari/hayata-devam-sigortasi"
)

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1212098"
PROVIDER = "Akbank"
EXPECTED_ROW_COUNT = 6


def clean_text(text):
    """Remove zero-width spaces and normalize whitespace."""
    if not text:
        return ""
    text = re.sub(r"[\u200b\u200c\u200d\ufeff\xa0]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_tl(value):
    """Convert Turkish lira text into an accurate Decimal amount."""
    value = clean_text(value)
    match = re.search(r"([0-9][0-9.,]*)\s*(?:TL|₺)", value, re.IGNORECASE)
    if not match:
        return None
    number = match.group(1).replace(".", "").replace(",", ".")
    return Decimal(number)


def fetch_soup(url):
    """Fetch a page with realistic User-Agent and return BeautifulSoup object."""
    response = requests.get(
        url,
        headers={"User-Agent": USER_AGENT},
        timeout=30,
    )
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def extract_4_4luk(collection_date):
    soup = fetch_soup(URL_4_4LUK)
    full_text = clean_text(soup.get_text(" ", strip=True))

    match = re.search(
        r"yıllık\s+toplam\s+([0-9][0-9.,]*)\s*TL",
        full_text,
        re.IGNORECASE,
    )
    if not match:
        raise RuntimeError("Annual premium not found on Akbank 4-4'lük Sağlık Paketi page.")

    fee = parse_tl(match.group(1) + " TL")
    if fee is None or fee <= 0:
        raise RuntimeError("Invalid price for Akbank 4-4'lük Sağlık Paketi.")

    return {
        "product_name": "Akbank 4-4luk Saglik Paketi 18-50 Yas Yillik Prim",
        "price": f"{fee:.2f}",
        "category_number": CATEGORY_NUMBER,
        "sub_category_number": SUB_CATEGORY_NUMBER,
        "provider": PROVIDER,
        "package_name": "4-4luk Saglik Paketi",
        "age_band": "18-50",
        "coverage_limit_tl": "",
        "source_url": URL_4_4LUK,
        "source_update_date": "",
        "collection_date": collection_date,
    }


def extract_ameliyat_destek(collection_date):
    soup = fetch_soup(URL_AMELIYAT)
    full_text = clean_text(soup.get_text(" ", strip=True))

    fee_match = re.search(
        r"Ameliyat Destek Sigortası['’]?nın.*?yıllık\s+([0-9][0-9.,]*)\s*TL",
        full_text,
        re.IGNORECASE,
    )
    limit_match = re.search(
        r"([1-9][0-9.,]*)\s*TL\s+tazminat\s+ödemesi",
        full_text,
        re.IGNORECASE,
    )
    if not fee_match or not limit_match:
        raise RuntimeError(
            "Premium or coverage limit not found on Akbank Ameliyat Destek page."
        )

    fee = parse_tl(fee_match.group(1) + " TL")
    limit_val = parse_tl(limit_match.group(1) + " TL")
    if fee is None or fee <= 0 or limit_val is None:
        raise RuntimeError("Invalid price or limit on Akbank Ameliyat Destek page.")

    return {
        "product_name": (
            "Akbank Ameliyat Destek Sigortasi 18-60 Yas "
            f"{int(limit_val)} TL Teminat Yillik Prim"
        ),
        "price": f"{fee:.2f}",
        "category_number": CATEGORY_NUMBER,
        "sub_category_number": SUB_CATEGORY_NUMBER,
        "provider": PROVIDER,
        "package_name": "Ameliyat Destek Sigortasi",
        "age_band": "18-60",
        "coverage_limit_tl": f"{limit_val:.2f}",
        "source_url": URL_AMELIYAT,
        "source_update_date": "",
        "collection_date": collection_date,
    }


def extract_hayata_devam(collection_date):
    soup = fetch_soup(URL_HAYATA_DEVAM)
    tables = soup.find_all("table")
    if not tables:
        raise RuntimeError("Premium table not found on Akbank Hayata Devam page.")

    rows = []
    for tr in tables[0].find_all("tr")[1:]:
        cells = [
            clean_text(cell.get_text(" ", strip=True))
            for cell in tr.find_all(["th", "td"])
        ]
        if len(cells) < 2:
            continue
        fee = parse_tl(cells[0])
        limit_val = parse_tl(cells[1])
        if fee is None or limit_val is None:
            continue
        rows.append((fee, limit_val))

    if len(rows) != 4:
        raise RuntimeError(
            f"Expected 4 plans on Akbank Hayata Devam page, found {len(rows)}."
        )

    items = []
    for idx, (fee, limit_val) in enumerate(rows, start=1):
        limit_int = int(limit_val)
        items.append({
            "product_name": (
                f"Akbank Hayata Devam Sigortasi 18-60 Yas "
                f"Plan {idx} {limit_int} TL Teminat Yillik Prim"
            ),
            "price": f"{fee:.2f}",
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
            "provider": PROVIDER,
            "package_name": f"Hayata Devam Sigortasi Plan {idx}",
            "age_band": "18-60",
            "coverage_limit_tl": f"{limit_val:.2f}",
            "source_url": URL_HAYATA_DEVAM,
            "source_update_date": "",
            "collection_date": collection_date,
        })
    return items


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()
    results = []

    results.append(extract_4_4luk(collection_date))
    time.sleep(1.2)

    results.append(extract_ameliyat_destek(collection_date))
    time.sleep(1.2)

    results.extend(extract_hayata_devam(collection_date))

    if len(results) != EXPECTED_ROW_COUNT:
        raise RuntimeError(
            f"Expected {EXPECTED_ROW_COUNT} rows, but extracted {len(results)}."
        )

    project_root = next(
        parent for parent in Path(__file__).resolve().parents
        if parent.name == "InflationItems"
    )

    output_dir = (
        project_root
        / "Datas"
        / "12_Insurance"
        / "HealthInsurance"
        / "Akbank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"akbank_health_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} Akbank health insurance profiles.")
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in akbank_scraper (HealthInsurance): {exc}", file=sys.stderr)
        sys.exit(1)
