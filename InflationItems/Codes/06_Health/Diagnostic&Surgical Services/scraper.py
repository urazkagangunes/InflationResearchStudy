"""Sağlık Bakanlığı Kamu Sağlık Hizmetleri Fiyat Tarifesi (KSHFT, EK-2).

ortopediistanbul.com.tr fiyat listesi sayfasını kaldırdı (anasayfaya 301), bu
yüzden kaynak resmi tarifeye taşındı. Tarife sayfasındaki EK-2 Excel dosyası
indirilir; içinde tetkik, ameliyat, paket ve robotik cerrahi fiyatları var
(yaklaşık 8.000 kalem).

Çıktı: Datas/06_Health/Diagnostic&Surgical Services/kshft_YYYY-MM-DD.csv
Sütunlar: product_name, price, code, section
"""

import datetime
import io
import re
import sys
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

print("🚀 Kamu Sağlık Hizmetleri Fiyat Tarifesi Scraper Başlatılıyor...\n")

# Yeni yılın tarifesi yayımlanınca bu adres güncellenmeli.
PAGE_URL = "https://shgmsgudb.saglik.gov.tr/TR-116727/kamu-saglik-hizmetleri-fiyat-tarifesi-2026-yili.html"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "tr,tr-TR;q=0.9,en-US;q=0.8,en;q=0.7",
}


def get(url):
    try:
        response = requests.get(url, headers=headers, timeout=60)
    except Exception as e:
        print(f"❌ Bağlantı hatası oluştu: {e}")
        sys.exit(1)
    if response.status_code != 200:
        print(f"❌ HATA: {url} adresine ulaşılamadı. Durum Kodu: {response.status_code}")
        sys.exit(1)
    return response


# ==========================================
# 1. AŞAMA: TARİFE SAYFASINDAN EK-2 EXCEL LİNKİNİ BULMA
# ==========================================
soup = BeautifulSoup(get(PAGE_URL).content, "html.parser")
excel_url = None
for a in soup.find_all("a", href=True):
    href = a["href"].lower()
    if href.endswith((".xlsx", ".xls")) and "fiyat-tarifesi" in href:
        excel_url = urljoin(PAGE_URL, a["href"])
        break

if not excel_url:
    print("❌ HATA: Tarife sayfasında EK-2 fiyat tarifesi Excel dosyası bulunamadı.")
    sys.exit(1)

print(f"✅ Excel bulundu: {excel_url}")

# ==========================================
# 2. AŞAMA: EXCEL'İ OKUMA
# ==========================================
# 1. satır başlık (SAĞLIK HİZMETLERİ FİYAT TARİFESİ), 2. satır sütun adları.
df_raw = pd.read_excel(io.BytesIO(get(excel_url).content), header=1, dtype=object)
df_raw.columns = [str(c).strip() for c in df_raw.columns]

for kolon in ["KODU", "İŞLEM ADI", "FİYAT"]:
    if kolon not in df_raw.columns:
        print(f"❌ HATA: Excel'de beklenen '{kolon}' sütunu yok. Sütunlar: {list(df_raw.columns)}")
        sys.exit(1)

# Kodsuz satırlar başlık satırıdır; "A- SAĞLIK RAPORLARI" gibi ana bölümler section olur.
bolum_deseni = re.compile(r"^[A-ZÇĞİÖŞÜ]{1,2}-\s")

tum_hizmetler = []
bolum = ""
for _, satir in df_raw.iterrows():
    kod = satir["KODU"]
    ad = satir["İŞLEM ADI"]
    fiyat = satir["FİYAT"]
    ad = " ".join(str(ad).split()) if pd.notna(ad) else ""

    if pd.isna(kod) or not str(kod).strip():
        if bolum_deseni.match(ad):
            bolum = ad
        continue

    if not ad or not isinstance(fiyat, (int, float)) or pd.isna(fiyat):
        continue

    kod = str(kod).strip()
    tum_hizmetler.append({
        # Aynı işlem adı farklı kodlarla geçebiliyor; kod ismi tekil yapıyor.
        "product_name": f"{ad} ({kod})",
        "price": round(float(fiyat), 2),
        "code": kod,
        "section": bolum,
    })

# ==========================================
# 3. AŞAMA: KAYIT
# ==========================================
mevcut_dosya = Path(__file__).resolve()
proje_koku = mevcut_dosya.parents[3]

hedef_klasor = proje_koku / "Datas" / "06_Health" / "Diagnostic&Surgical Services"
hedef_klasor.mkdir(parents=True, exist_ok=True)

bugunun_tarihi = datetime.datetime.now().strftime("%Y-%m-%d")
tam_dosya_yolu = hedef_klasor / f"kshft_{bugunun_tarihi}.csv"

df = pd.DataFrame(tum_hizmetler, columns=["product_name", "price", "code", "section"])

if df.empty:
    print("⚠️ Excel'den geçerli bir fiyat verisi ayıklanamadı.")
    sys.exit(1)

df.drop_duplicates(subset=["product_name"], inplace=True)
df.to_csv(tam_dosya_yolu, index=False, sep=",", encoding="utf-8-sig")
print(f"\n🧹 Toplam benzersiz hizmet sayısı: {len(df)}")
print(f"📁 Dosya başarıyla kaydedildi:\n--> {tam_dosya_yolu}")
