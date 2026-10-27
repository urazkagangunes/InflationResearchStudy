# -*- coding: utf-8 -*-
"""
Altınyıldız Classics Scraper
============================
altinyildizclassics.com ürün listeleme sayfalarını sunucu tarafında (SSR)
`div.ac-pc-fb` kartları ile render etmektedir. Selenium + sayfa başı 4 sn
bekleme (ve kampanya/hediye kategorilerinin tekrarı) 2 saatlik zaman aşımına
takıldığı için `curl_cffi` + `BeautifulSoup` ile tüm gerçek ürün kategorileri
hızlı ve eksiksiz şekilde çekilir.
"""

import time
import re
import os
import tempfile
import pandas as pd
from datetime import datetime
from bs4 import BeautifulSoup

try:
    from curl_cffi import requests as http
    _IMPERSONATE = {"impersonate": "chrome120"}
except ImportError:
    import requests as http
    _IMPERSONATE = {}

BASE_URL = "https://www.altinyildizclassics.com"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

# Kampanya / vitrin şemsiye kategorileri (ürün tipini belirtmeyen ve alt
# kategorilerdeki ürünleri birebir tekrarlayan sayfalar):
EXCLUDED_CATEGORY_KEYWORDS = (
    "hediye",
    "yildiz-gunleri",
    "firsat",
    "cok-satanlar",
    "fiyati-dusenler",
    "yeni-sezon",
    "yeni-gelenler",
    "internete-ozel",
    "homepagecategory",
    "sansli-saatler",
    "outlet-c",
    "/giyim-c",
)

# -------------------------
# 1. FILE SETUP & RESUME LOGIC
# -------------------------
current_date = datetime.now().strftime("%Y-%m-%d")

_DATA_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),
    "Datas", "03_Clothing", "Altınyıldız",
)
os.makedirs(_DATA_DIR, exist_ok=True)
CSV_FILE = os.path.join(_DATA_DIR, f"altinyildiz_tum_urunler_{current_date}.csv")
COMPLETED_CATS_FILE = os.path.join(tempfile.gettempdir(), f"altinyildiz_completed_categories_{current_date}.txt")

all_products_dict = {}
completed_categories = set()

if os.path.exists(COMPLETED_CATS_FILE):
    with open(COMPLETED_CATS_FILE, "r", encoding="utf-8") as f:
        completed_categories = set(line.strip() for line in f if line.strip())
    print(f"Kaldığı yerden devam ediliyor... {len(completed_categories)} kategori zaten tamamlanmış.")

if os.path.exists(CSV_FILE):
    try:
        df_existing = pd.read_csv(CSV_FILE)
        for _, row in df_existing.iterrows():
            cats = set(str(row["kategori"]).split(" | ")) if pd.notna(row.get("kategori")) else set()
            all_products_dict[row["url"]] = {
                "id": str(row.get("id", "")),
                "urun": row["urun"],
                "fiyat": row["fiyat"],
                "kategori": cats,
                "url": row["url"],
            }
        print(f"Önceki veriler yüklendi. Veritabanında {len(all_products_dict)} eşsiz ürün bulunuyor.\n")
    except Exception as e:
        print(f"Önceki veriler yüklenirken bir hata oluştu: {e}\n")


def save_current_progress():
    """Converts the dictionary to a DataFrame and safely saves to CSV."""
    data_to_save = []
    for url, p_data in all_products_dict.items():
        row = p_data.copy()
        row["kategori"] = " | ".join(sorted(row["kategori"]))
        data_to_save.append(row)

    df = pd.DataFrame(data_to_save)
    df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")


def extract_product_id(url: str) -> str:
    """Extracts the product slug from the URL."""
    try:
        slug = url.rstrip("/").split("/")[-1]
        if slug.endswith("-p"):
            return slug[:-2]
        return slug
    except Exception:
        return "Unknown"


def fetch_soup(url: str, retries: int = 3) -> BeautifulSoup | None:
    for attempt in range(1, retries + 1):
        try:
            resp = http.get(url, headers=HEADERS, timeout=30, **_IMPERSONATE)
            if resp.status_code == 200:
                return BeautifulSoup(resp.text, "html.parser")
            print(f"  [UYARI] HTTP {resp.status_code} ({url}) [Deneme {attempt}/{retries}]")
        except Exception as e:
            print(f"  [UYARI] Bağlantı hatası ({url}) [Deneme {attempt}/{retries}]: {e}")
        time.sleep(2 * attempt)
    return None


