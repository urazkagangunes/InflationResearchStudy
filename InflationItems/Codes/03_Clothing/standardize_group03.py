"""
standardize_group03.py — Adds TÜİK basket codes to Group 03 CSV files.

Every row gets two more columns, category_number and sub_category_number
(see coicop_group03.py). The store's own columns are kept as they are, and
running it again only refreshes the two code columns.

Usage:
    python standardize_group03.py              # every file
    python standardize_group03.py 2026-10-24   # one day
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

CODE_COLUMNS = ["category_number", "sub_category_number"]
# Product name and store-side context columns, as the scrapers name them
NAME_COLUMNS = ["product_name", "Product Name", "Product Title", "name", "Name", "isim", "title",
                "Ürün Adı", "urun_ismi", "urun"]
CONTEXT_COLUMNS = ["Category", "category", "kategori", "Ana Kategori", "product_type", "vendor"]


def process_csv_file(csv_path: Path) -> bool:
    """Adds or refreshes the code columns of one CSV file in-place."""
    store_name = csv_path.relative_to(DATAS_DIR).parts[0]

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

    header = rows[0]
    # Rewriting would drop cells that have no header, so leave such files alone
    if any(any(cell for cell in row[len(header):]) for row in rows[1:]):
        print(f"Skipped {csv_path}: a row has more cells than the header")
        return False
    keep = [i for i, col in enumerate(header) if col not in CODE_COLUMNS]
    name_idx = next((header.index(c) for c in NAME_COLUMNS if c in header), None)
    if name_idx is None:
        return False
    context_idx = [header.index(c) for c in CONTEXT_COLUMNS if c in header]

    new_rows = [[header[i] for i in keep] + CODE_COLUMNS]
    for row in rows[1:]:
        if not row:
            continue
        row += [""] * (len(header) - len(row))
        context = " ".join(row[i] for i in context_idx)
        cat_no, sub_no = classify_clothing_product(row[name_idx], context, store_name)
        new_rows.append([row[i] for i in keep] + [cat_no, sub_no])

    # Keep the file's own line endings
    first_line = raw[:raw.find(b"\n") + 1]
    line_end = "\r\n" if first_line.endswith(b"\r\n") else "\n"
    with open(csv_path, "w", newline="", encoding="utf-8-sig" if has_bom else "utf-8") as f:
        writer = csv.writer(f, lineterminator=line_end)
        writer.writerows(new_rows)

    return True


def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    pattern = f"*{target_date}*.csv" if target_date else "*.csv"

    count = 0
    errors = 0
    for p in sorted(DATAS_DIR.glob(f"**/{pattern}")):
        # One bad file must not stop the rest of the day's files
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
