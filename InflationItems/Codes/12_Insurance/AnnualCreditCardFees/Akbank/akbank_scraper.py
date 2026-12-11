import csv
import re
from datetime import date
from decimal import Decimal
from pathlib import Path

import requests
from bs4 import BeautifulSoup


URL = "https://www.akbank.com/urun-ve-hizmet-ucretleri"

TARGET_TABLES = {
    "Kredi Kartları": ["Axess Business", "Wings Business", "Axess Kobi"],
    "Kart ve Hizmet Ücretleri": ["Axess Klasik Kart Ücreti", "Wings Black Kart Ücreti"],
}


def parse_tl(value):
    """Convert Turkish lira text into an accurate decimal amount."""
    value = value.replace("\xa0", " ").strip()

    if not re.fullmatch(r"[0-9.,]+\s*TL", value, re.IGNORECASE):
        return None

    number = re.sub(r"\s*TL", "", value, flags=re.IGNORECASE)
    return Decimal(number.replace(".", "").replace(",", "."))


def get_section(soup, heading_name):
    heading = next(
        (
            h for h in soup.find_all("h2")
            if h.get_text(" ", strip=True) == heading_name
        ),
        None,
    )

    if heading is None:
        raise RuntimeError(f"Section not found: {heading_name}")

    section = heading.find_parent("div", class_="accordion__item")

    if section is None:
        raise RuntimeError(f"Section container not found: {heading_name}")

    return section


def extract_table(table, results):
    for row in table.find_all("tr"):
        cells = [
            cell.get_text(" ", strip=True)
            for cell in row.find_all(["th", "td"])
        ]

        if len(cells) != 7 or cells[0] == "Masraf":
            continue

        name, minimum, min_rate, maximum, max_rate, notes, updated = cells

        fee = parse_tl(minimum)

        if fee is None or min_rate.strip() or max_rate.strip():
            continue

        if maximum.strip():
            max_fee = parse_tl(maximum)
            if max_fee is None or max_fee != fee:
                continue

        results.append({
            "product_name": f"Akbank {name} Annual Credit Card Fee",
            "price": str(fee),
            "category_number": "12",
            "sub_category_number": "1222002",
            "currency": "TRY",
            "bank": "Akbank",
            "card_name": name,
            "fee_type": "Annual Credit Card Membership Fee",
            "bank_update_date": updated,
            "collection_date": date.today().isoformat(),
            "source_url": URL,
        })


def scrape():
    response = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    # Business credit card annual fees.
    business = get_section(soup, "Kredi Kartları")
    business_tables = business.find_all("table")

    if not business_tables:
        raise RuntimeError("Business credit card fee table not found.")

    extract_table(business_tables[0], results)

    # Personal Axess and Wings card fees.
    personal = get_section(soup, "Kart ve Hizmet Ücretleri")
    personal_tables = personal.find_all("table")

    if len(personal_tables) < 4:
        raise RuntimeError("Axess or Wings fee tables not found.")

    extract_table(personal_tables[2], results)
    extract_table(personal_tables[3], results)

    if len(results) != 20:
        raise RuntimeError(
            f"Expected 20 annual card fees, but found {len(results)}. "
            "Check whether Akbank changed its fee tables."
        )

    project_root = next(
        parent for parent in Path(__file__).resolve().parents
        if parent.name == "InflationItems"
    )

    output_dir = (
        project_root
        / "Datas"
        / "12_Insurance"
        / "AnnualCreditCardFees"
        / "Akbank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"akbank_annual_credit_card_fees_{date.today().isoformat()}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} annual credit card fees.")
    print(f"CSV saved to: {output_file}")

    for item in results:
        print(f"{item['card_name']}: {item['price']} TL")


if __name__ == "__main__":
    scrape()
