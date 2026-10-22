from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import csv
from datetime import date
from pathlib import Path

URL = "https://www.ido.com.tr/tr/tarife/ucret-tarifesi"
print("Loading page...")

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        response = page.goto(URL, wait_until="domcontentloaded", timeout=45000)
        if response is not None and response.status >= 400:
            raise RuntimeError(f"Fare page returned HTTP {response.status}")
        page.wait_for_selector("table", timeout=30000)
        page_html = page.content()
        browser.close()
except Exception as error:
    print(f"Could not load the fare tables: {error}")
    raise SystemExit(1)

soup = BeautifulSoup(page_html, "html.parser")
print("Tables loaded.")
tables = soup.find_all("table")
print(f"Found {len(tables)} tables.")

all_rows = []
for table in tables:
    for tr in table.find_all("tr"):
        cols = tr.find_all(["td"])
        if len(cols) >= 2:
            col1 = " ".join(cols[0].get_text(strip=True).split())
            col2 = " ".join(cols[1].get_text(strip=True).split())
            col2 = col2.replace(" ", "").replace("TL", "").replace("₺", "")
            if "," in col2:
                col2 = col2.replace(".", "").replace(",", ".")
            elif col2.count(".") > 1:
                col2 = col2.replace(".", "")
            try:
                price = float(col2)
            except ValueError:
                continue
            if col1 and price > 0:
                all_rows.append([col1, price])

if all_rows:
    output_dir = (Path(__file__).resolve().parents[4] / "Datas" / "07_Transport" / "PublicTransportation" / "Ferry")
    output_dir.mkdir(parents=True, exist_ok=True)
    filename = output_dir / f"ido_fares_{date.today():%Y-%m-%d}.csv"
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])
        writer.writerows([list(row) + ["07", "0734001"] for row in all_rows])
    print(f"Saved {len(all_rows)} rows to {filename}")
else:
    print("No rows extracted.")
