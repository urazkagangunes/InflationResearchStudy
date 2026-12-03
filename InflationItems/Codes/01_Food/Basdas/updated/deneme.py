import re
import sys
from pathlib import Path
from typing import Optional, List, Tuple

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Codes/01_Food
import coicop_food  # noqa: E402

BASE_URL = "https://basdasonline.com"
LIST_URL = f"{BASE_URL}/tab-lists.asp"
# Cikti: InflationItems/Datas/01_Food/Basdas/basdas_YYYY-MM-DD.csv (4 sutun)

_price_clean_re = re.compile(r"[^\d,\.]")


def parse_price(text: str) -> Optional[float]:
    if not text:
        return None

    t = _price_clean_re.sub("", text.strip())

    if "," in t and "." in t:
        t = t.replace(".", "").replace(",", ".")
    elif "," in t:
        t = t.replace(",", ".")

    try:
        return float(t)
    except ValueError:
        return None


def parse_products(html: str) -> List[Tuple[str, float]]:
    soup = BeautifulSoup(html, "html.parser")
    products: List[Tuple[str, float]] = []

    cards = soup.select(".urun-kutusu")

    for card in cards:
        name_el = card.select_one("h2 a.kutu-link")
        price_el = card.select_one("div.urun-fiyat span")

        if not name_el or not price_el:
            continue

        name = name_el.get_text(strip=True)
        price = parse_price(price_el.get_text(strip=True))

        if name and price is not None:
            products.append((name, price))

    return products


def main():
    s = requests.Session()
    s.headers.update({
        "User-Agent": "Mozilla/5.0",
        "Accept": "*/*",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": BASE_URL + "/",
        "Origin": BASE_URL,
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    })

    # Siteye ilk giriş
    s.get(BASE_URL + "/", timeout=20)

    all_rows: List[Tuple[str, float]] = []

    for gid in range(0, 101):
        try:
            r = s.post(LIST_URL, data={"grupID": str(gid)}, timeout=25)
            r.encoding = "utf-8"

            products = parse_products(r.text)

            if products:
                print(f"[OK] grupID={gid} → {len(products)} ürün")
                all_rows.extend(products)

        except Exception as e:
            print(f"[ERR] grupID={gid} → {e}")

    if not all_rows:
        print("Hiç ürün bulunamadı.")
        sys.exit(1)
    path, count = coicop_food.write_csv("Basdas", all_rows, prefix="basdas")

    print(f"\nCSV'ye yazıldı: {path}")
    print(f"Toplam bulunan satır: {len(all_rows)}, yazılan: {count}")


if __name__ == "__main__":
    main()
