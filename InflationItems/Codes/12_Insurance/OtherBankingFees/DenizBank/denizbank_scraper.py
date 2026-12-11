
import csv
import re
import subprocess
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup


URL = "https://www.denizbank.com/urun-ve-hizmet-ucretleri"

# Use leaf sections only, avoiding nested parent tables.
# Excludes money transfers and annual credit card fees.
SECTIONS = {
    "Kiralık Kasa",
    "Başka Şubeden Para Yatırma Ücreti",
    "Başka Kuruluş ATM'sinden Yapılan İşlem Ücreti",
    "Para Çekme Ücreti",
    "Para Yatırma Ücreti",
    "Nakit Avans Ücreti",
    "Çek İşlemleri",
    "Senet İşlemleri",
    "Kart Yenileme Ücreti",
    "Üçüncü Kişilere Yapılan Ödemeler",
    "Arşiv-Araştırma Ücreti",
    "Aracılık Hizmetleri",
    "Fiziki Altın-Gümüş Teslimatı",
    "Özel Hizmetler",
    "Ekstre Ücreti",
    "Menkul Kıymet İşlemleri",
    "İhtiyaç Kredileri",
    "Konut Kredileri",
    "Taşıt Kredileri",
}

COLUMNS = [
    ("Minimum amount", 1, "amount"),
    ("Minimum rate", 2, "rate"),
    ("Maximum amount", 3, "amount"),
    ("Maximum rate", 4, "rate"),
]


def parse_value(text, kind):
    text = text.replace("\xa0", " ").strip()

    if not text:
        return None

    if kind == "amount":
        text = re.sub(r"\bTL\s+TL\b", "TL", text, flags=re.I)
        match = re.fullmatch(
            r"([\d.,]+)\s*(TL|TRY|₺|USD|EUR|GBP)?",
            text,
            re.IGNORECASE,
        )
        if not match:
            return None
        number, unit = match.groups()
        unit = "TL" if unit is None or unit.upper() in {"TRY", "₺"} else unit.upper()
    else:
        match = re.fullmatch(r"%?\s*([\d.,]+)\s*%?", text)
        if not match:
            return None
        number = match.group(1)
        unit = "%"

    if "," in number:
        number = number.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}\.\d{3}", number):
        number = number.replace(".", "")

    return Decimal(number), unit


def scrape():
    html = subprocess.check_output(
        ["curl", "-f", "-L", "-sS", "--max-time", "30", URL],
        text=True,
    )
    soup = BeautifulSoup(html, "html.parser")

    records = []
    seen = set()
    inspected_tables = set()
    skipped_values = []

    for heading in soup.find_all("h2"):
        section = heading.get_text(" ", strip=True)

        if section not in SECTIONS:
            continue

        # Only use individual accordion sections, not their
        # parent categories, which contain overlapping tables.
        parent = heading.parent
        if "acc" not in parent.get("class", []):
            continue

        for table in parent.find_all("table"):
            table_id = id(table)

            if table_id in inspected_tables:
                continue

            inspected_tables.add(table_id)
            rows = table.find_all("tr")

            if len(rows) < 3:
                continue

            service = rows[0].get_text(" ", strip=True)

            for row in rows[1:]:
                cells = [
                    c.get_text(" ", strip=True)
                    for c in row.find_all(["th", "td"])
                ]

                if len(cells) != 7 or cells[0] == "İşlem Türü":
                    continue

                fee_name = cells[0]
                notes = cells[5]
                updated = cells[6]

                for label, index, kind in COLUMNS:
                    raw_value = cells[index].strip()

                    if not raw_value:
                        continue

                    # DenizBank publishes "0 0" in two loan fee amount
                    # fields. Its meaning is unclear, so do not invent
                    # a numeric amount. Preserve the separate rate field.
                    if (
                        raw_value == "0 0"
                        and section == "İhtiyaç Kredileri"
                        and "Maaşını bankamızdan alan emekli müşteriler" in fee_name
                        and kind == "amount"
                    ):
                        continue

                    parsed = parse_value(raw_value, kind)

                    if parsed is None:
                        skipped_values.append(
                            (section, service, fee_name, label, raw_value)
                        )
                        continue

                    value, unit = parsed

                    product_name = (
                        f"DenizBank - {section} - {service} - "
                        f"{fee_name} - {label} ({unit})"
                    )

                    if notes:
                        product_name += f" - {notes}"

                    if updated:
                        product_name += f" - Updated {updated}"

                    key = (section, service, fee_name, label, unit)

                    if key in seen:
                        continue

                    seen.add(key)

                    records.append({
                        "product_name": product_name,
                        "price": str(value),
                        "category_number": "12",
                        "sub_category_number": "1222001",
                    })

    if not records:
        raise RuntimeError("No DenizBank other banking fees extracted.")

    # Do not silently discard fees we could not interpret.
    if skipped_values:
        print("Unparsed nonempty fee cells:")
        for item in skipped_values[:20]:
            print("  ", item)
        raise RuntimeError(
            f"{len(skipped_values)} fee cells need manual review. "
            "CSV not written."
        )

    today = datetime.now(
        ZoneInfo("Europe/Istanbul")
    ).date().isoformat()

    inflation_items = next(
        p for p in Path(__file__).resolve().parents
        if p.name == "InflationItems"
    )

    output_dir = (
        inflation_items
        / "Datas"
        / "12_Insurance"
        / "OtherBankingFees"
        / "DenizBank"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = (
        output_dir / f"denizbank_other_banking_fees_{today}.csv"
    )

    with output_file.open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["product_name", "price", "category_number", "sub_category_number"],
        )
        writer.writeheader()
        writer.writerows(records)

    print(f"Successfully extracted {len(records)} fee components.")
    print(f"Tables inspected: {len(inspected_tables)}")
    print(f"CSV saved to: {output_file}")

    for record in records[:10]:
        print(
            f"{record['product_name']}: {record['price']}"
        )


if __name__ == "__main__":
    scrape()