# -------------------------
# 2. COLLECT CATEGORIES
# -------------------------
print("Ana sayfa üzerinden kategoriler toplanıyor...")
home_soup = fetch_soup(BASE_URL + "/")
if not home_soup:
    raise SystemExit("Altınyıldız ana sayfasına ulaşılamadı.")

categories_set = set()
for a in home_soup.find_all("a", href=True):
    href = a["href"].strip().split("?")[0].rstrip("/")
    if not href or "\\" in href:
        continue
    if href.startswith("http"):
        if "altinyildizclassics.com" not in href:
            continue
        full_url = href
    else:
        full_url = BASE_URL + (href if href.startswith("/") else "/" + href)

    # Sadece gerçek kategori URL'lerini (-c ile bitenler) al; ürün (-p) veya kampanya sayfalarını atla
    if not full_url.endswith("-c"):
        continue
    lower_url = full_url.lower()
    if any(kw in lower_url for kw in EXCLUDED_CATEGORY_KEYWORDS):
        continue
    categories_set.add(full_url)

categories = sorted(categories_set)
print("Toplam Kategori sayısı:", len(categories))

# -------------------------
# 3. SCRAPE CATEGORIES
# -------------------------
for cat in categories:
    if cat in completed_categories:
        print(f"\nAtlanıyor (Önceden Tamamlanmış): {cat}")
        continue

    print("\nKategori:", cat)

    page = 1
    seen_in_category = set()
    total_products = None

    while True:
        url = cat if page == 1 else f"{cat}{'&' if '?' in cat else '?'}pagenumber={page}"
        soup = fetch_soup(url)
        if not soup:
            print("Sayfa yüklenemedi. Bu kategori sonlandırılıyor.")
            break

        products = soup.select("div.ac-pc-fb")
        print(f"Sayfa {page} → {len(products)} ürün")

        if not products:
            print("Ürün yok, kategori bitti")
            break

        if page == 1:
            try:
                count_el = soup.select_one(".product-count")
                if count_el:
                    nums = re.findall(r"\d+", count_el.get_text())
                    if nums:
                        total_products = int(nums[0])
                        print("Toplam ürün:", total_products)
            except Exception:
                pass

        new_found = 0

        for p in products:
            try:
                a_tag = p.select_one("a.ac-pc-fb__link") or p.find("a", href=True)
                if not a_tag:
                    continue
                href = (a_tag.get("href") or "").strip()
                if not href:
                    continue
                link = href if href.startswith("http") else BASE_URL + (href if href.startswith("/") else "/" + href)

                if link in seen_in_category:
                    continue

                seen_in_category.add(link)
                new_found += 1

                if link in all_products_dict:
                    all_products_dict[link]["kategori"].add(cat)
                    continue

                name = link.rstrip("/").split("/")[-1]
                product_id = extract_product_id(link)

                price = "NA"
                price_spans = p.select("span.ac-pc-fb__price")
                if price_spans:
                    # İndirimli/güncel satış fiyatı son span'da yer alır
                    price = price_spans[-1].get_text(" ", strip=True)
                if not price or price == "NA":
                    for selector in [".ac-pc__price", "[class*='price']"]:
                        el = p.select_one(selector)
                        if el and el.get_text(strip=True):
                            price = el.get_text(" ", strip=True)
                            break

                all_products_dict[link] = {
                    "id": product_id,
                    "urun": name,
                    "fiyat": price,
                    "kategori": {cat},
                    "url": link,
                }
            except Exception:
                continue

        if new_found == 0:
            print("Yeni ürün gelmedi, kategori bitti")
            break

        if total_products is not None and len(seen_in_category) >= total_products:
            print("Toplam ürün sayısına ulaşıldı")
            break

        page += 1
        time.sleep(0.25)

    # -------------------------
    # 4. SAVE AFTER EACH CATEGORY
    # -------------------------
    completed_categories.add(cat)
    with open(COMPLETED_CATS_FILE, "a", encoding="utf-8") as f:
        f.write(cat + "\n")

    save_current_progress()
    print(f"Ara Kayıt: {cat} bitti, veriler kaydedildi.")

print(f"\nScraping Tamamlandı! Toplam çekilen eşsiz ürün: {len(all_products_dict)}")
