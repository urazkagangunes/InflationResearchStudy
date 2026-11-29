"""
standardize_group03.py — Standardizes Group 03 (03_Clothing) CSV files to 4 core features:
    product_name, price, category_number, sub_category_number

Every row is formatted to exactly those 4 columns, adhering strictly to AGENTS.md rule 4.
The TÜİK 2026 basket codes (category_number and sub_category_number) are assigned via
coicop_group03.py using the product name and any available category context.

Usage:
    python standardize_group03.py              # every file
    python standardize_group03.py 2026-10-28   # one day
"""

import csv
import io
import sys
from pathlib import Path

# Add current dir to import coicop_group03
sys.path.insert(0, str(Path(__file__).resolve().parent))
from coicop_group03 import classify_clothing_product

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATAS_DIR = PROJECT_ROOT / "InflationItems" / "Datas" / "03_Clothing"

FINAL_COLUMNS = ["product_name", "price", "category_number", "sub_category_number"]

# Product name columns
NAME_COLUMNS = [
    "product_name", "Product Name", "Product Title", "name", "Name",
    "isim", "title", "Ürün Adı", "urun_ismi", "urun"
]

# Price columns (ordered by priority)
PRICE_COLUMNS = [
    "price", "Price", "fiyat", "Fiyat", "Price (TL)",
    "price_tl", "shown_price", "sale_price", "price_try", "regular_price"
]

# Store-side context columns used by coicop_group03 for segment classification
CONTEXT_COLUMNS = ["Category", "category", "kategori", "Ana Kategori", "product_type", "vendor"]


def process_csv_file(csv_path: Path) -> bool:
    """Standardizes one CSV file in-place to the 4 core features:
    product_name, price, category_number, sub_category_number.
    """
    if "InflationData" in csv_path.parts:
        return False

    store_name = csv_path.relative_to(DATAS_DIR).parts[0]
    if store_name in ("Getir", "Pazarama"):
        return False

    raw = csv_path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        print(f"Skipped {csv_path}: not UTF-8")
        return False

    rows = list(csv.reader(io.StringIO(text, newline="")))
    if not rows:
        return False

    header = [c.strip().lstrip("\ufeff") for c in rows[0]]

    # Rewriting would drop cells that have no header, so leave such files alone
    if any(any(cell for cell in row[len(header):]) for row in rows[1:]):
        print(f"Skipped {csv_path}: a row has more cells than the header")
        return False

    name_idx = next((header.index(c) for c in NAME_COLUMNS if c in header), None)
    price_idx = next((header.index(c) for c in PRICE_COLUMNS if c in header), None)
    if name_idx is None or price_idx is None:
        return False

    context_idx = [header.index(c) for c in CONTEXT_COLUMNS if c in header]
    has_cat_col = "category_number" in header
    has_sub_col = "sub_category_number" in header
    cat_idx = header.index("category_number") if has_cat_col else None
    sub_idx = header.index("sub_category_number") if has_sub_col else None

    # Check if already standardized to exactly the 4 final columns
    if header == FINAL_COLUMNS and not context_idx:
        reformatted = False
        new_rows = [FINAL_COLUMNS]
        for row in rows[1:]:
            if not row or not any(row):
                continue
            row += [""] * (4 - len(row))
            p_name = row[0].strip()
            price = row[1].strip()
            c_no = row[2].strip() or "03"
            s_no = row[3].strip()
            if not s_no or s_no == "0" or s_no == "0313100":
                _, new_sub = classify_clothing_product(p_name, "", store_name)
                if new_sub != s_no:
                    s_no = new_sub
                    reformatted = True
            elif len(s_no) == 6:
                s_no = s_no.zfill(7)
                reformatted = True
            if not s_no:
                s_no = "0"
                reformatted = True
            new_rows.append([p_name, price, c_no, s_no])
        if not reformatted and not has_bom:
            return True
        rows_to_write = new_rows
    else:
        new_rows = [FINAL_COLUMNS]
        for row in rows[1:]:
            if not row or not any(row):
                continue
            name = row[name_idx].strip() if name_idx < len(row) else ""
            price = row[price_idx].strip() if price_idx < len(row) else ""
            if not name:
                continue

            if context_idx:
                context = " ".join(row[i] for i in context_idx if i < len(row) and row[i])
                cat_no, sub_no = classify_clothing_product(name, context, store_name)
            elif cat_idx is not None and sub_idx is not None and cat_idx < len(row) and sub_idx < len(row):
                cat_no = row[cat_idx].strip() or "03"
                sub_no = row[sub_idx].strip() or "0"
                if sub_no == "0":
                    cat_no, sub_no = classify_clothing_product(name, "", store_name)
            else:
                cat_no, sub_no = classify_clothing_product(name, "", store_name)

            if len(sub_no) == 6 and sub_no != "0":
                sub_no = sub_no.zfill(7)
            if not sub_no:
                sub_no = "0"

            new_rows.append([name, price, cat_no, sub_no])
        rows_to_write = new_rows

    # Keep original line endings
    first_newline = raw.find(b"\n")
    line_end = "\r\n" if (first_newline > 0 and raw[first_newline - 1:first_newline] == b"\r") else "\n"

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator=line_end)
        writer.writerows(rows_to_write)

    return True


def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    pattern = f"*{target_date}*.csv" if target_date else "*.csv"

    count = 0
    errors = 0
    for p in sorted(DATAS_DIR.glob(f"**/{pattern}")):
        try:
            if process_csv_file(p):
                count += 1
        except Exception as e:
            print(f"Failed {p}: {e}")
            errors += 1

    print(f"Standardized {count} CSV files under {DATAS_DIR}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
