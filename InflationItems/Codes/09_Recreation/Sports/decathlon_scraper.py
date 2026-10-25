import csv
import re
import time
import logging

from pathlib import Path
from datetime import datetime
from decimal import Decimal, InvalidOperation
from urllib.parse import urljoin, urlsplit, urlunsplit

import requests
from bs4 import BeautifulSoup


# ==========================================
# CONFIGURATION
# ==========================================

BASE_URL = "https://www.decathlon.com.tr"

CATEGORY_URL = (
    "https://www.decathlon.com.tr/"
    "ekipmanlar/evde-spor-aletleri"
)

CATEGORY_NUMBER = "09"
CATEGORY_CODE = "0922102"

PAGE_SIZE = 40
MAX_PAGES = 56
REQUEST_DELAY = 2

HEADERS = {
    "User-Agent": "DecathlonPriceScraper/1.0"
}

CSV_COLUMNS = [
    "product_name",
    "price",
    "category_number",
    "sub_category_number"
]

SCRIPT_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = (
    SCRIPT_DIR.parent.parent.parent
    / "Datas"
    / "09_Recreation"
    / "Decathlon"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = (
    OUTPUT_DIR
    / f"decathlon_{datetime.now():%Y-%m-%d}.csv"
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("decathlon")


# ==========================================
# PRICE NORMALIZATION
# ==========================================

def normalize_price(price_text):

    if not price_text:
        return None

    match = re.search(
        r"₺\s*([\d.,]+)",
        price_text
    )

    if not match:
        return None

    raw_price = match.group(1)

    raw_price = raw_price.replace(".", "")
    raw_price = raw_price.replace(",", ".")

    try:
        price = Decimal(raw_price)

        if price < 0:
            return None

        return f"{price:.2f}"

    except InvalidOperation:
        return None


# ==========================================
# PRODUCT EXTRACTION
# ==========================================

def extract_product(card):

    name_element = card.select_one("h2")

    if not name_element:
        return None

    name = name_element.get_text(" ", strip=True)

    if not name:
        return None

    link_element = name_element.select_one("a[href]")

    if not link_element:
        link_element = card.select_one("a[href]")

    if not link_element:
        return None

    product_url = urljoin(
        BASE_URL,
        link_element["href"]
    )

    current_price_label = card.find(
        "span",
        class_="sr-only",
        string=lambda text: (
            text is not None
            and "Güncel fiyat" in text
        )
    )

    if not current_price_label:
        return None

    price_container = current_price_label.parent

    price_text = price_container.get_text(
        " ",
        strip=True
    )

    price = normalize_price(price_text)

    if price is None:
        return None

    return {
        "product_name": name,
        "price": price,
        "category_number": CATEGORY_NUMBER,
        "sub_category_number": CATEGORY_CODE,
        "_product_url": product_url
    }


# ==========================================
# FETCH PAGE
# ==========================================

def fetch_page(session, page_number):

    offset = (page_number - 1) * PAGE_SIZE

    params = {
        "from": offset,
        "size": PAGE_SIZE
    }

    logger.info(
        "Fetching page %s/%s | Offset: %s",
        page_number,
        MAX_PAGES,
        offset
    )

    try:
        response = session.get(
            CATEGORY_URL,
            params=params,
            timeout=30
        )

        logger.info(
            "HTTP %s | %s",
            response.status_code,
            response.url
        )

        if response.status_code in (403, 429):
            logger.error(
                "Access restricted by website. Stopping."
            )
            return None

        response.raise_for_status()

    except requests.RequestException as error:

        logger.error(
            "Request failed: %s",
            error
        )

        return None

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    product_cards = soup.select(".product-card")

    logger.info(
        "Product cards found: %s",
        len(product_cards)
    )

    products = []

    for card in product_cards:

        product = extract_product(card)

        if product:
            products.append(product)

    logger.info(
        "Products extracted: %s",
        len(products)
    )

    return products


# ==========================================
# PRODUCT IDENTIFICATION
# ==========================================

def product_key(product):

    # Preserve product variations by including
    # the complete product name in the key.

    product_url = product["_product_url"]

    parsed_url = urlsplit(product_url)

    base_product_url = urlunsplit((
        parsed_url.scheme,
        parsed_url.netloc,
        parsed_url.path,
        "",
        ""
    ))

    return (
        base_product_url,
        product["product_name"].strip().casefold()
    )


# ==========================================
# CSV EXPORT
# ==========================================

def save_csv(products):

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

        for product in products:

            writer.writerow({
                column: product[column]
                for column in CSV_COLUMNS
            })

    logger.info(
        "CSV saved: %s",
        OUTPUT_FILE
    )


# ==========================================
# SCRAPE ALL PAGES
# ==========================================

def scrape_all_pages():

    all_products = []
    seen_products = set()
    previous_page_keys = None

    session = requests.Session()
    session.headers.update(HEADERS)

    try:

        for page_number in range(1, MAX_PAGES + 1):

            products = fetch_page(
                session,
                page_number
            )

            if products is None:

                logger.warning(
                    "Stopping because page %s could not be fetched.",
                    page_number
                )

                break

            if not products:

                logger.info(
                    "No products found on page %s. Stopping.",
                    page_number
                )

                break

            current_page_keys = {
                product_key(product)
                for product in products
            }

            if current_page_keys == previous_page_keys:

                logger.warning(
                    "Page %s repeats the previous page. "
                    "Stopping pagination.",
                    page_number
                )

                break

            previous_page_keys = current_page_keys

            new_products = 0

            for product in products:

                key = product_key(product)

                if key in seen_products:
                    continue

                seen_products.add(key)
                all_products.append(product)

                new_products += 1

            logger.info(
                "Page %s completed | New: %s | Total: %s",
                page_number,
                new_products,
                len(all_products)
            )

            if new_products == 0:

                logger.warning(
                    "No new products on page %s. Stopping.",
                    page_number
                )

                break

            # Save progress after each page.
            save_csv(all_products)

            if len(products) < PAGE_SIZE:

                logger.info(
                    "Page %s contains fewer than %s products. "
                    "Likely final page.",
                    page_number,
                    PAGE_SIZE
                )

                break

            if page_number < MAX_PAGES:
                time.sleep(REQUEST_DELAY)

    finally:
        session.close()

    return all_products


# ==========================================
# MAIN
# ==========================================

def main():

    logger.info("Decathlon Scraper Started")
    logger.info("Category: %s", CATEGORY_CODE)
    logger.info("Maximum pages: %s", MAX_PAGES)

    products = scrape_all_pages()

    logger.info("----------------------------------")
    logger.info("Scraping finished")
    logger.info("Total unique products: %s", len(products))
    logger.info("Output file: %s", OUTPUT_FILE)


if __name__ == "__main__":
    main()