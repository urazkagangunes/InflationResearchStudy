"""Alcohol prices from Karekod Blog's Metro price list page.

One table per category (beer, whisky, vodka, gin, raki, tequila). The quick
summary table at the top repeats products from the category tables, so it
is skipped.

Output: karekodmetro_YYYY-MM-DD.csv with product_name, price,
category_number, sub_category_number, in the data folder that mirrors this
code folder (InflationItems/Datas/02_Alcohol_Tobacco/KarekodMetro). The codes
come from the group's coicop package, which reads the product name and the
table's category; gin and tequila get 0. If the day's file exists, nothing is
fetched or written.
"""

import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402

URL = "https://www.karekod.org/blog/metro-alkol-fiyatlari/"
STORE = "KarekodMetro"


def parse_price(text):
    # "1.375 TL", "132,50 TL" and "123 TL + 2 TL depozito" (the deposit is
    # refunded, so it is not counted); a cell with two prices ("1.195 TL → 1.375 TL") -> None
    text = text.split("+")[0]
    values = {float(n.replace(".", "").replace(",", ".")) for n in re.findall(r"\d[\d.]*(?:,\d+)?", text)}
    return values.pop() if len(values) == 1 else None


def find_col(header, key):
    for i, h in enumerate(header):
        if key in h.lower():
            return i
    return None


def price_col(header):
    # After a price rise the page may show the old and the new price side by side.
    cols = [i for i, h in enumerate(header) if "fiyat" in h.lower()]
    if len(cols) > 1:
        cols = [i for i in cols if "güncel" in header[i].lower() or "yeni" in header[i].lower()]
        if len(cols) != 1:
            raise ValueError(f"Current price column unclear: {header}")
    return cols[0] if cols else None


def scrape():
    response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [c.get_text(strip=True) for c in trs[0].find_all(["th", "td"])]
        price_i = price_col(header)
        volume_i = find_col(header, "hacim")  # the beer table has no volume column
        # The summary table starts with "Ürün"; category tables start with the category
        if price_i is None or header[0].lower() == "ürün":
            continue
        category = header[0]

        for tr in trs[1:]:
            cells = [c.get_text(strip=True) for c in tr.find_all(["td", "th"])]
            if len(cells) <= price_i:
                continue
            volume = cells[volume_i] if volume_i is not None else ""
            rows.append((cells[0], volume, cells[price_i], category))
    return rows


def main():
    day, folder = daily.today(), daily.data_dir(__file__)
    if daily.existing(folder, day):
        print(f"Today's file exists, left as it is: {daily.existing(folder, day)}")
        return
    raw = scrape()
    rows, skipped, unmapped = [], [], {}
    for name, volume, price_text, category in raw:
        price = parse_price(price_text)
        if price is None:
            skipped.append(f"{name} {volume}: {price_text}")
            continue
        # The same product comes in several volumes, so the volume is part of the name
        product_name = " ".join(f"{name} {volume}".split())
        rows.append(coicop.row(product_name, price, category, STORE))
        if rows[-1][3] == "0":
            unmapped[category] = unmapped.get(category, 0) + 1

    for category, count in unmapped.items():
        print(f"No COICOP code for '{category}', {count} rows written with 0")

    if not rows:
        print("No prices found; CSV not written.")
        sys.exit(1)

    path, count = daily.save(rows, folder, STORE, day)

    for line in skipped:
        print(f"Skipped, price not readable: {line}")
    print(f"Written: {count} products -> {path}")


if __name__ == "__main__":
    main()