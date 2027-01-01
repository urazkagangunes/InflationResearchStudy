import os
import sys
import csv
import time
import random
import shutil
from datetime import datetime
from pathlib import Path
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

os.chdir(os.path.dirname(os.path.abspath(__file__)))

try:
    import undetected_chromedriver as uc
except ImportError:
    print("undetected-chromedriver paketi bulunamadi!")
    print("pip install undetected-chromedriver beautifulsoup4 setuptools")
    sys.exit(1)

# None lets undetected-chromedriver match the installed Chrome; a fixed
# version breaks as soon as Chrome updates.
CHROME_VERSION = None

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_parts = SCRIPT_DIR.split(os.sep)
_root = _parts.index("InflationItems")
DATA_BASE_DIR = os.sep.join(_parts[:_root + 1] + ["Datas"] + _parts[_root + 2:])

ANA_KATEGORILER = [
    ("Kucuk Ev Aletleri",  "https://www.ereyon.com.tr/kucuk-ev-aletleri-8"),
    ("Petshop",            "https://www.ereyon.com.tr/petshop-151"),
    ("Bahce Yapi Market",  "https://www.ereyon.com.tr/yapi-market-bahce"),
    ("Kisisel Bakim",      "https://www.ereyon.com.tr/kisisel-bakim-kozmetik"),
    ("Isitma Barbeku",     "https://www.ereyon.com.tr/isitma-ve-barbekuler"),
    ("Ev Yasam Mobilya",   "https://www.ereyon.com.tr/ev-yasam-mobilya"),
    ("Anne Bebek Oyuncak", "https://www.ereyon.com.tr/anne-bebek-oyuncak-73"),
    ("Diger Kategoriler",  "https://www.ereyon.com.tr/diger-kategoriler-"),
    ("Oto Aksesuar",       "https://www.ereyon.com.tr/oto-aksesuar-206"),
    ("Kampanyalar",        "https://www.ereyon.com.tr/kampanyalar"),
    # The menu's own categories; three addresses above are promotion pages that
    # list only part of them. Repeated products are dropped by seen_products.
    ("Bahce Yapi Market",  "https://www.ereyon.com.tr/bahce-yapi-market-1"),
    ("Kisisel Bakim",      "https://www.ereyon.com.tr/kisisel-bakim-18"),
    ("Ev Yasam Mobilya",   "https://www.ereyon.com.tr/ev-yasam-47"),
]

seen_products = set()


def setup_driver():
    options = uc.ChromeOptions()
    profile_path = os.path.join(SCRIPT_DIR, "SeleniumProfile_Ereyon")
    options.add_argument("--user-data-dir=" + profile_path)
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--start-maximized')
    options.add_argument('--log-level=3')
    driver = uc.Chrome(options=options, version_main=CHROME_VERSION)
    print("Chrome basladi.")
    return driver


def get_output_path():
    today_str = datetime.now().strftime("%Y-%m-%d")
    os.makedirs(DATA_BASE_DIR, exist_ok=True)
    return os.path.join(DATA_BASE_DIR, today_str + "_Ereyonprices.csv")


all_rows = []


def save_batch(batch, file_path):
    # Rows are written once at the end; appending per page left partial or
    # doubled files when a run stopped or was repeated on the same day.
    all_rows.extend(batch)


def write_csv(file_path):
    with open(file_path, mode='w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(coicop.row(r["product_name"], r["price"], r["kategori"], "Ereyon") for r in all_rows)


def wait_for_cards(driver):
    """Sayfadaki urun kartlari gelene kadar bekle (en fazla 20 sn)."""
    for _ in range(10):
        count = len(driver.find_elements("css selector", "div.productDetail"))
        if count:
            break
        time.sleep(2)
    print("    Yuklenen urun: " + str(count))
    return count


def parse_products(driver, kategori):
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    cards = soup.select("div.productDetail")
    batch = []

    for card in cards:
        try:
            name_div = card.select_one("div.productName")
            name = name_div.get_text(strip=True) if name_div else None
            if not name:
                continue

            price_div = card.select_one("div.productPrice")
            if price_div:
                new_price = price_div.select_one("span.newPrice, ins, .discountedPrice")
                price = new_price.get_text(strip=True) if new_price else price_div.get_text(strip=True).split()[0]
            else:
                price = "N/A"

            key = name + "|" + price
            if key in seen_products:
                continue
            seen_products.add(key)

            batch.append({
                "kategori": kategori,
                "product_name": name,
                "price": price
            })

        except Exception:
            continue

    return batch, soup


def get_max_page(soup):
    max_page = 1
    for a in soup.select("a[href*='sayfa=']"):
        href = a.get("href", "")
        try:
            p = int(href.split("sayfa=")[-1].split("&")[0])
            if p > max_page:
                max_page = p
        except:
            pass
    return max_page


def scrape_category(driver, kategori, base_url, file_path):
    print("\n" + "=" * 55)
    print("KATEGORI: " + kategori)
    print("=" * 55)

    total = 0
    page = 1
    max_page = 1

    # Scrolling to the end loads the whole category into one page; with 1,470
    # products that timed Chrome out on the server, so pages are walked instead.
    while True:
        url = base_url if page == 1 else base_url + "?sayfa=" + str(page)
        print("  Sayfa " + str(page) + ": " + url)

        for _ in range(3):
            driver.get(url)
            time.sleep(random.uniform(3, 5))
            count = wait_for_cards(driver)
            if count:
                break

        if not count:
            if page > 1:
                raise RuntimeError("Sayfa bos geldi: " + url)
            print("  Urun bulunamadi, kategori bitti.")
            break

        batch, soup = parse_products(driver, kategori)

        save_batch(batch, file_path)
        total += len(batch)
        print("  " + str(len(batch)) + " yeni urun | toplam: " + str(total))

        # Past the last page the site serves page 1 again and its pager counts
        # the requested number, so only the first page's pager is trusted.
        if page == 1:
            max_page = get_max_page(soup)
            print("  Toplam sayfa: " + str(max_page))

        if page >= max_page:
            print("  Son sayfa.")
            break

        page += 1
        time.sleep(random.uniform(2, 4))

    return total


def cleanup():
    p = os.path.join(SCRIPT_DIR, "SeleniumProfile_Ereyon")
    if os.path.exists(p):
        try:
            shutil.rmtree(p)
        except:
            pass


def main():
    print("=" * 55)
    print("Ereyon.com.tr Scraper")
    print("=" * 55)
    print("Cikti: " + DATA_BASE_DIR)

    file_path = get_output_path()
    driver = setup_driver()
    completed = False

    try:
        for kategori, url in ANA_KATEGORILER:
            if scrape_category(driver, kategori, url, file_path) == 0:
                print("  UYARI: " + kategori + " kategorisinden urun gelmedi.")
            time.sleep(random.uniform(4, 7))
        completed = True

    except KeyboardInterrupt:
        print("\nDurduruldu.")

    finally:
        driver.quit()
        cleanup()

    if not completed or not all_rows:
        print("Calisma tamamlanmadi, CSV yazilmadi.")
        sys.exit(1)

    write_csv(file_path)
    print("\n" + "=" * 55)
    print("TAMAMLANDI!")
    print("Toplam benzersiz urun: " + str(len(seen_products)))
    print("Dosya: " + file_path)
    print("=" * 55)


if __name__ == "__main__":
    main()
