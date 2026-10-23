from pathlib import Path
import csv
import datetime
import os
import time
import requests

month = datetime.date.today().month
day = datetime.date.today().day

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://www.beymen.com/tr"
}

session = requests.Session()
session.headers.update(headers)

total_data = []
seen_product_ids = set()
page = 1
max_retries = 3

while True:
    data = None
    for attempt in range(1, max_retries + 1):
        try:
            response = session.get(
                f"https://www.beymen.com/tr/Product/GetFilteredProductList_V2"
                f"?currentFacets=marka_3,cinsiyet_6,alt-kategori_564,urun-cesidi_4,renk_23,surdurulebilir-urunler_81,koleksiyon-adi_72,fiyat_26,urun-ailesi_67"
                f"&urunSayisi=48&categoryId=30894&includeFacets=&includeDocuments=true"
                f"&currentScrollCount=1&siralama=akillisiralama&sayfa={page}",
                timeout=35
            )
            response.raise_for_status()
            data = response.json()
            break
        except (requests.exceptions.Timeout, requests.exceptions.RequestException) as e:
            if attempt < max_retries:
                print(f"[Beymen] Warning: attempt {attempt}/{max_retries} failed on page {page} ({e}), retrying in 3s...")
                time.sleep(3)
            else:
                print(f"[Beymen] Error: all {max_retries} attempts failed on page {page}: {e}")
                data = None
        except ValueError as e:
            print(f"[Beymen] JSON parsing error on page {page}: {e}")
            data = None
            break

    if data is None:
        print(f"[Beymen] Stopping pagination at page {page}")
        break

    products = data.get("Data", {}).get("ProductListingItemList", [])
    if not products:
        break

    new_items = 0
    for item in products:
        pid = item.get("ProductId")
        if pid in seen_product_ids:
            continue
        seen_product_ids.add(pid)

        brand = item.get("BrandName", "")
        name = item.get("DisplayName", "")
        price = item.get("ActualPrice", "")
        total_data.append([f"{brand} {name}".strip(), price])
        new_items += 1

    if page % 10 == 0 or page == 1:
        print(f"[Beymen] Page {page}: {new_items} new items (Total collected: {len(total_data)})")

    if new_items == 0:
        break

    page += 1
    time.sleep(0.15)

# --- Output directory setup ---
_THIS_DIR = Path(__file__).resolve()
_PROJECT_ROOT = next((p for p in _THIS_DIR.parents if (p / ".git").exists() or (p / "requirements.txt").exists()), _THIS_DIR.parents[5])
out_dir = os.path.join(_PROJECT_ROOT, "InflationItems", "Datas", "13_Personal_Care", "Cosmetics", "BeymenBeauty")
os.makedirs(out_dir, exist_ok=True)

_today_str = datetime.date.today().strftime("%Y-%m-%d")
csv_name = os.path.join(out_dir, f"beymen_beauty_{_today_str}.csv")

with open(csv_name, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["product_name", "price"])
    writer.writerows(total_data)

print(f"[Beymen] Successfully saved {len(total_data)} products → {csv_name}")
