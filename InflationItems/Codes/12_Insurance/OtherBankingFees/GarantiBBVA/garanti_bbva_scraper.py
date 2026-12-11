import csv
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

URL = "https://www.garantibbva.com.tr/urun-ve-hizmet-ucretleri"
ROOT = Path(__file__).resolve().parents[5]
OUTPUT_DIR = ROOT / "InflationItems/Datas/12_Insurance/OtherBankingFees/GarantiBBVA"

INCLUDED_SECTIONS = {
    "Mevduat ve Katılım Fonu",
    "Kiralık Kasa",
    "Belge ve Bilgilendirme",
    "Çek İşlemleri",
    "Senet İşlemleri",
    "Diğer Ücretler",
    "Aracılık Hizmetleri",
    "Hesap İşletim Ücreti",
    "Ekstre Ücreti",
    "Şubeden Hesap Ekstresi",
}

FIELDS = [
    ("minimum amount", 1, "amount"),
    ("minimum rate", 2, "rate"),
    ("maximum amount", 3, "amount"),
    ("maximum rate", 4, "rate"),
]


def clean(text):
    return " ".join(text.split())


def parse_value(text, kind):
    text = clean(text)
    if not text:
        return None

    if kind == "amount":
        pattern = r"([\d.,]+)\s*(TL|USD|EUR|GBP)"
    else:
        pattern = r"([\d.,]+)\s*%"

    match = re.fullmatch(pattern, text, re.I)
    if not match:
        return None

    number = match.group(1)
    if "," in number and "." in number:
        number = number.replace(".", "").replace(",", ".")
    elif "," in number:
        number = number.replace(",", ".")

    return float(number), (match.group(2).upper() if kind == "amount" else "%")


def main():
    response = requests.get(
        URL, timeout=30, headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    records = {}
    skipped = []
    section_counts = {}

    for heading in soup.find_all("h2"):
        section = clean(heading.get_text(" ", strip=True))
        if section not in INCLUDED_SECTIONS:
            continue

        count = 0

        for table in heading.parent.find_all("table"):
            for tr in table.find_all("tr")[1:]:
                cells = [
                    clean(c.get_text(" ", strip=True))
                    for c in tr.find_all(["td", "th"], recursive=False)
                ]

                if len(cells) != 6:
                    skipped.append((section, "unexpected columns", cells))
                    continue

                fee, min_amount, min_rate, max_amount, max_rate, notes = cells
                if not fee:
                    continue

                # Money transfers have their own separate category.
                if any(term in fee.casefold() for term in (
                    "eft", "havale", "para gönderimi"
                )):
                    continue

                # Avoid repeating the same statement fee across sections.
                if "kredi kartı geçmiş ekstre" in fee.casefold():
                    if section != "Şubeden Hesap Ekstresi":
                        continue

                # Avoid duplicating the same fee under different headings.
                # Preserve section and fee type in the record name.
                tax = ""
                note_lower = notes.casefold()
                if "bsmv dahil" in note_lower or "bsmv dahildir" in note_lower:
                    tax = "BSMV included"
                elif "bsmv hariç" in note_lower or "bsmv haric" in note_lower:
                    tax = "BSMV excluded"

                for label, index, kind in FIELDS:
                    result = parse_value(cells[index], kind)
                    if result is None:
                        if cells[index]:
                            skipped.append(
                                (section, fee, label, cells[index])
                            )
                        continue

                    value, unit = result

                    name_parts = [
                        "Garanti BBVA",
                        section,
                        fee,
                        label,
                        unit,
                    ]
                    if tax:
                        name_parts.append(tax)

                    # Preserve conditions that materially affect the fee.
                    lower_fee = fee.casefold()
                    lower_notes = notes.casefold()

                    if "arşiv araştırma" in lower_fee:
                        if value == 302:
                            name_parts.append("Documents older than 3 years")
                        else:
                            name_parts.append("Age-dependent document fee")

                    if "güvenli ödeme sistemi" in lower_fee:
                        if label == "maximum amount":
                            name_parts.append("Seller commission")
                        elif label == "minimum amount":
                            name_parts.append("Buyer commission minimum")
                        # The buyer maximum (99.71 TL) is stated in notes.

                    if "kart yenileme" in lower_fee:
                        if value == 3000:
                            name_parts.append("American Express Metal The Platinum")
                        elif value == 140:
                            name_parts.append("Other cards; from third replacement")

                    if "oran + tutar" in lower_notes:
                        name_parts.append("Amount plus percentage applied")

                    if "atm'den günlük limit üzeri" in lower_fee:
                        name_parts.append("Above daily withdrawal limit")

                    if "kredi kartı geçmiş ekstre" in lower_fee:
                        name_parts.append("Statements older than 1 year")

                    name = " - ".join(name_parts)

                    # Identical minimum/maximum values are one fixed
                    # amount only when there are no percentage rates.
                    if kind == "amount":
                        other_index = 3 if index == 1 else 1
                        other = parse_value(cells[other_index], "amount")
                        rates_empty = not min_rate and not max_rate

                        if other == result and rates_empty:
                            if index == 3:
                                continue
                            name_parts[3] = "fixed amount"
                            name = " - ".join(name_parts)

                    if name in records and records[name] != value:
                        skipped.append(
                            (section, fee, "conflicting duplicate", value)
                        )
                        continue

                    records[name] = value
                    count += 1

        section_counts[section] = section_counts.get(section, 0) + count

    # Additional conditional prices explicitly published in notes.
    # These are separate components, not replacements for existing rows.
    additional = {
        "Garanti BBVA - Belge ve Bilgilendirme - Arşiv Araştırma Ücreti - Documents aged 1 to 3 years - TL - BSMV included": 30.0,
        "Garanti BBVA - Aracılık Hizmetleri - Güvenli Ödeme Sistemi Ücreti - Buyer commission maximum - TL - BSMV excluded": 99.71,
        "Garanti BBVA - Diğer Ücretler - Kart Yenileme Ücreti - Bonus Platinum Biyometrik - From third replacement - TL": 1547.0,
        "Garanti BBVA - Diğer Ücretler - Kart Yenileme Ücreti - Bonus Platinum Dinamik - From third replacement - TL": 1066.0,
    }

    for name, price in additional.items():
        if name in records:
            raise RuntimeError(f"Duplicate additional fee: {name}")
        records[name] = price

    if not records:
        raise RuntimeError("No OtherBankingFees records extracted")

    today = datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output = OUTPUT_DIR / f"garanti_bbva_other_banking_fees_{today}.csv"

    with output.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])
        writer.writerows((name, price, "12", "1222001") for name, price in sorted(records.items()))

    print("Successfully extracted:", len(records), "fee components")
    print("Section counts:")
    for section, count in section_counts.items():
        print(f"  {section}: {count}")
    print("Rows/components requiring review:", len(skipped))
    for item in skipped[:30]:
        print("  REVIEW:", item)
    print("CSV saved to:", output)


if __name__ == "__main__":
    main()
