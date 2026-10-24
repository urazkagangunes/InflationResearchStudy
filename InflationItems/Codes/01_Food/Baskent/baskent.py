import requests
from bs4 import BeautifulSoup
import csv
import os
import re
import time
from datetime import datetime

# 2026-10: site moved to Ticimax. Old URL /kategori/tum-urunler returns 404;
# listing is now /tum-urunler?sayfa=N and wraps around after the last page.
BASE_URL = "https://www.baskentmarket.com.tr"
LIST_URL = BASE_URL + "/tum-urunler"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}


def parse_price(text):
    # "₺1.032,50" -> 1032.5
    cleaned = re.sub(r"[^\d,.]", "", text)
    cleaned = cleaned.replace(".", "").replace(",", ".")
    try:
        return float(cleaned)
    except ValueError:
        return None


def get_page(session, page):
    answer = session.get(f"{LIST_URL}?sayfa={page}", headers=HEADERS, timeout=30)
    answer.raise_for_status()
    return answer.text


def scrape():
    print(f"--- Scraping started at {datetime.now()} ---")
    session = requests.Session()

    first = get_page(session, 1)
    match = re.search(r"totalPages\s*=\s*(\d+)", first)
    total_pages = int(match.group(1)) if match else 1

    all_data = {}
    for page in range(1, total_pages + 1):
        html = first if page == 1 else get_page(session, page)
        soup = BeautifulSoup(html, "html.parser")
        for product in soup.select("div.productItem"):
            name_tag = product.select_one(".productName")
            price_tag = product.select_one(".discountPrice") or product.select_one(".productPrice")
            if not name_tag or not price_tag:
                continue
            name = " ".join(name_tag.get_text(" ", strip=True).split())
            price = parse_price(price_tag.get_text(" ", strip=True))
            if name and price:
                all_data[name] = price
        time.sleep(0.5)

    # Path: InflationItems/Datas/01_Food/Baskent/
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    folder_path = os.path.join(base_dir, "Datas", "01_Food", "Baskent")
    os.makedirs(folder_path, exist_ok=True)

    today_str = datetime.now().strftime("%Y-%m-%d")
    file_path = os.path.join(folder_path, f"baskent_{today_str}.csv")

    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["product_name", "price"])
        for name, price in all_data.items():
            writer.writerow([name, f"{price:.2f}"])

    print(f"Success: {len(all_data)} items ({total_pages} pages) saved to: {file_path}")
    if not all_data:
        raise SystemExit(1)


if __name__ == "__main__":
    scrape()
