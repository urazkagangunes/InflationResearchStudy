import csv
import re
import subprocess
from datetime import date
from decimal import Decimal
from pathlib import Path

from bs4 import BeautifulSoup

URL = (
    "https://" + "www.yapikredi.com.tr/"
    "bireysel-bankacilik/hesaplama-araclari/"
    "bireysel-urun-ve-hizmet-ucretleri"
)

SECTIONS = {
    "EFT": "EFT",
    "Havale": "Havale",
    "ATM Kartlı/Kartsız Havale": "ATM Havale",
}


def parse_price(value):
    value = value.replace(chr(160), " ").strip()

    if not value.endswith("TL"):
        return None

    number = value[:-2].strip()

    if not number or any(c not in "0123456789.," for c in number):
        return None

    number = number.replace(".", "").replace(",", ".")

    try:
        return Decimal(number)
    except Exception:
        return None


def scrape():
    response = subprocess.run(
        ["curl", "-fLsS", "--max-time", "45", URL],
        capture_output=True,
        check=True,
    )

    soup = BeautifulSoup(response.stdout, "html.parser")
    results = {}

    for heading in soup.find_all("h5"):
        title = heading.get_text(" ", strip=True)

        if title not in SECTIONS:
            continue

        section = heading.find_parent("div", class_="card")

        if section is None:
            continue

        for table in section.find_all("table"):
            rows = table.find_all("tr")

            for row in rows[1:]:
                cells = [
                    cell.get_text(" ", strip=True)
                    for cell in row.find_all(["th", "td"])
                ]

                if len(cells) != 7:
                    continue

                description, minimum, min_rate, maximum, max_rate, notes, updated = cells

                min_price = parse_price(minimum)
                max_price = parse_price(maximum)

                if min_price is None or max_price is None:
                    continue

                if min_price != max_price:
                    continue

                if min_rate.strip() not in ("", "-"):
                    continue

                if max_rate.strip() not in ("", "-"):
                    continue

                product_name = (
                    f"Yapi Kredi {SECTIONS[title]} - {description}"
                )

                if product_name in results and results[product_name] != min_price:
                    raise RuntimeError(
                        f"Conflicting prices for {product_name}"
                    )

                results[product_name] = min_price

    if not results:
        raise RuntimeError("No fixed EFT or Havale fees found.")

    output_dir = Path(
        "InflationItems/Datas/12_Insurance/MoneyTransferFees/YapiKredi"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"yapikredi_eft_havale_{date.today().isoformat()}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])

        for name, price in sorted(results.items()):
            writer.writerow([name, f"{price:.2f}", "12", "1229101"])

    print(f"Saved {len(results)} fees to {output_file}")


if __name__ == "__main__":
    scrape()
