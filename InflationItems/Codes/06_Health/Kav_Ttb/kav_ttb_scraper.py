"""TTB Hekimlik Uygulamaları Fiyat Tarifesi from kav.gen.tr.

The page has one table with three columns: Hizmet Adı | Hizmet Kodu | Hizmet Fiyatı.

Output: InflationItems/Datas/06_Health/Kav_Ttb/kav_ttb_YYYY-MM-DD.csv with
product_name, price, category_number, sub_category_number. The TTB service code
is kept at the end of the name, "Name (CODE)": the same service name appears
under different codes, and coicop codes the service from it (coicop/tariff.py).
Services that match no basket item get 0 in both code columns.
"""

import csv
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop.tariff import fold  # noqa: E402

URL = "https://www.kav.gen.tr/ttb.php"
STORE = "Kav_Ttb"
MIN_ROWS = 7000  # 7759 services in October 2026


def parse_price(text):
    # The page writes "412.00", "48", "1402.00" (dot = decimal). A Turkish style
    # "1.402,00" is handled too.
    text = re.sub(r"[^\d.,]", "", text)
    if not text:
        return None
    if "," in text and "." in text:
        text = text.replace(".", "").replace(",", ".")
    elif "," in text:
        text = text.replace(",", ".")
    try:
        return round(float(text), 2)
    except ValueError:
        return None


def scrape():
    response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [fold(c.get_text(strip=True)) for c in trs[0].find_all(["th", "td"])]
        # Find the columns by their header, so a reordered table still works
        try:
            i_name = next(i for i, h in enumerate(header) if "hizmet adi" in h)
            i_code = next(i for i, h in enumerate(header) if "hizmet kodu" in h)
            i_price = next(i for i, h in enumerate(header) if "fiyat" in h)
        except StopIteration:
            continue  # not the price table

        for tr in trs[1:]:
            cells = [c.get_text(strip=True) for c in tr.find_all(["td", "th"])]
            if len(cells) <= max(i_name, i_code, i_price):
                continue
            rows.append((cells[i_name], cells[i_code], cells[i_price]))
    return rows


def main():
    raw = scrape()
    rows, skipped = [], []
    for name, code, price_text in raw:
        price = parse_price(price_text)
        if not name or price is None:
            skipped.append(f"{code} {name}: {price_text}")
            continue
        product_name = f"{name} ({code})" if code else name
        rows.append(coicop.row(product_name, price, "", STORE))

    for line in skipped:
        print(f"Skipped, price not readable: {line}")
    if len(rows) < MIN_ROWS:
        print(f"Only {len(rows)} prices found (expected at least {MIN_ROWS}); CSV not written.")
        return 1

    date = datetime.now().strftime("%Y-%m-%d")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"kav_ttb_{date}.csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(rows)

    for code, count in sorted(Counter(r[3] for r in rows).items()):
        print(f"  {code}: {count} rows")
    print(f"Written: {len(rows)} services -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
