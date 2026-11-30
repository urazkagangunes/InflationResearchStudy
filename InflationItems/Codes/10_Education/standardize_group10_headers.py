#!/usr/bin/env python3
"""
Standardize and Validate Category 10 (Education Services) CSVs
according to TÜİK COICOP 2026 schema & repo rules:
Columns: product_name, price, category_number, sub_category_number

Usage:
    python3 standardize_group10_headers.py              # checks all files
    python3 standardize_group10_headers.py 2026-10-30   # checks specific date
"""

import csv
import sys
from datetime import date
from pathlib import Path

CATEGORY_NUMBER = 10
VALID_SUBCATEGORIES = {
    1010101: "Preschool fee (Okul öncesi / Anaokulu ücreti)",
    1010201: "Private primary school fee (Özel ilkokul ücreti)",
    1020001: "Private lower secondary school fee (Özel ortaokul ücreti)",
    1020002: "Private upper secondary school fee (Özel lise ücreti)",
    1040001: "Private university fee (Özel üniversite ücreti)",
    1040002: "Student contribution for open education (Açıköğretim ikinci üniversite)",
}

STANDARD_COLUMNS = ["product_name", "price", "category_number", "sub_category_number"]


def find_repo_root() -> Path:
    cur = Path(__file__).resolve()
    for p in cur.parents:
        if (p / "InflationItems").is_dir():
            return p
    return cur.parent.parent.parent


def standardize_file(file_path: Path) -> tuple[int, bool]:
    """Standardizes a CSV file in-place. Returns (row_count, is_modified)."""
    rows = []
    try:
        with open(file_path, "r", encoding="utf-8-sig", errors="ignore") as f:
            reader = csv.DictReader(f)
            fieldnames = [fn.strip() for fn in (reader.fieldnames or [])]

            for row in reader:
                name = row.get("product_name") or row.get("name") or row.get("title") or ""
                name = name.strip()
                if not name:
                    continue

                raw_price = row.get("price") or row.get("price_min") or row.get("ucret") or ""
                # Clean price
                cleaned_price = str(raw_price).replace("TL", "").replace("₺", "").replace(" ", "").strip()
                if not cleaned_price:
                    continue
                try:
                    if "." in cleaned_price and "," in cleaned_price:
                        # e.g. 1.250.000,00
                        num = float(cleaned_price.replace(".", "").replace(",", "."))
                    elif "," in cleaned_price:
                        num = float(cleaned_price.replace(",", "."))
                    else:
                        num = float(cleaned_price)
                    price_val = int(num) if num.is_integer() else round(num, 2)
                except ValueError:
                    continue

                sub_cat = row.get("sub_category_number") or ""
                try:
                    sub_val = int(sub_cat)
                except (ValueError, TypeError):
                    sub_val = None

                # Default fallback based on directory or filename if missing
                if sub_val not in VALID_SUBCATEGORIES:
                    s_lower = str(file_path).lower()
                    if "preschool" in s_lower or "anaokul" in s_lower:
                        sub_val = 1010101
                    elif "primary" in s_lower or "ilkokul" in s_lower:
                        sub_val = 1010201
                    elif "ortaokul" in s_lower or "middle" in s_lower:
                        sub_val = 1020001
                    elif "lise" in s_lower or "high" in s_lower:
                        sub_val = 1020002
                    elif "open" in s_lower or "aof" in s_lower or "auzef" in s_lower:
                        sub_val = 1040002
                    elif "university" in s_lower or "universite" in s_lower:
                        sub_val = 1040001
                    else:
                        sub_val = 0

                rows.append({
                    "product_name": name,
                    "price": price_val,
                    "category_number": CATEGORY_NUMBER,
                    "sub_category_number": sub_val,
                })

        if not rows:
            return 0, False

        with open(file_path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=STANDARD_COLUMNS)
            writer.writeheader()
            writer.writerows(rows)

        return len(rows), True

    except Exception as e:
        print(f"Error standardizing {file_path}: {e}", file=sys.stderr)
        return 0, False


def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    root = find_repo_root()
    education_dir = root / "InflationItems" / "Datas" / "10_Education"

    if not education_dir.exists():
        print(f"Directory not found: {education_dir}", file=sys.stderr)
        sys.exit(1)

    pattern = f"*{target_date}*.csv" if target_date else "*.csv"
    files = list(education_dir.glob(f"**/{pattern}"))

    print(f"Standardizing Category 10 CSVs matching '{pattern}' ({len(files)} files found)...")
    total_valid = 0
    for p in sorted(files):
        count, ok = standardize_file(p)
        status = "OK" if ok else "SKIPPED/EMPTY"
        print(f"  [{status}] {p.relative_to(education_dir)}: {count} rows")
        if ok:
            total_valid += 1

    print(f"Finished. Standardized {total_valid} files.")


if __name__ == "__main__":
    main()
