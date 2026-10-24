"""
Arden Market scraper (requests).

2026-10: the old Selenium version needed a real display (xvfb) and a location
popup, and failed every night on the server. Category pages are server-rendered
Magento, so plain HTTP is enough: ?p=N pages the main list, and a page past the
end repeats the last page.

Output: InflationItems/Datas/01_Food/Arden/arden_urunler_YYYY-MM-DD.csv
"""
import csv
import os
import re
import sys
import time
from datetime import datetime

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
PAGE_DELAY = 0.5
MAX_PAGES = 200

KATEGORILER = [
    "https://ardenmarket.com.tr/et-ve-tavuk.html",
    "https://ardenmarket.com.tr/meyve-ve-sebze.html",
    "https://ardenmarket.com.tr/kahvaltilik.html",
    "https://ardenmarket.com.tr/sut-urunleri.html",
    "https://ardenmarket.com.tr/temel-gida.html",
    "https://ardenmarket.com.tr/dondurulmus-urunler.html",
    "https://ardenmarket.com.tr/unlu-mamul-tatli.html",
    "https://ardenmarket.com.tr/dondurma.html",
    "https://ardenmarket.com.tr/atistirmalik.html",
    "https://ardenmarket.com.tr/icecekler.html",
    "https://ardenmarket.com.tr/temizlik-urunleri.html",
    "https://ardenmarket.com.tr/kisisel-bakim.html",
    "https://ardenmarket.com.tr/bebek.html",
    "https://ardenmarket.com.tr/evcil-hayvan-urunleri.html",
]

DATA_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),
    "Datas", "01_Food", "Arden",
)


def fiyat_oku(urun):
    # Magento puts the final (discounted) price in data-price-amount
    tag = urun.select_one(".price-final_price [data-price-amount]") or urun.select_one("[data-price-amount]")
    if tag:
        try:
            return float(tag["data-price-amount"])
        except (KeyError, ValueError):
            pass
    tag = urun.select_one(".price")
    if not tag:
        return None
    temiz = re.sub(r"[^\d,.]", "", tag.get_text()).replace(".", "").replace(",", ".")
    try:
        return float(temiz)
    except ValueError:
        return None


def sayfa_urunleri(session, url):
    r = session.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    urunler = []
    # Only the main listing; the "widget-product-grid" block repeats on every page
    for urun in soup.select("ol.products.list.items > li.product-item"):
        link = urun.select_one("a.product-item-link")
        fiyat = fiyat_oku(urun)
        if not link or fiyat is None:
            continue
        urunler.append({
            "product_name": " ".join(link.get_text(" ", strip=True).split()),
            "price": fiyat,
            "link": link.get("href", ""),
        })
    return urunler


def kategori_isle(session, kategori_url):
    kategori = kategori_url.rstrip("/").split("/")[-1].replace(".html", "").replace("-", " ").title()
    toplanan = []
    onceki = None
    for p in range(1, MAX_PAGES + 1):
        urunler = sayfa_urunleri(session, f"{kategori_url}?p={p}")
        linkler = [u["link"] for u in urunler]
        if not urunler or linkler == onceki:
            break
        onceki = linkler
        for u in urunler:
            u["category"] = kategori
        toplanan.extend(urunler)
        time.sleep(PAGE_DELAY)
    print(f"{kategori}: {len(toplanan)} ürün ({p - 1} sayfa)")
    return toplanan


def main():
    session = requests.Session()
    tum_urunler = {}
    for kategori_url in KATEGORILER:
        try:
            for u in kategori_isle(session, kategori_url):
                tum_urunler.setdefault(u["link"], u)
        except requests.RequestException as e:
            print(f"!! {kategori_url} alınamadı: {e}")

    if not tum_urunler:
        print("Hiç ürün çekilemedi.")
        sys.exit(1)

    os.makedirs(DATA_DIR, exist_ok=True)
    tarih = datetime.now().strftime("%Y-%m-%d")
    dosya_adi = os.path.join(DATA_DIR, f"arden_urunler_{tarih}.csv")
    with open(dosya_adi, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["product_name", "price", "category", "link"])
        writer.writeheader()
        for u in tum_urunler.values():
            writer.writerow({**u, "price": f"{u['price']:.2f}"})

    print(f"TOPLAM ÜRÜN: {len(tum_urunler)} -> {dosya_adi}")


if __name__ == "__main__":
    main()
