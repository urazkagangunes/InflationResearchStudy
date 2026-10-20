from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import csv
from datetime import date
import re
from pathlib import Path
driver = webdriver.Safari()
URL = "https://sehirhatlari.istanbul/tr/ucret-tarifeleri"
print("Loading page...")
driver.get(URL)

try:
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )
    print("Tables loaded.")
except:
    print("Tables not found. The page may be empty or loading too slowly.")
    driver.quit()
    exit()

soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()

tables = soup.find_all("table")
print(f"Found {len(tables)} tables.")

FARE_TYPES = [
    "Tam (TL)",
    "Öğrenci 30 Yaş (TL)",
    "Öğrenci (TL)",
    "İndirimli (TL)",
]

def parse_price_values(text):
    text = text.replace("TL", "").replace("₺", "").replace(" ", "")
    values = []
    for part in text.split("/"):
        part = re.sub(r"[^0-9,.-]", "", part)
        if "," in part:
            part = part.replace(".", "").replace(",", ".")
        elif part.count(".") > 1:
            part = part.replace(".", "")
        try:
            price = float(part)
        except ValueError:
            continue
        if price > 0:
            values.append(price)
    return values

all_rows = []
section = "Merkez Hatlar"

for table in tables:
    active_spans = {}
    for row_index, tr in enumerate(table.find_all("tr")):
        cells = tr.find_all(["th", "td"], recursive=False)
        expanded = {}
        column = 0

        for cell in cells:
            while column in active_spans and active_spans[column][0] > row_index:
                expanded[column] = active_spans[column][1]
                column += 1
            text = " ".join(cell.get_text(" ", strip=True).split())
            rowspan = int(cell.get("rowspan", 1) or 1)
            colspan = int(cell.get("colspan", 1) or 1)
            for offset in range(colspan):
                expanded[column + offset] = text
                if rowspan > 1:
                    active_spans[column + offset] = (row_index + rowspan, text)
            column += colspan

        for span_column, (end_row, span_text) in list(active_spans.items()):
            if end_row > row_index:
                expanded.setdefault(span_column, span_text)
            else:
                del active_spans[span_column]

        if not expanded:
            continue
        row = [expanded.get(i, "") for i in range(max(expanded) + 1)]
        row_text = " ".join(row)
        lower_cells = [cell.casefold() for cell in row]
        is_fare_header = sum(any(label in cell for label in ("tam", "öğrenci", "indirimli")) for cell in lower_cells) >= 2
        if "adalar hattı" in row_text.casefold():
            section = "Adalar Hattı"
        elif row[0].strip().casefold() == "aktarma" and is_fare_header:
            section = "Aktarma"
        elif "merkez hatlar" in row_text.casefold():
            section = "Merkez Hatlar"
        if is_fare_header:
            continue
        if not row[0] or "istanbul kart" in row[0].casefold() or "adakartsız/adakartlı" in row[0].casefold():
            continue
        if "diğer toplu ulaşım araçlarını" in row[0].casefold():
            continue

        route = row[0]
        if route.casefold().startswith("3 iskeleden") or route.casefold().startswith("(adalar hariç)"):
            continue
        if route.casefold().startswith("uğramalı hatlar"):
            route = "UĞRAMALI HATLAR *"

        fare_cells = row[1:1 + len(FARE_TYPES)]
        for fare_index, fare_cell in enumerate(fare_cells):
            prices = parse_price_values(fare_cell)
            if not prices:
                continue
            fare_type = FARE_TYPES[fare_index]
            if len(prices) == 1:
                all_rows.append([f"{section} | {route} | {fare_type}", prices[0]])
            else:
                for qualifier, price in zip(("Adakartsız", "Adakartlı"), prices):
                    all_rows.append([f"{section} | {route} | {fare_type} | {qualifier}", price])

unique_rows = []
seen_rows = set()
for row in all_rows:
    key = (row[0], row[1])
    if key not in seen_rows:
        seen_rows.add(key)
        unique_rows.append(row)
all_rows = unique_rows

if all_rows:
    output_dir = (Path(__file__).resolve().parents[4] / "Datas" / "07_Transport" / "PublicTransportation" / "Boat")
    output_dir.mkdir(parents=True, exist_ok=True)
    filename = output_dir / f"sehirhatlari_fares_{date.today():%Y-%m-%d}.csv"
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["product_name", "price"])
        writer.writerows(all_rows)
    print(f"Saved {len(all_rows)} rows to {filename}")
else:
    print("No data extracted.")