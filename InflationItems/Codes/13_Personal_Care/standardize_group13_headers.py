"""
standardize_group13_headers.py — Standardizes Group 13 CSV files to:
  product_name,price,category_number,sub_category_number
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

# Add current dir to import coicop_group13
sys.path.insert(0, str(Path(__file__).resolve().parent))
from coicop_group13 import classify_cosmetics_product, classify_personal_effect, normalize_text

KOLAYRANDEVU_GROOMING = re.compile(r"\b(agda|manikur|pedikur|kas alma|cilt bakimi|kirpik|tirnak)\b")
KOLAYRANDEVU_WOMEN = re.compile(r"\b(kadin|bayan|fon|fonu|ombre|boyama|rofle|keratin|topuz)\b")

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATAS_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "13_Personal_Care"

STATIC_STORE_MAPPING = {
    # Jewellery & Watches
    "Gold": ("13", "1321101"),
    "Altinbas": ("13", "1321101"),
    "SaatVeSaat": ("13", "1321105"),

    # Hairdresser
    "BerberlerOdasi": ("13", "1313101"),
    "KuaforlerOdasi": ("13", "1313102"),
    "KolayRandevu": ("13", "1313101"),

    # Daycare
    "ChildcareServices": ("13", "1330101"),
    "Daycare": ("13", "1330101"),
    "KreslerCom": ("13", "1330101"),

    # Services
    "AutoExpertise": ("13", "1390902"),
    "Dynobil": ("13", "1390902"),
    "Tuvturk": ("13", "1390902"),
    "Legal": ("13", "1390903"),
    "IstanbulBarosu": ("13", "1390903"),
    "Mediation": ("13", "1390903"),
    "Notary": ("13", "1390901"),
    "NotaryRealEstate": ("13", "1390901"),
    "NotaryVehicle": ("13", "1390901"),
    "DiyanetHac": ("13", "1390208"),
    "ValuablePapers": ("13", "1390906"),
}


def process_csv_file(csv_path: Path) -> bool:
    """Updates or re-classifies a CSV file in-place to the 4-column schema."""
    store_name = csv_path.parent.name
    is_cosmetics = "Cosmetics" in csv_path.parts
    is_personal_effects = "PersonalEffects" in csv_path.parts
    is_services = "Services" in csv_path.parts

    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if not rows:
        return False

    new_rows = [["product_name", "price", "category_number", "sub_category_number"]]

    for row in rows[1:]:
        if not row:
            continue
        pname = row[0].strip()
        price = row[1].strip() if len(row) > 1 else "0"

        if is_cosmetics:
            cat_no, sub_no = classify_cosmetics_product(pname)
        elif is_personal_effects:
            # Preserve existing valid 7-digit code starting with 1329 if present
            existing_sub = row[3].strip() if len(row) > 3 else ""
            if existing_sub.startswith("1329") and len(existing_sub) == 7:
                cat_no, sub_no = "13", existing_sub
            else:
                pe_code = classify_personal_effect(pname)
                cat_no, sub_no = "13", (pe_code or "1329104")
        elif store_name == "KolayRandevu":
            service = normalize_text(pname.rsplit(" - ", 1)[-1])
            if re.search(r"\b(barber|berber)", normalize_text(pname)):
                cat_no, sub_no = "13", "1313101"
            elif KOLAYRANDEVU_GROOMING.search(service):
                cat_no, sub_no = "13", "1313202"
            elif KOLAYRANDEVU_WOMEN.search(service):
                cat_no, sub_no = "13", "1313102"
            else:
                cat_no, sub_no = "13", "1313101"
        elif store_name in STATIC_STORE_MAPPING:
            cat_no, sub_no = STATIC_STORE_MAPPING[store_name]
        elif is_services:
            # Map unclassified services to 1390906 (Other miscellaneous services) instead of 0
            cat_no, sub_no = "13", "1390906"
        else:
            cat_no, sub_no = "13", "1390906"

        new_rows.append([pname, price, cat_no, sub_no])

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerows(new_rows)

    return True


def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    pattern = f"*{target_date}*.csv" if target_date else "*.csv"

    count = 0
    for p in sorted(DATAS_DIR.glob(f"**/{pattern}")):
        if process_csv_file(p):
            count += 1

    print(f"Standardized {count} CSV files under {DATAS_DIR}")


if __name__ == "__main__":
    main()
