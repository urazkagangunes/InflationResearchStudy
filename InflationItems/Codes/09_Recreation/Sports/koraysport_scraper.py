import csv
import logging
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://www.korayspor.com"

CATEGORIES = [
    {
        "url": "https://www.korayspor.com/vucut-gelistirme-urunleri/",
        "category_number": "09",
        "sub_category_number": "0922102"
    },
    {
        "url": "https://www.korayspor.com/pilates-yoga-urunleri/",
        "category_number": "09",
        "sub_category_number": "0922102"
    }
]

OUTPUT_DIR = (
    Path(__file__).resolve().parents[3]
    / "Datas"
    / "09_Recreation"
    / "Korayspor"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TODAY = datetime.now().strftime("%Y-%m-%d")
OUTPUT_FILE = OUTPUT_DIR / f"korayspor_{TODAY}.csv"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8"
}

CSV_COLUMNS = [
    "product_name",
    "price",
    "category_number",
    "sub_category_number",
    "product_url"
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def clean_price(price_text):
    price = price_text.replace("TL", "").replace("₺", "").strip()
    price = price.replace(" ", "")

    if "," in price:
        price = price.replace(".", "").replace(",", ".")

    return price


def scrape_category(session, category):
    url = category["url"]

    logging.info(f"Scraping category: {url}")

    try:
        response = session.get(
            url,
            headers=HEADERS,
            timeout=30
        )
        response.raise_for_status()

    except requests.RequestException as error:
        logging.error(f"Request failed: {error}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    cards = soup.select("li[data-productid]")

    logging.info(f"Found {len(cards)} product cards")

    products = []

    for card in cards:
        link = card.select_one("a[title][href]")
        brand = card.select_one(
            '[data-test-id^="product_card_name_"]'
        )
        description = card.select_one("h3")
        price_element = card.select_one(".sales-price")

        if not link or not price_element:
            continue

        brand_text = (
            brand.get_text(" ", strip=True)
            if brand else ""
        )

        description_text = (
            description.get_text(" ", strip=True)
            if description else ""
        )

        product_name = " ".join(
            part for part in [brand_text, description_text]
            if part
        )

        if not product_name:
            product_name = link.get("title", "").strip()

        price_text = price_element.get_text(" ", strip=True)
        price = clean_price(price_text)

        product_url = urljoin(
            BASE_URL,
            link["href"]
        )

        if not product_name or not price:
            continue

        products.append({
            "product_name": product_name,
            "price": price,
            "category_number": category["category_number"],
            "sub_category_number": category["sub_category_number"],
            "product_url": product_url
        })

    logging.info(f"Extracted {len(products)} products")

    return products


def save_to_csv(products):
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=CSV_COLUMNS
        )

        writer.writeheader()
        writer.writerows(products)

    logging.info(
        f"Saved {len(products)} products to {OUTPUT_FILE}"
    )


def main():
    all_products = []
    seen_urls = set()

    with requests.Session() as session:

        for category in CATEGORIES:
            products = scrape_category(session, category)

            for product in products:
                if product["product_url"] not in seen_urls:
                    seen_urls.add(product["product_url"])
                    all_products.append(product)

            time.sleep(2)

    if all_products:
        save_to_csv(all_products)
    else:
        logging.warning(
            "No products collected. Existing CSV was not overwritten."
        )

    logging.info(
        f"Scraping completed. Total unique products: {len(all_products)}"
    )


if __name__ == "__main__":
    main()
