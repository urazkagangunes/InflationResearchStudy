import csv
import re
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup


URL = "https://www.akbank.com/urun-ve-hizmet-ucretleri"


def parse_tl(value):
    """Convert a Turkish TL amount into a decimal number."""
    value = value.replace("\xa0", " ").strip()

    if not re.fullmatch(r"[0-9.,]+\s*TL", value, re.IGNORECASE):
        return None

    number = re.sub(r"\s*TL", "", value, flags=re.IGNORECASE)
    number = number.replace(".", "").replace(",", ".")

    return float(number)


def scrape():
    response = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    for heading in soup.find_all("h2"):
        title = heading.get_text(" ", strip=True)

        if title == "Havale Ücreti":
            transfer_type = "Havale"
        elif title == "Elektronik Fon Transferi EFT Ücreti":
            transfer_type = "EFT"
        else:
            continue

        section = heading.find_parent("div", class_="accordion__item")

        if section is None:
            continue

        for table in section.find_all("table"):
            for row in table.find_all("tr"):
                cells = [
                    cell.get_text(" ", strip=True)
                    for cell in row.find_all(["th", "td"])
                ]

                if len(cells) != 7 or cells[0] == "Masraf":
                    continue

                description, minimum, min_rate, maximum, max_rate, notes, updated = cells

                min_price = parse_tl(minimum)
                max_price = parse_tl(maximum)

                # Keep only fixed TRY fees without percentage rates.
                if min_price is None or max_price is None:
                    continue

                if min_price != max_price:
                    continue

                if min_rate.strip() or max_rate.strip():
                    continue

                product_name = f"Akbank {transfer_type} - {description}"

                results.append((product_name, min_price))

    if not results:
        raise RuntimeError("No fixed EFT or Havale fees found. Check Akbank's page structure.")

    project_root = next(
        parent for parent in Path(__file__).resolve().parents
        if parent.name == "InflationItems"
    )

    output_dir = (
        project_root
        / "Datas"
        / "12_Insurance"
        / "MoneyTransferFees"
        / "Akbank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"akbank_eft_havale_{date.today().isoformat()}.csv"

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])

        for name, price in results:
            writer.writerow([name, f"{price:.2f}", "12", "1229101"])

    print(f"Successfully extracted {len(results)} fixed fees.")
    print(f"CSV saved to: {output_file}")

    for name, price in results[:10]:
        print(f"{name}: {price:.2f} TL")


if __name__ == "__main__":
    scrape()
