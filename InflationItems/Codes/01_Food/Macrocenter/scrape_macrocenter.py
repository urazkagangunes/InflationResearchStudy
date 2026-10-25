import requests
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402


# ─────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────
BASE_URL = "https://www.macrocenter.com.tr/rest/products/search"
PAGE_SIZE = 100
MAX_WORKERS = 5

# Cikti: InflationItems/Datas/01_Food/Macrocenter/macrocenter_prices_YYYY-MM-DD.csv (coicop_food formati)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json",
    "Referer": "https://www.macrocenter.com.tr/",
}

# ─────────────────────────────────────────
# KATEGORİ ID → ANA KATEGORİ ADI EŞLEMESİ
# ─────────────────────────────────────────
CATEGORIES = {
    # category_id : "Ana Kategori Adı"
    30000000071332 : "Meyve & Sebze",
    30000000071351 : "Süt Ürünleri & Kahvaltılık",
    30000000070965 : "Et & Tavuk & Balık",
    30000000071031 : "Temel Gıda",
    30000000070760 : "Atıştırmalık",
    30000000071352 : "Dondurma",
    30000000070802 : "İçecek",
    30000000071422 : "Unlu Mamul & Tatlı",
    30000000071209 : "Homemade by Macrocenter",
    30000000071219 : "Temizlik",
    30000000071625 : "Kozmetik",
    30000000071280 : "Bebek Ürünleri",
    30000000071467 : "Ev & Yaşam & Evcil Hayvan",
    30000000071325 : "Çiçek & Bahçe",
    30000000070871 : "Elektronik",
}


def fetch_page(category_id, page):
    """Tek bir sayfa çeker."""
    params = {
        "category-id": category_id,
        "page-size": PAGE_SIZE,
        "page": page,
    }
    try:
        resp = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=15)
        resp.raise_for_status()
        return resp.json().get("data", {})
    except Exception as e:
        print(f"  ! Sayfa hatası (kategori={category_id}, sayfa={page}): {e}")
        return {}


def parse_product(item, category_name):
    """Ham JSON'dan temiz ürün dict'i üretir."""
    shown_price = item.get("shownPrice", 0)
    regular_price = item.get("regularPrice", 0)
    return {
        "Category": category_name,           # Ana kategori adı
        "Subcategory": item.get("category", {}).get("name", ""),  # Alt kategori ayrı sütunda
        "Name": item.get("name", ""),
        "Brand": item.get("brand", {}).get("name", ""),
        "SKU": item.get("sku", ""),
        "Price": round(shown_price / 100, 2),
        "RegularPrice": round(regular_price / 100, 2),
        "DiscountRate": item.get("discountRate", 0),
        "UnitPrice": item.get("unitPrice", ""),
        "Status": item.get("status", ""),
        "Date": time.strftime("%Y-%m-%d"),
    }


def scrape_category(args):
    """Bir kategorinin tüm sayfalarını çeker."""
    category_id, category_name = args
    print(f"  -> Basladi: {category_name} (ID: {category_id})")

    first_page = fetch_page(category_id, 0)
    if not first_page:
        return []

    page_count = first_page.get("pageCount", 1)
    items = first_page.get("storeProductInfos", [])
    products = [parse_product(item, category_name) for item in items]

    for page in range(1, page_count):
        page_data = fetch_page(category_id, page)
        page_items = page_data.get("storeProductInfos", [])
        products.extend([parse_product(item, category_name) for item in page_items])
        time.sleep(0.1)

    print(f"  OK {category_name}: {len(products)} urun ({page_count} sayfa)")
    return products


def main():
    if not CATEGORIES:
        print("HATA: CATEGORIES dict bos. ID ve isimleri doldur.")
        return

    print(f"Toplam {len(CATEGORIES)} kategori taranacak ({MAX_WORKERS} paralel).")

    all_products = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {
            executor.submit(scrape_category, (cid, name)): name
            for cid, name in CATEGORIES.items()
        }
        for future in as_completed(futures):
            try:
                all_products.extend(future.result())
            except Exception as e:
                print(f"  ! Worker hatasi: {e}")

    if all_products:
        rows = ((p["Name"], p["Price"], f"{p['Category']} > {p['Subcategory']}") for p in all_products)
        path, count = coicop_food.write_csv("Macrocenter", rows, prefix="macrocenter_prices")
        print(f"\nTamamlandi! {count} urun -> {path}")
    else:
        print("Hic urun bulunamadi.")
        sys.exit(1)

if __name__ == "__main__":
    main()