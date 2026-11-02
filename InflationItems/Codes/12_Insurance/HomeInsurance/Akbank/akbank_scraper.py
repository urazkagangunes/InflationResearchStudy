import csv
import re
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup


URL = "https://www.akbank.com/sigorta-emeklilik/sigortalar/konut-sigortalari/esya-plus-sigortasi"

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1213001"
PROVIDER = "Akbank"
EXPECTED_ROW_COUNT = 1


def clean_text(text):
    """Remove zero-width spaces and normalize whitespace."""
    if not text:
        return ""
    text = re.sub(r"[\u200b\u200c\u200d\ufeff\xa0]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_tl_number(number_str):
    """Convert Turkish number string into Decimal."""
    cleaned = clean_text(number_str).replace(".", "").replace(",", ".")
    return Decimal(cleaned)


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

    response = requests.get(
        URL,
        headers={"User-Agent": USER_AGENT},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    full_text = clean_text(soup.get_text(" ", strip=True))

    # Extract annual premium: "Eşya Plus Sigortası'nı yıllık 4.950 TL'ye"
    premium_match = re.search(
        r"Eşya Plus Sigortası['’]?nı\s+yıllık\s+([0-9][0-9.,]*)\s*TL",
        full_text,
        re.IGNORECASE,
    )
    if not premium_match:
        raise RuntimeError("Annual premium not found on Akbank Eşya Plus page.")

    # Extract coverage limit: "500.000 TL limite kadar"
    limit_match = re.search(
        r"([0-9][0-9.,]*)\s*TL\s+limite\s+kadar",
        full_text,
        re.IGNORECASE,
    )
    if not limit_match:
        raise RuntimeError("Coverage limit not found on Akbank Eşya Plus page.")

    fee = parse_tl_number(premium_match.group(1))
    coverage_limit = parse_tl_number(limit_match.group(1))

    if fee <= 0 or coverage_limit <= 0:
        raise RuntimeError("Extracted non-positive fee or coverage limit.")

    results = [
        {
            "product_name": (
                f"Akbank Esya Plus Konut Sigortasi {int(coverage_limit)} TL "
                "Teminat Yillik Prim"
            ),
            "price": f"{fee:.2f}",
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
            "provider": PROVIDER,
            "package_name": "Esya Plus Sigortasi",
            "coverage_limit_tl": f"{coverage_limit:.2f}",
            "source_url": URL,
            "source_update_date": "",
            "collection_date": collection_date,
        }
    ]

    if len(results) != EXPECTED_ROW_COUNT:
        raise RuntimeError(
            f"Expected {EXPECTED_ROW_COUNT} row, but extracted {len(results)}."
        )

    project_root = next(
        parent for parent in Path(__file__).resolve().parents
        if parent.name == "InflationItems"
    )

    output_dir = (
        project_root
        / "Datas"
        / "12_Insurance"
        / "HomeInsurance"
        / "Akbank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"akbank_home_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} Akbank home insurance profile.")
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in akbank_scraper (HomeInsurance): {exc}", file=sys.stderr)
        sys.exit(1)
