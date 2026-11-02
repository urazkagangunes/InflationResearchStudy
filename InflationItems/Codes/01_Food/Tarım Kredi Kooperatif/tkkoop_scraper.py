import asyncio
import sys
from pathlib import Path

import aiohttp
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402

base_url = "https://www.tkkoop.com.tr/arama?page={}"
headers = {"User-Agent": "Mozilla/5.0"}

all_products = []
semaphore = asyncio.Semaphore(10)

async def fetch_page(session, page):
    url = base_url.format(page)
    async with semaphore:
        try:
            async with session.get(url, timeout=10) as response:
                if response.status != 200:
                    print(f"Hata {page}: Status {response.status}")
                    return None
                print(f"Çekildi: {page}")
                return await response.text()
        except Exception as e:
            print(f"Hata {page}: {e}")
            return None

def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")
    products = []

    for card in soup.select(".product-card"):
        name_tag = card.select_one(".product-title")
        price_tag = card.select_one(".ss_urun52")

        if name_tag and price_tag:
            name = name_tag.get("title") or name_tag.get_text(strip=True)
            price = price_tag.get_text(strip=True).replace("TL", "").strip()
            products.append([name, price])

    return products

async def main():
    connector = aiohttp.TCPConnector(limit=20)
    async with aiohttp.ClientSession(headers=headers, connector=connector) as session:

        tasks = [fetch_page(session, page) for page in range(1, 205)]
        pages = await asyncio.gather(*tasks)

        for html in pages:
            if html:
                products = parse_page(html)
                all_products.extend(products)

    print("Toplam ürün:", len(all_products))

    all_products.sort(key=lambda x: x[0].lower())

    if not all_products:
        sys.exit("Hiç ürün çekilemedi.")
    # Ortak 4 sütunlu format: Datas/01_Food/Tarım Kredi Kooperatif/tarimkredi_YYYY-MM-DD.csv
    filename, count = coicop_food.write_csv("Tarım Kredi Kooperatif", all_products, prefix="tarimkredi")

    print(f"{filename} oluşturuldu ({count} ürün, alfabetik sıralı).")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print("Hata oluştu:", e)
        sys.exit(1)
