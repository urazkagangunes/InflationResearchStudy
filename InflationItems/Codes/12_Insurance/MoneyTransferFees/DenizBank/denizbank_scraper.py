import csv
import re
import subprocess
from datetime import date
from pathlib import Path

from bs4 import BeautifulSoup

URL = "https://www.denizbank.com/urun-ve-hizmet-ucretleri"

TABLES = {
    0: "Havale - Branch",
    1: "Havale - Internet/Mobile/Kiosk",
    2: "Havale - Call Center",
    3: "Havale - ATM",
    4: "Havale - Bulk Payment",
    8: "EFT/FAST - Branch",
    9: "EFT/FAST - Internet/Mobile/Kiosk",
    10: "EFT/FAST - Call Center",
    11: "EFT/FAST - ATM",
    12: "EFT/FAST - Bulk Payment",
}


def extract_fees(description):
    pattern = r"(\d[\d.,]*)\s*TL"
    amounts = re.findall(pattern, description, re.IGNORECASE)

    fees = []

    for amount in amounts:
        amount = amount.replace(".", "") if amount.count(".") == 1 and len(amount.split(".")[-1]) == 3 else amount.replace(",", ".")

        try:
            fees.append(float(amount))
        except ValueError:
            continue

    return fees


def get_tier_prices(description, minimum, maximum):
    fees = extract_fees(description)
    limits = {8300.0, 399000.0}
    candidates = [x for x in fees if x not in limits]

    min_fee = float(minimum.replace(" TL", "").replace(",", "."))
    max_fee = float(maximum.replace(" TL", "").replace(",", "."))

    if len(candidates) != 3:
        raise ValueError("Expected exactly three fee amounts")

    if candidates[0] != min_fee or candidates[2] != max_fee:
        raise ValueError("Fees do not match published minimum and maximum")

    return tuple(candidates)

def scrape():
    result = subprocess.run(
        ["curl", "-L", "-sS", "--max-time", "30", URL],
        capture_output=True,
        text=True,
        check=True,
    )

    soup = BeautifulSoup(result.stdout, "html.parser")
    tables = soup.find_all("table")
    records = []

    for table_index, channel in TABLES.items():
        table = tables[table_index]
        rows = table.find_all("tr")[2:]

        for row in rows:
            cells = [
                cell.get_text(" ", strip=True)
                for cell in row.find_all(["td", "th"])
            ]
            if len(cells) < 7:
                continue
            transaction = cells[0]
            minimum = cells[1]
            maximum = cells[3]
            description = cells[5]
            updated = cells[6]

            # Exclude unrelated transactions, such as gold transfers.
            if not minimum or not maximum:
                continue

            prices = get_tier_prices(description, minimum, maximum)

            for tier, price in zip(
                ["Low", "Medium", "High"], prices
            ):
                transfer_type, channel_name = channel.split(" - ")
                records.append({
                    "product_name": (
                        f"DenizBank {transfer_type} - {channel_name} - "
                        f"{transaction} - {tier}"
                    ),
                    "price": f"{price:.2f}",
                    "category_number": "12",
                    "sub_category_number": "1229101",
                    "bank": "DenizBank",
                    "transfer_type": transfer_type,
                    "channel": channel_name,
                    "transaction": transaction,
                    "tier": tier,
                    "fee_tl": price,
                    "last_updated": updated,
                    "source_url": URL,
                })

    return records

def main():
    records = scrape()

    output_dir = Path(
        "InflationItems/Datas/12_Insurance/MoneyTransferFees/DenizBank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"denizbank_eft_havale_{date.today()}.csv"

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    print(f"Saved {len(records)} fee records to {output_file}")


if __name__ == "__main__":
    main()
