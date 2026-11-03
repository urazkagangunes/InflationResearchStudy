# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 22:48:30 2026

@author: orenl
"""

# -*- coding: utf-8 -*-
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

BASE_URL = "https://hancivata.com/"
# The site moved to a new shop on 2026-11-01 whose category pages are mostly
# empty; the empty search lists the whole catalogue.
SEARCH_URL = BASE_URL + "index.php?route=product/search&search=&limit=100"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/145.0.0.0 Safari/537.36"
    )
}
SLEEP_SECONDS = 0.4


def get_session():
    s = requests.Session()
    s.headers.update(HEADERS)
    return s


def get_soup(session, url):
    r = session.get(url, timeout=30)
    r.raise_for_status()
    return BeautifulSoup(r.text, "lxml")


def clean_text(text):
    return re.sub(r"\s+", " ", text or "").strip()


def get_total_pages(soup):
    text = clean_text(soup.get_text(" ", strip=True))
    m = re.search(r"toplam:\s*\d+\s*\((\d+)\s*Sayfa\)", text, flags=re.I)
    if m:
        return int(m.group(1))
    return 1


def get_total_products(soup):
    text = clean_text(soup.get_text(" ", strip=True))
    m = re.search(r"toplam:\s*(\d+)", text, flags=re.I)
    if m:
        return int(m.group(1))
    return None


def extract_price(text):
    prices = re.findall(r"\d{1,3}(?:\.\d{3})*,\d{2}\s*TL", text, flags=re.I)
    if prices:
        return prices[0].replace(" ", "")
    return ""


def parse_products(soup):
    products = []

    for card in soup.select("div.main-products-wrapper div.product-layout"):
        a = card.select_one(".name a")
        # price-new is the discounted price paid; price-old is the list price
        # and price-tax the price without VAT.
        price_el = card.select_one(".price-new") or card.select_one(".price-normal")
        if not a or not price_el:
            continue

        product_name = clean_text(a.get_text(" ", strip=True))
        fiyat = extract_price(price_el.get_text(" ", strip=True))
        if not product_name or not fiyat:
            continue

        products.append({
            "urun_id": card.get("data-product-id", ""),
            # The central inflation script reads only product_name and price columns.
            "product_name": product_name,
            "price": fiyat,
            "urun_url": urljoin(BASE_URL, a.get("href", "")),
        })

    return products


def scrape_search(session):
    first_soup = get_soup(session, SEARCH_URL)
    total_pages = get_total_pages(first_soup)
    total_products = get_total_products(first_soup)

    print(f"Beklenen toplam ürün: {total_products}")
    print(f"Toplam sayfa: {total_pages}")

    rows = []

    for page in range(1, total_pages + 1):
        soup = first_soup if page == 1 else get_soup(session, f"{SEARCH_URL}&page={page}")

        products = parse_products(soup)
        print(f"  Sayfa: {page} | ürün: {len(products)}")

        rows.extend(products)
        time.sleep(SLEEP_SECONDS)

    return rows, total_products


def main():
    session = get_session()

    today = datetime.now().strftime("%Y-%m-%d")
    # The data folder mirrors this code folder (InflationItems/Codes/... ->
    # InflationItems/Datas/...); the control file stays next to the code.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parts = script_dir.split(os.sep)
    root = parts.index("InflationItems")
    data_dir = os.sep.join(parts[:root + 1] + ["Datas"] + parts[root + 2:])
    checkpoint_dir = os.path.join(script_dir, "checkpoints")
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(checkpoint_dir, exist_ok=True)
    file_name = os.path.join(data_dir, f"han_civata_{today}.csv")
    kontrol_name = os.path.join(checkpoint_dir, f"han_civata_kontrol_{today}.csv")

    rows, expected_total = scrape_search(session)

    df = pd.DataFrame(rows, columns=["urun_id", "product_name", "price", "urun_url"])
    df.drop_duplicates(subset=["urun_id"], inplace=True)

    # Products carry no site category any more, so only name rules can code them.
    if not df.empty:
        out = pd.DataFrame(
            [coicop.row(r["product_name"], r["price"], "", "HanCivata") for r in df.to_dict("records")],
            columns=coicop.FIELDS,
        )
        out.to_csv(file_name, index=False, encoding="utf-8-sig")

    pd.DataFrame([{
        "kaynak": SEARCH_URL,
        "beklenen_toplam_urun": expected_total,
        "cekilen_urun_sayisi": len(df),
    }]).to_csv(kontrol_name, index=False, encoding="utf-8-sig")

    print(f"\nİşlem Tamamlandı! {len(df)} ürün")
    print(f"Ana dosya: {file_name}")
    print(f"Kontrol dosyası: {kontrol_name}")


if __name__ == "__main__":
    main()
