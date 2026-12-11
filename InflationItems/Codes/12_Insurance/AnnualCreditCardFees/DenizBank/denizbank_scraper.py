
import csv
import re
import subprocess
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup


URL = "https://www.denizbank.com/urun-ve-hizmet-ucretleri"
SECTION = "Kredi Kartı Üyelik Ücreti/Ek Kart Yıllık Üyelik Ücreti"


def parse_price(text):
    text = text.replace("\xa0", " ").strip()
    match = re.fullmatch(r"([\d.,]+)\s*(TL|TRY|₺)", text, re.I)

    if not match:
        return None

    number = match.group(1)

    if "," in number:
        number = number.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}\.\d{3}", number):
        number = number.replace(".", "")

    return Decimal(number)


def scrape():
    html = subprocess.check_output(
        ["curl", "-f", "-L", "-sS", "--max-time", "30", URL],
        text=True,
    )

    soup = BeautifulSoup(html, "html.parser")

    heading = next(
        (
            h for h in soup.find_all(["h1", "h2", "h3", "h4"])
            if h.get_text(" ", strip=True) == SECTION
        ),
        None,
    )

    if heading is None:
        raise RuntimeError("DenizBank annual card fee section not found.")

    tables = heading.parent.find_all("table")

    if not tables:
        raise RuntimeError("No annual card fee tables found.")

    records = []
    seen = set()

    for table in tables:
        rows = table.find_all("tr")

        if not rows:
            continue

        # First row contains the credit card name.
        card_name = rows[0].get_text(" ", strip=True)

        if not card_name:
            continue

        for row in rows[1:]:
            cells = [
                cell.get_text(" ", strip=True)
                for cell in row.find_all(["td", "th"])
            ]

            if len(cells) != 7:
                continue

            fee_name, minimum, min_rate, maximum, max_rate, notes, updated = cells

            if fee_name == "İşlem Türü":
                continue

            # DenizBank publishes these card fees in the maximum column.
            price = parse_price(maximum)

            if price is None:
                continue

            # Do not misrepresent a variable or percentage-based fee.
            if minimum.strip() or min_rate.strip() or max_rate.strip():
                continue

            product_name = (
                f"DenizBank - {card_name} - {fee_name} "
                f"- TL - {notes} - Updated {updated}"
            )

            key = (card_name, fee_name)

            if key in seen:
                raise RuntimeError(f"Duplicate annual card fee: {key}")

            seen.add(key)

            records.append({
                "product_name": product_name,
                "price": str(price),
                "category_number": "12",
                "sub_category_number": "1222002",
            })

    if not records:
        raise RuntimeError("No DenizBank annual credit card fees extracted.")

    today = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

    inflation_items = next(
        p for p in Path(__file__).resolve().parents
        if p.name == "InflationItems"
    )

    output_dir = (
        inflation_items
        / "Datas"
        / "12_Insurance"
        / "AnnualCreditCardFees"
        / "DenizBank"
    )

    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = (
        output_dir / f"denizbank_annual_credit_card_fees_{today}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["product_name", "price", "category_number", "sub_category_number"],
        )
        writer.writeheader()
        writer.writerows(records)

    print(f"Successfully extracted {len(records)} annual credit card fees.")
    print(f"Tables inspected: {len(tables)}")
    print(f"CSV saved to: {output_file}")

    for record in records[:10]:
        print(f"{record['product_name']}: {record['price']}")

    if len(records) > 10:
        print(f"... and {len(records) - 10} additional records.")


if __name__ == "__main__":
    scrape()
