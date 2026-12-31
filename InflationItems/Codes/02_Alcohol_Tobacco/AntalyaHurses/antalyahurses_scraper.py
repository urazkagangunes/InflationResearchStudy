"""Cigarette prices from an Antalya Hürses "güncel zamlı sigara fiyatları" article.

The article has one table per company group (JTI, BAT, Imperial, Philip
Morris, Captain Black) with Ürün Adı / Güncel Fiyat columns. The page repeats
the same prices in other lists and a loose-tobacco table, and an older TT group
list, so only the company tables are read. The full list added on 2026-12-31
has a Liste tarihi column and is skipped too: it repeats the company tables
under other spellings, so the same cigarette would be written twice.

The site keeps one article at this link and republishes it under a new date
(July 2025, February 2026 and October 2026 in the web archive), so the link
itself does not go stale. A table with an old and a new price column is read from the
new one; a cell with two prices is skipped.

Output: antalyahurses_YYYY-MM-DD.csv with product_name, price,
category_number, sub_category_number, in the data folder that mirrors this code
folder (InflationItems/Datas/02_Alcohol_Tobacco/AntalyaHurses). The codes come
from the group's coicop package: cigarettes get 0230101, the loose rolling
tobacco lines 0. If the day's file exists, nothing is fetched or written.
"""

import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402

DEFAULT_URL = "https://www.antalyahurses.com/guncel-zamli-sigara-fiyatlari/530457"
STORE = "AntalyaHurses"


def parse_price(text):
    # "120 ₺", "130 TL", "1.050" -> float; a cell with two prices ("130 TL → 140 TL") -> None
    values = {float(n.replace(".", "").replace(",", ".")) for n in re.findall(r"\d[\d.]*(?:,\d+)?", text)}
    return values.pop() if len(values) == 1 else None


def find_col(header, key):
    for i, h in enumerate(header):
        if key in h.lower():
            return i
    return None


def price_col(header):
    # After a price rise the article may show the old and the new price side by side.
    cols = [i for i, h in enumerate(header) if "fiyat" in h.lower()]
    if len(cols) > 1:
        cols = [i for i in cols if "güncel" in header[i].lower() or "yeni" in header[i].lower()]
        if len(cols) != 1:
            raise ValueError(f"Current price column unclear: {header}")
    return cols[0] if cols else None


def scrape(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [c.get_text(strip=True) for c in trs[0].find_all(["th", "td"])]
        # Only the company tables; the loose tobacco table is headed Marka / Gramaj
        # and the summary by group (2026-12-24) has price columns but no product.
        name_i = find_col(header, "ürün")
        if name_i is None or find_col(header, "tarih") is not None:
            continue
        price_i = price_col(header)
        if price_i is None:
            continue

        for tr in trs[1:]:
            cells = [c.get_text(strip=True) for c in tr.find_all(["td", "th"])]
            if len(cells) <= max(name_i, price_i):
                continue
            name = " ".join(cells[name_i].replace("\xa0", " ").split())
            rows.append((name, cells[price_i]))
    return rows


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    day, folder = daily.today(), daily.data_dir(__file__)
    if daily.existing(folder, day):
        print(f"Today's file exists, left as it is: {daily.existing(folder, day)}")
        return
    raw = scrape(url)

    rows, skipped = [], []
    for name, price_text in raw:
        price = parse_price(price_text)
        if price is None:
            skipped.append(f"{name}: {price_text}")
            continue
        # The article lists only cigarettes and loose tobacco.
        rows.append(coicop.row(name, price, "Sigara", STORE))

    if not rows:
        print("No prices found; CSV not written. Is the link a cigarette price article?")
        sys.exit(1)

    for r in rows:
        if r[3] == "0":
            print(f"No COICOP code for '{r[0]}', written with 0")

    path, count = daily.save(rows, folder, STORE, day)

    for line in skipped:
        print(f"Skipped, price not readable: {line}")
    print(f"Written: {count} products -> {path}")


if __name__ == "__main__":
    main()