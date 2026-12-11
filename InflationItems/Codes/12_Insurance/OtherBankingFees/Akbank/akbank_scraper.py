
import csv
import re
from datetime import date
from decimal import Decimal
from pathlib import Path

import requests
from bs4 import BeautifulSoup


URL = "https://www.akbank.com/urun-ve-hizmet-ucretleri"

# Section name -> table numbers (starting from 0).
TARGET_TABLES = {
    "Para Çekme Ücreti": [0, 1],
    "Kart ve Hizmet Ücretleri": [0, 1, 4, 5],
    "Kiralık Kasa Ücretleri": [0],
    "Başka Kuruluş ATMsinden Yapılan İşlem Ücreti": [0, 1, 2],
}

# These charges belong to the MoneyTransferFees subsection.
TRANSFER_KEYWORDS = [
    "eft",
    "havale",
    "para transferi",
    "hesaba para gönderme",
]


def parse_amount(value):
    """Parse a Turkish-formatted amount without losing decimals."""
    value = value.replace("\xa0", " ").strip()

    if not value:
        return None, None

    match = re.fullmatch(
        r"([\d.,]+)\s*(TL|TRY|USD|EUR|%|₺)?",
        value,
        flags=re.IGNORECASE,
    )

    if not match:
        return None, None

    number, unit = match.groups()

    # Turkish formatting: 1.234,50 -> 1234.50
    if "," in number:
        number = number.replace(".", "").replace(",", ".")
    elif number.count(".") > 1:
        number = number.replace(".", "")
    elif re.fullmatch(r"\d{1,3}\.\d{3}", number):
        number = number.replace(".", "")

    amount = Decimal(number)

    if unit == "%":
        return amount, "PERCENT"

    if unit:
        return amount, unit.upper()

    return amount, None


def get_section(soup, section_name):
    heading = next(
        (
            h for h in soup.find_all("h2")
            if h.get_text(" ", strip=True) == section_name
        ),
        None,
    )

    if heading is None:
        raise RuntimeError(f"Missing section: {section_name}")

    section = heading.find_parent("div", class_="accordion__item")

    if section is None:
        raise RuntimeError(f"Missing container: {section_name}")

    return section


def extract_table(table, section_name, results):
    for row in table.find_all("tr"):
        cells = [
            cell.get_text(" ", strip=True)
            for cell in row.find_all(["th", "td"])
        ]

        if len(cells) != 7 or cells[0] == "Masraf":
            continue

        name, min_text, min_rate_text, max_text, max_rate_text, notes, updated = cells

        normalized_name = " ".join(name.lower().split())

        # Avoid duplicating money transfer fees.
        if any(word in normalized_name for word in TRANSFER_KEYWORDS):
            continue

        # Avoid annual credit card membership fees.
        if "kart üyelik" in normalized_name or "yıllık kart" in normalized_name:
            continue

        min_amount, min_currency = parse_amount(min_text)
        max_amount, max_currency = parse_amount(max_text)
        min_rate, min_rate_unit = parse_amount(min_rate_text)
        max_rate, max_rate_unit = parse_amount(max_rate_text)

        if all(
            value is None
            for value in (min_amount, max_amount, min_rate, max_rate)
        ):
            continue

        # Rates must be percentages when present.
        if min_rate is not None and min_rate_unit != "PERCENT":
            continue

        if max_rate is not None and max_rate_unit != "PERCENT":
            continue

        if (
            min_currency is not None
            and max_currency is not None
            and min_currency != max_currency
        ):
            continue

        currency = min_currency or max_currency

        # Akbank specifies the currency in the description for this fee.
        if name == "Ortak ATM Para Yatırma" and not currency:
            currency = "TL"
            min_currency = "TL" if min_amount is not None else None
            max_currency = "TL" if max_amount is not None else None

        if min_amount is not None and max_amount is not None:
            if min_amount == max_amount and min_rate is None and max_rate is None:
                fee_type = "Fixed"
            elif min_rate is not None or max_rate is not None:
                fee_type = "Combined or Variable"
            else:
                fee_type = "Range"
        elif min_rate is not None or max_rate is not None:
            fee_type = "Combined or Percentage"
        elif max_amount is not None:
            fee_type = "Maximum"
        else:
            fee_type = "Minimum"

        # The index needs one TL price per row: the fixed/minimum TL amount,
        # otherwise the TL cap. Percentage-only or foreign-currency fees have
        # no TL price and are left out.
        tl_units = {"TL", "TRY", "₺"}
        if min_amount is not None and min_currency in tl_units:
            price = min_amount
        elif max_amount is not None and max_currency in tl_units:
            price = max_amount
        else:
            continue

        results.append({
            "product_name": f"Akbank {name}",
            "price": str(price),
            "category_number": "12",
            "sub_category_number": "1222001",
            "bank": "Akbank",
            "fee_name": name,
            "category": section_name,
            "fee_type": fee_type,
            "minimum_amount": str(min_amount) if min_amount is not None else "",
            "minimum_amount_currency": min_currency or "",
            "minimum_percentage": str(min_rate) if min_rate is not None else "",
            "maximum_amount": str(max_amount) if max_amount is not None else "",
            "maximum_amount_currency": max_currency or "",
            "maximum_percentage": str(max_rate) if max_rate is not None else "",
            "currency": currency or "",
            "notes": notes,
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

    for section_name, table_indexes in TARGET_TABLES.items():
        section = get_section(soup, section_name)
        tables = section.find_all("table")

        for index in table_indexes:
            if index >= len(tables):
                raise RuntimeError(
                    f"Missing table {index + 1} in {section_name}"
                )

            extract_table(tables[index], section_name, results)

    if not results:
        raise RuntimeError("No Akbank other banking fees found.")

    # Detect duplicate fee names within the same section.
    keys = [(item["category"], item["fee_name"]) for item in results]

    if len(keys) != len(set(keys)):
        raise RuntimeError("Duplicate banking fee records detected.")

    project_root = next(
        parent
        for parent in Path(__file__).resolve().parents
        if parent.name == "InflationItems"
    )

    output_dir = (
        project_root
        / "Datas"
        / "12_Insurance"
        / "OtherBankingFees"
        / "Akbank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = (
        output_dir
        / f"akbank_other_banking_fees_{date.today().isoformat()}.csv"
    )

    with output_file.open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys()),
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} other banking fees.")
    print(f"CSV saved to: {output_file}")

    for item in results:
        print(
            f"{item['fee_name']} | "
            f"Min: {item['minimum_amount']} {item['minimum_amount_currency']} | "
            f"Min rate: {item['minimum_percentage']}% | "
            f"Max: {item['maximum_amount']} {item['maximum_amount_currency']} | "
            f"Max rate: {item['maximum_percentage']}%"
        )


if __name__ == "__main__":
    scrape()
