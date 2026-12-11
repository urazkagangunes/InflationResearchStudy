import csv
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

URL = "https://www.garantibbva.com.tr/urun-ve-hizmet-ucretleri"
ROOT = Path(__file__).resolve().parents[5]
OUTPUT_DIR = (
    ROOT / "InflationItems/Datas/12_Insurance"
    / "AnnualCreditCardFees/GarantiBBVA"
)


def clean(value):
    return " ".join(value.split())


def parse_tl(value):
    value = clean(value)
    match = re.fullmatch(r"([\d.,]+)\s*TL", value, re.I)
    if not match:
        return None

    number = match.group(1)
    if "," in number and "." in number:
        number = number.replace(".", "").replace(",", ".")
    elif "," in number:
        number = number.replace(",", ".")

    return float(number)


def main():
    response = requests.get(
        URL,
        timeout=30,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headings = [
        h for h in soup.find_all("h2")
        if clean(h.get_text(" ", strip=True)) == "Yıllık Kart Ücreti"
    ]
    if len(headings) != 1:
        raise RuntimeError(
            f"Expected one annual card fee section, found {len(headings)}"
        )

    tables = headings[0].parent.find_all("table")
    if len(tables) != 8:
        raise RuntimeError(
            f"Expected 8 annual card fee tables, found {len(tables)}"
        )

    records = []
    skipped = []

    for table_number, table in enumerate(tables, 1):
        # Table 7 contains debit cards (Paracard).
        if table_number == 7:
            continue

        for tr in table.find_all("tr")[1:]:
            cells = [
                clean(c.get_text(" ", strip=True))
                for c in tr.find_all(["td", "th"], recursive=False)
            ]

            if len(cells) != 6:
                skipped.append(("unexpected columns", table_number, cells))
                continue

            card, min_amount, min_rate, max_amount, max_rate, notes = cells

            if not card:
                continue

            price = parse_tl(max_amount)
            if price is None:
                skipped.append(("non-TL amount", table_number, cells))
                continue

            if min_amount or min_rate or (max_rate and max_rate != "0.00 %"):
                skipped.append(("mixed fee", table_number, cells))
                continue

            qualifiers = ["Garanti BBVA", card, "Annual card fee", "TL"]

            notes_lower = notes.casefold()

            if "mastercard/visa" in notes_lower:
                qualifiers.append("Mastercard/Visa")
            elif "mastercard" in notes_lower:
                qualifiers.append("Mastercard")
            elif "visa" in notes_lower:
                qualifiers.append("Visa")
            elif "american express" in notes_lower:
                qualifiers.append("American Express")

            if "kulübü tarafından" in notes_lower or "kulüp üyelik" in notes_lower:
                qualifiers[2] = "Annual club membership fee"
                qualifiers.append(clean(notes))
            elif "minimum" in notes_lower:
                qualifiers.append(clean(notes))

            if "başvuruya açık değildir" in notes_lower:
                qualifiers.append("Not open for applications")

            if "bsmv" in notes_lower and (
                "dahil" in notes_lower or "dâhil" in notes_lower
            ):
                qualifiers.append("BSMV included")

            if "son güncellenme tarihi" in notes_lower:
                qualifiers.append(clean(notes.split("Son güncellenme tarihi:")[-1]))

            name = " - ".join(qualifiers)
            records.append((name, price))

    # Preserve different published amounts even when the website
    # mistakenly repeats the same card label.
    grouped = {}
    for name, price in records:
        grouped.setdefault(name, []).append(price)

    unique_records = []
    for name, prices in grouped.items():
        counts = Counter(prices)
        for price, count in counts.items():
            if len(counts) > 1:
                final_name = f"{name} - Published amount {price:g} TL"
            else:
                final_name = name
            unique_records.append((final_name, price))

    # Shop&Fly Business appears embedded in another row's notes.
    business_name = (
        "Garanti BBVA - Shop&Fly Business - Annual card fee - TL"
        " - Shop&Fly Business and Business American Express single fee"
        " - BSMV included"
    )
    unique_records.append((business_name, 2400.0))

    if skipped:
        print("Rows requiring review:")
        for item in skipped:
            print(item)

    if not unique_records:
        raise RuntimeError("No annual card fees extracted")

    today = datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output = OUTPUT_DIR / f"garanti_bbva_annual_credit_card_fees_{today}.csv"

    with output.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])
        writer.writerows((name, price, "12", "1222002") for name, price in unique_records)

    print(f"Successfully extracted {len(unique_records)} fee records.")
    print(f"Skipped rows requiring review: {len(skipped)}")
    print(f"CSV saved to: {output}")
    for name, price in unique_records[:10]:
        print(f"{name}: {price:g}")


if __name__ == "__main__":
    main()
