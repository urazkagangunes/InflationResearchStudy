"""Alcohol prices from PiyasaDetay's price list pages.

The site has one page per category (whisky, raki, vodka, beer, wine, tequila,
gin, liqueur, rum, sparkling wine, cognac), each with a Marka / Urun / Hacim /
Liste fiyati table (Guncel fiyat until 16 November 2026). The sparkling wine
and cognac pages name brand and product in one Urun / Seri column. Since 20 November the whisky page has a
wide table instead: one product per row and one column per volume.

Output: piyasadetay_YYYY-MM-DD.csv with product_name, price, category_number,
sub_category_number, in the data folder that mirrors this code folder
(InflationItems/Datas/02_Alcohol_Tobacco/PiyasaDetay). The codes come from the
group's coicop package, which reads the product name and the page's category;
categories without a basket item get 0. If the day's file exists, nothing is
fetched or written; if a category page fails or has no price table, nothing is
written either, so the next run tries the whole day again.
"""

import re
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402

BASE = "https://piyasadetay.com/alkol-fiyatlari/"
CATEGORIES = {
    "viski-fiyatlari": "Viski",
    "raki-fiyatlari": "Rakı",
    "votka-fiyatlari": "Votka",
    "bira-fiyatlari": "Bira",
    "sarap-fiyatlari": "Şarap",
    "tekila-fiyatlari": "Tekila",
    "cin-fiyatlari": "Cin",
    "likor-fiyatlari": "Likör",
    "rom-fiyatlari": "Rom",
    "sampanya-fiyatlari": "Şampanya",
    "konyak-fiyatlari": "Konyak",
}
STORE = "PiyasaDetay"
VOLUME_HEADER = re.compile(r"\d+(?:[.,]\d+)?\s*(?:cl|ml|lt?)", re.I)


def parse_price(text):
    # "1.150 TL", "132,50 TL" -> float
    numbers = re.findall(r"\d[\d.]*(?:,\d+)?", text)
    values = [float(n.replace(".", "").replace(",", ".")) for n in numbers]
    return round(sum(values) / len(values), 2) if values else None


def find_col(header, *keys):
    for i, h in enumerate(header):
        # Python lowers "İ" to two characters, so "FİYAT" would not match.
        if any(k in h.replace("İ", "i").lower() for k in keys):
            return i
    return None


def scrape_category(slug, category):
    url = BASE + slug + "/"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [c.get_text(strip=True) for c in trs[0].find_all(["th", "td"])]
        volume_cols = {i: h for i, h in enumerate(header) if VOLUME_HEADER.fullmatch(h)}
        if volume_cols:
            for tr in trs[1:]:
                # Cells also show the price per cl in <small>.
                for note in tr.find_all("small"):
                    note.decompose()
                cells = tr.find_all(["td", "th"])
                if len(cells) != len(header):
                    continue
                name = cells[0].get_text(" ", strip=True)
                for i, volume in volume_cols.items():
                    price = cells[i].get_text(" ", strip=True)
                    if re.search(r"\d", price):
                        rows.append(("", name, volume, price, category))
            continue
        brand_i = find_col(header, "marka")
        product_i = find_col(header, "ürün")
        volume_i = find_col(header, "hacim")
        price_i = find_col(header, "güncel", "liste fiyat")
        # Skip other tables on the page (e.g. the 5-year history table)
        if brand_i is None and find_col(header[:1], "ürün / seri") == 0:
            brand_i, product_i, price_i = 0, None, find_col(header, "fiyat")
        if None in (brand_i, volume_i, price_i):
            continue

        for tr in trs[1:]:
            # Product cells carry editorial notes in <small> ("Önceki liste fiyatı; ...").
            for note in tr.find_all("small"):
                note.decompose()
            cells = [c.get_text(strip=True) for c in tr.find_all(["td", "th"])]
            if len(cells) <= max(brand_i, volume_i, price_i):
                continue
            product = cells[product_i] if product_i is not None else ""
            rows.append((cells[brand_i], product, cells[volume_i],
                         cells[price_i], category))
    return rows


def main():
    day, folder = daily.today(), daily.data_dir(__file__)
    if daily.existing(folder, day):
        print(f"Today's file exists, left as it is: {daily.existing(folder, day)}")
        return
    raw = []
    for slug, category in CATEGORIES.items():
        try:
            found = scrape_category(slug, category)
        except requests.RequestException as e:
            # A partial file would stand for the whole day and stop the afternoon retry.
            print(f"Category {category} failed: {e}; CSV not written.")
            sys.exit(1)
        if not found:
            print(f"Category {category}: no price table, the page may have changed; CSV not written.")
            sys.exit(1)
        print(f"{category}: {len(found)} rows")
        raw.extend(found)
        time.sleep(1)  # be polite to the site

    rows, skipped, unmapped = [], [], {}
    for brand, product, volume, price_text, category in raw:
        price = parse_price(price_text)
        if price is None:
            skipped.append(f"{brand} {product} {volume}: {price_text}")
            continue
        # The same product comes in several volumes, so the volume is part of the name
        product_name = " ".join(f"{brand} {product} {volume}".split())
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