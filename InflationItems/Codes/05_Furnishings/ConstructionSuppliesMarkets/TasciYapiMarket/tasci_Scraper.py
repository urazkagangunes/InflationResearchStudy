import requests
from bs4 import BeautifulSoup
import csv
import time
import os
import sys
from datetime import datetime
from pathlib import Path
import random  # Added for the randomized sleep timer

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

# --- Path & Timestamp Configuration  ---
# 1. Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# 2. The data folder mirrors this code folder (InflationItems/Codes/... ->
#    InflationItems/Datas/...), so the path holds in any category layout.
_parts = script_dir.split(os.sep)
_root = _parts.index('InflationItems')
save_dir = os.sep.join(_parts[:_root + 1] + ['Datas'] + _parts[_root + 2:])

# 4. Create the directory if it doesn't exist
os.makedirs(save_dir, exist_ok=True)

# 5. Generate date and final filename
today_date = datetime.now().strftime('%Y-%m-%d')
csv_file_path = os.path.join(save_dir, f'tasciyapi_products_{today_date}.csv')

# --- Scraping Configuration ---
categories = [
    'alarm',
    'bahce-ve-balkon',
    'banyo',
    'beyaz-esya',
    'dekorasyon-ve-ev-gerecleri',
    'elektrik-ve-aydinlatma',
    'elektrikli-el-aletleri',
    'hirdavat-el-aletleri-ve-oto',
    'hobi-boyalari',
    'insaat-malzemeleri',
    'isitma-ve-sogutma',
    'kamp-kapcilik-malzemeleri',
    'kisisel-bakim-setleri',
    'mobilya',
    'mutfak',
    'temizlik',
    'tesisat-malzemesi'
]

# Upgraded headers to mimic a real browser closely
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1'
}

# Seconds before each new try. The site can be down for minutes: on 23 December 2026
# six pages were given up after a minute each and the day was saved 13 products short.
WAITS = (5, 15, 60, 120, 300)


def fetch(url):
    """The page's soup. Stops the run, without a CSV, if every attempt failed."""
    for wait in (*WAITS, None):
        try:
            response = session.get(url, timeout=15)
            if response.status_code == 200:
                response.encoding = 'utf-8'
                return BeautifulSoup(response.text, 'html.parser')
            error = f"status {response.status_code}"
        except requests.exceptions.RequestException as e:
            error = type(e).__name__
        if wait is None:
            print(f"Failed to scrape {url}: {error}. CSV not written.")
            sys.exit(1)
        print(f"{url}: {error}. Retrying in {wait} s...")
        time.sleep(wait)


def parse(products, category):
    rows = []
    for item in products:
        name_tag = item.find('h4')
        name = name_tag.text.strip() if name_tag else "Unknown Name"

        price_tag = item.find('span', class_='price-new')
        if not price_tag:
            price_tag = item.find('div', class_='price')

        clean_price = 0.0
        if price_tag:
            price_text = price_tag.text.replace('TL', '').strip()
            if price_text:
                try:
                    clean_price = float(price_text.replace('.', '').replace(',', '.'))
                except ValueError:
                    pass

        if clean_price > 0:
            rows.append(coicop.row(name, clean_price, category, "TasciYapiMarket"))
    return rows


# --- Execution ---
print(f"Data will be saved to: {csv_file_path}")

# Initialize a Session to maintain connection pooling and cookies
session = requests.Session()
session.headers.update(headers)

rows = []
for category in categories:
    offset = 0
    print(f"\n--- Starting category: {category} ---")

    while True:
        url = f"https://www.tasciyapi.com.tr/kategori/{category}"
        if offset:
            url += f"/sayfa/{offset}"
        print(f"Scraping: {url}")

        products = fetch(url).find_all('div', class_='product-item-container')
        if not products:
            print(f"End of category {category} reached.")
            break
        rows.extend(parse(products, category))
        offset += 15

        # Sleep between 2 to 5 seconds to mimic human browsing behavior
        time.sleep(random.uniform(2.0, 5.0))

if not rows:
    print("No products found; CSV not written.")
    sys.exit(1)

with open(csv_file_path, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(coicop.FIELDS)
    writer.writerows(rows)

print(f"\nScraping complete! {len(rows)} products saved to:\n{csv_file_path}")
