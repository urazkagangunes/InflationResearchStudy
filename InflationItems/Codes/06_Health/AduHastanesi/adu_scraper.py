"""
Data Collection Engine - Doctor Consultation Price Indexation
Description: Extracts the private examination fees (Özel Muayene Ücretleri)
             of Aydın Adnan Menderes University Hospital, one row per branch.

Output: InflationItems/Datas/06_Health/AduHastanesi/adu_hospital_YYYY-MM-DD.csv
with product_name, price, category_number, sub_category_number.
"""

import csv
import re
import sys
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

STORE = "AduHastanesi"
MIN_ROWS = 50  # 69 branches in October 2026


def parse_price(raw_price):
    """'1.712,50 TL' -> 1712.5"""
    text = re.sub(r"[^\d.,]", "", raw_price)
    if "," in text:
        text = text.replace(".", "").replace(",", ".")
    elif re.search(r"\.\d{3}$", text):
        text = text.replace(".", "")
    try:
        return float(text)
    except ValueError:
        return None


def scrape_university_doctor_fees():
    """
    Connects to the hospital's patient guide registry, isolates the pricing tables,
    cleans the currency formatting into pure integers, and saves the output.
    """
    url = "https://hastane.adu.edu.tr/tr/ozel-muayene-ucretleri-48"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    scraped_data = []

    print("Initializing Data Collection Pipeline...")
    print(f"Step 1: Connecting to Official Registry -> {url}")

    try:
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code != 200:
            print(f"-> Execution anomaly: Received Status Code {response.status_code}. Terminating batch.")
            sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"-> Network request failed: {e}. Terminating pipeline.")
        sys.exit(1)

    soup = BeautifulSoup(response.content, "html.parser")
    print("Step 2: Parsing DOM Structures for Medical Branches...")

    # The prices are generally held in standard HTML table rows
    rows = soup.find_all("tr")
    processed_count = 0

    for row in rows:
        cols = row.find_all(["td", "th"])
        # Ensure the row has a pair: Service Name and Price
        if len(cols) >= 2:
            service_name = cols[0].text.replace("\n", "").strip()
            raw_price = cols[1].text.replace("\n", "").strip()

            # Filter Block: Verify this is a data row containing currency ("TL")
            if "TL" in raw_price.upper():
                price = parse_price(raw_price)
                if price and service_name:
                    scraped_data.append(coicop.row(service_name, price, "", STORE))
                    processed_count += 1

    if len(scraped_data) < MIN_ROWS:
        print(f"Pipeline Status: only {len(scraped_data)} branches matched the extraction criteria; CSV not written.")
        sys.exit(1)

    print(f"-> Extraction complete. Captured {processed_count} medical branches.")

    current_date = datetime.now().strftime("%Y-%m-%d")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    output_file = OUT_DIR / f"adu_hospital_{current_date}.csv"
    with open(output_file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(scraped_data)
    print(f"\nPipeline Status: Process Complete. Output saved successfully ({len(scraped_data)} entries).")
    print(f"Target Path: {output_file}")


if __name__ == "__main__":
    scrape_university_doctor_fees()