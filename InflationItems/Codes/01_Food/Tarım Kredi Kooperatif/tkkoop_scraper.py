import asyncio
import re
import sys
from pathlib import Path

import aiohttp
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402

site = "https://www.tkkoop.com.tr"
base_url = site + "/arama?page={}"
campaign_url = site + "/haftalik-kampanyalar"
headers = {"User-Agent": "Mozilla/5.0"}

# Kasım 2026'dan beri site tam kataloğu göstermiyor: /arama, /urun-kategori/...
# ve /sitemap.xml ana sayfaya yönlendiriyor, ürün sayfalarında fiyat yok. Fiyatı
# görünen ürünler yalnızca ana sayfa (10) ve haftalık kampanyalar (~100).
# Katalog geri gelirse /arama sayfalaması kendiliğinden yeniden kullanılır.
CATALOG_PAGES = 205
MIN_CATALOG = 1000
MIN_CAMPAIGN = 50

semaphore = asyncio.Semaphore(10)


async def fetch(session, url):
    """Sayfanın HTML'i; hata ya da yönlendirmede (kaldırılmış sayfa) None."""
    async with semaphore:
        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=20),
                                   allow_redirects=False) as response:
                if response.status != 200:
                    print(f"Atlandı {url}: Status {response.status}")
                    return None
                print(f"Çekildi: {url}")
                return await response.text()
        except Exception as e:
            print(f"Hata {url}: {e}")
            return None


def parse_page(html, category=""):
    soup = BeautifulSoup(html, "html.parser")
    products = []

    for card in soup.select(".product-card"):
        link = card.select_one("a[title]")
        name_tag = card.select_one(".product-title")
        price_tag = card.select_one(".ss_urun52")

        if price_tag and (link or name_tag):
            # Kartın başlığı uzun adları "..." ile kısaltıyor; linkin title'ı tam ad
            name = (link.get("title") if link else "") or name_tag.get_text(strip=True)
            price = price_tag.get_text(strip=True).replace("TL", "").strip()
            products.append([name, price, category])

    return products


def campaign_links(html):
    soup = BeautifulSoup(html, "html.parser")
    links = {a["href"] for a in soup.find_all("a", href=True)
             if re.match(re.escape(campaign_url) + r"/[\w-]+$", a["href"])}
    return sorted(links)


async def main():
    connector = aiohttp.TCPConnector(limit=20)
    async with aiohttp.ClientSession(headers=headers, connector=connector) as session:
        all_products = []

        if await fetch(session, base_url.format(1)):
            minimum = MIN_CATALOG
            pages = await asyncio.gather(*(fetch(session, base_url.format(p))
                                           for p in range(1, CATALOG_PAGES)))
            for html in pages:
                if html:
                    all_products.extend(parse_page(html))
        else:
            print("Katalog (/arama) kapalı; ana sayfa ve haftalık kampanyalar çekiliyor.")
            minimum = MIN_CAMPAIGN
            home, campaigns = await asyncio.gather(fetch(session, site), fetch(session, campaign_url))
            if home:
                all_products.extend(parse_page(home))
            if campaigns:
                all_products.extend(parse_page(campaigns, "Haftalık kampanya"))
                extra = [u for u in campaign_links(campaigns) if u != campaign_url]
                for html in await asyncio.gather(*(fetch(session, u) for u in extra)):
                    if html:
                        all_products.extend(parse_page(html, "Haftalık kampanya"))

    print("Toplam ürün:", len(all_products))

    all_products.sort(key=lambda x: x[0].lower())

    # Ortak 4 sütunlu format: Datas/01_Food/Tarım Kredi Kooperatif/tarimkredi_YYYY-MM-DD.csv
    filename, count = coicop_food.write_csv("Tarım Kredi Kooperatif", all_products, prefix="tarimkredi")

    print(f"{filename} oluşturuldu ({count} ürün, alfabetik sıralı).")
    if count < minimum:
        # Site yine değişti: yazılan dosya eksik, runner bunu başarısız saymalı
        sys.exit(f"Yalnızca {count} ürün (en az {minimum} bekleniyordu); site yapısı değişmiş olabilir.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print("Hata oluştu:", e)
        sys.exit(1)
