from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import csv
from datetime import date
from pathlib import Path

driver = webdriver.Safari()
URL = "https://www.ido.com.tr/tr/tarife/ucret-tarifesi"
print("Loading page...")
driver.get(URL)
try:
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )
    print("Tables loaded.")
except:
    print("Tables not found – page may have changed or is slow.")
    driver.quit()
    exit()

soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()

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
        writer.writerow(["product_name", "price"])
        writer.writerows(all_rows)
    print(f"Saved {len(all_rows)} rows to {filename}")
else:
    print("No rows extracted.")
