"""Alcohol prices from Aydın Havadisleri's price list page.

The page lists retail prices in tables: beer, raki, wine, vodka, gin, rum and
whisky, one table per heading.

Output: aydinhavadisleri_YYYY-MM-DD.csv with product_name, price,
category_number, sub_category_number, in the data folder that mirrors this
code folder (InflationItems/Datas/02_Alcohol_Tobacco/AydinHavadisleri). The
codes come from the group's coicop package, which reads the product name and
the table heading; gin, rum and the like get 0. If the day's file exists,
nothing is fetched or written.
"""

import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402

URL = "https://aydinhavadisleri.com/alkol-fiyatlari/"
STORE = "AydinHavadisleri"
# Brand only appears in the table heading for these tables
BRAND_PREFIXES = {"johnnie walker": "Johnnie Walker", "jack daniel": "Jack Daniel’s"}


def parse_price(text):
    # "125 TL", "132,50 TL", "1.039-1.050 TL" (a range: its midpoint) and
    # "123 TL + 2 TL depozito" (the deposit is refunded, so it is not counted)
    text = text.split("+")[0]
    numbers = re.findall(r"\d[\d.]*(?:,\d+)?", text)
    values = [float(n.replace(".", "").replace(",", ".")) for n in numbers]
    return round(sum(values) / len(values), 2) if values else None


def scrape():
    response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        heading = table.find_previous(["h2", "h3"])
        category = heading.get_text(strip=True) if heading else ""
        if "lik Alkol" in category:
            continue  # the 35'lik / 50'lik summaries repeat the same products

        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [c.get_text(strip=True) for c in trs[0].find_all(["th", "td"])]

        for tr in trs[1:]:
            cells = [c.get_text(strip=True) for c in tr.find_all(["td", "th"])]
            if len(cells) < 2:
                continue
            name = cells[0]
            for key, brand in BRAND_PREFIXES.items():
                if key in category.lower() and key not in name.lower():
                    name = f"{brand} {name}"
            # Three table shapes: product | volume | price, product | price with
            # the volume in the header, and product | one column per volume
            if len(cells) == 3 and header[1].lower().startswith("hacim"):
                pairs = [(cells[1], cells[2])]
            elif len(cells) == 2:
                m = re.search(r"\d+[,.]?\d*\s*cl", header[1])
                pairs = [(m.group(0) if m else "", cells[1])]
            else:
                pairs = [(vol, price) for vol, price in zip(header[1:], cells[1:])
                         if price not in ("–", "-", "")]
            for volume, price_text in pairs:
                rows.append((name, volume, price_text, category))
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