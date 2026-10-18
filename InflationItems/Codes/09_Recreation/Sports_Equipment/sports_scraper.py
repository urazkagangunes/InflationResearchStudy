
# Decathlon Sports Equipment Scraper
# Status: WORK IN PROGRESS
# TUFE Category: 0922102 - Home Fitness Equipment

#  Successfully connects to Decathlon.
#  Detects 40 product cards on the category page.
#  Initial price and product URL extraction implemented.

# Known issues:
#  Product name extraction needs improvement.
#  Currently extracts only 1 of the first 5 products.
#  Product selectors need further refinement.


import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://www.decathlon.com.tr"

CATEGORY_URL = (
    "https://www.decathlon.com.tr/"
    "ekipmanlar/evde-spor-aletleri"
)

CATEGORY_CODE = "0922102"

HEADERS = {
    "User-Agent": "SeniorProject401/0.1 (educational HTML inspection)"
}


def scrape_decathlon():
    response = requests.get(
        CATEGORY_URL,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    product_cards = soup.select(".dpb-listing-card")

    print(f"Product cards found: {len(product_cards)}")

    results = []

    for card in product_cards[:5]:

        name_element = card.select_one(".dpb-model-infos")

        price_element = card.select_one(".price-presentation")

        link_element = card.select_one("a[href]")

        if not name_element or not price_element:
            continue

        name = name_element.get_text(" ", strip=True)
        price = price_element.get_text(" ", strip=True)

        product_url = (
            urljoin(BASE_URL, link_element["href"])
            if link_element
            else None
        )

        results.append({
            "product_name": name,
            "price": price,
            "category_number": "09",
            "sub_category_number": CATEGORY_CODE,
            "product_url": product_url
        })

    return results


def main():
    print("Decathlon Sports Equipment Scraper")
    print("----------------------------------")

    products = scrape_decathlon()

    for index, product in enumerate(products, start=1):
        print(f"\nProduct {index}")
        print("Name:", product["product_name"])
        print("Price:", product["price"])
        print("URL:", product["product_url"])
        print("TÜFE Code:", product["sub_category_number"])

    print(f"\nTotal extracted: {len(products)}")


if __name__ == "__main__":
    main()
