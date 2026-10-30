import csv
import time
import re
import json
from datetime import datetime
from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

CATEGORIES = {
    "Tüm Ürünler": "https://www.mi.com/tr/product-list/",
    "Akıllı Telefonlar": "https://www.mi.com/tr/mobile/",
    "Akıllı Ev": "https://www.mi.com/tr/smart-home/",
    "Giyilebilir Cihazlar": "https://www.mi.com/tr/wearables/",
    "Yaşam Tarzı": "https://www.mi.com/tr/life-style/",
}

def setup_driver():
    chrome_options = Options()
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    
    driver_path = r"c:\Users\Asus\Desktop\scrappers\chromedriver.exe"
    service = Service(driver_path)
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def scroll_to_bottom(driver):
    # Scroll slowly to load all lazy-loaded elements
    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        # Scroll down by chunks
        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(1)
        
        # Calculate new scroll height and compare with last scroll height
        new_height = driver.execute_script("return document.body.scrollHeight")
        current_scroll = driver.execute_script("return window.pageYOffset + window.innerHeight")
        
        if current_scroll >= new_height:
            break
        last_height = new_height

def scrape_xiaomi():
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"xiaomi_urunler_{date_str}.csv"
    
    all_products = []
    seen_titles = set()
    
    driver = setup_driver()
    
    for cat_name, url in CATEGORIES.items():
        print(f"\n{'='*40}")
        print(f"Kategori Taranıyor: {cat_name}")
        print(f"{'='*40}")
        
        driver.get(url)
        time.sleep(3) # Initial load
        
        # Scroll to load everything
        scroll_to_bottom(driver)
        time.sleep(2) # Extra wait after scrolling
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        new_products = 0
        
        # METHOD 1: product-list page uses li.product-card
        cards = soup.find_all('li', class_='product-card')
        for card in cards:
            title = ""
            href = "N/A"
            price = "N/A"
            
            # 1. Title from data-ot-expose
            expose_data = card.get('data-ot-expose')
            if expose_data:
                try:
                    data = json.loads(expose_data)
                    if 'itemName' in data:
                        title = data['itemName']
                except:
                    pass
                    
            # Fallback title
            if not title:
                h_tag = card.find(['h2', 'h3', 'h4', 'strong', 'h5'])
                if h_tag:
                    title = h_tag.get_text(strip=True)
                    
            title = re.sub(r'Satın Al|Daha Fazla|TL.*', '', title).strip()
            
            if not title or title in seen_titles:
                continue
                
            # 2. URL
            a_tag = card.find('a', href=True)
            if a_tag:
                href = a_tag['href']
                if href.startswith('//'):
                    href = "https:" + href
                elif href.startswith('/'):
                    href = "https://www.mi.com" + href
                href = href.split('?')[0]
            else:
                # Construct URL from title
                slug = re.sub(r'[^a-zA-Z0-9]+', '-', title.lower()).strip('-')
                href = f"https://www.mi.com/tr/product/{slug}/"
                
            # 3. Price
            price_tags = card.find_all(lambda t: t.name in ['span', 'div', 'strong', 'p'] and ('TL' in t.text or '₺' in t.text or 'Price' in t.text))
            for p_tag in price_tags:
                t_text = p_tag.get_text(separator=' ', strip=True)
                match = re.search(r'(\d{1,3}(?:\.\d{3})*(?:,\d+)?)\s*(?:TL|₺)|(?:TL|₺)\s*(\d{1,3}(?:\.\d{3})*(?:,\d+)?)', t_text, re.IGNORECASE)
                if match:
                    val = match.group(1) if match.group(1) else match.group(2)
                    price = val + " TL"
                    break
                    
            if title and price != "N/A":
                all_products.append({
                    'Kategori': cat_name,
                    'Ürün Adı': title,
                    'Fiyat': price,
                    'URL': href
                })
                seen_titles.add(title)
                new_products += 1

        # METHOD 2: Category pages use a href=/product/...
        product_links = soup.find_all('a', href=re.compile(r'/product/.*'))
        for a_tag in product_links:
            parent = a_tag.parent
            for _ in range(5): # Go up to 5 levels
                if parent is None:
                    break
                text = parent.get_text(separator=' ', strip=True)
                if re.search(r'\d', text) and ('TL' in text or '₺' in text or 'Price' in text):
                    title = ""
                    img = parent.find('img')
                    if img and img.get('alt'):
                        title = img.get('alt').strip()
                        
                    if not title:
                        h_tag = parent.find(['h2', 'h3', 'h4', 'strong'])
                        if h_tag:
                            title = h_tag.get_text(strip=True)
                            
                    if not title:
                        title = a_tag.get_text(strip=True)
                        
                    title = re.sub(r'Satın Al|Daha Fazla|TL.*', '', title).strip()
                    
                    if not title or len(title) < 3 or title in seen_titles:
                        break 
                        
                    href = a_tag.get('href', '')
                    if href.startswith('//'):
                        href = "https:" + href
                    elif href.startswith('/'):
                        href = "https://www.mi.com" + href
                    href = href.split('?')[0]
                    
                    price = "N/A"
                    price_tags = parent.find_all(lambda t: t.name in ['span', 'div', 'strong', 'p'] and ('TL' in t.text or '₺' in t.text or 'Price' in t.text))
                    
                    for p_tag in price_tags:
                        t_text = p_tag.get_text(separator=' ', strip=True)
                        match = re.search(r'(\d{1,3}(?:\.\d{3})*(?:,\d+)?)\s*(?:TL|₺)|(?:TL|₺)\s*(\d{1,3}(?:\.\d{3})*(?:,\d+)?)', t_text, re.IGNORECASE)
                        if match:
                            val = match.group(1) if match.group(1) else match.group(2)
                            price = val + " TL"
                            break
                    
                    if price != "N/A":
                        all_products.append({
                            'Kategori': cat_name,
                            'Ürün Adı': title,
                            'Fiyat': price,
                            'URL': href
                        })
                        seen_titles.add(title)
                        new_products += 1
                    break
                
                parent = parent.parent
                
        print(f"  Bulunan yeni ürün: {new_products}")
            
    driver.quit()
    
    print(f"\nTarama tamamlandı! Toplam {len(all_products)} benzersiz ürün bulundu.")
    
    with open(filename, mode='w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['Kategori', 'Ürün Adı', 'Fiyat', 'URL'])
        writer.writeheader()
        writer.writerows(all_products)
        
    print(f"Veriler '{filename}' dosyasına kaydedildi.")

if __name__ == "__main__":
    scrape_xiaomi()
