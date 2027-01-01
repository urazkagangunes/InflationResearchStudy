"""Sağlık Bakanlığı Kamu Sağlık Hizmetleri Fiyat Tarifesi (KSHFT, EK-2).

ortopediistanbul.com.tr fiyat listesi sayfasını kaldırdı (anasayfaya 301), bu
yüzden kaynak resmi tarifeye taşındı. Tarife sayfasındaki EK-2 Excel dosyası
indirilir; içinde tetkik, ameliyat, paket ve robotik cerrahi fiyatları var
(yaklaşık 8.000 kalem).

Çıktı: InflationItems/Datas/06_Health/KSHFT/kshft_YYYY-MM-DD.csv
Sütunlar: product_name, price, category_number, sub_category_number. Hizmet
kodu adın sonunda, "Ad (KOD)"; coicop hizmeti bu koddan TTB tarifesinin
bölümleriyle kodluyor (coicop/tariff.py).
"""

import csv
import datetime
import io
import re
import sys
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

STORE = "KSHFT"
MIN_ROWS = 7000  # 8046 services in October 2026

print("🚀 Kamu Sağlık Hizmetleri Fiyat Tarifesi Scraper Başlatılıyor...\n")

# Her değişiklik yeni bir sayfada yayımlanıyor; liste en yenisinden başlıyor.
LIST_URL = "https://shgmsgudb.saglik.gov.tr/TR-67846/fiyat-tarifeleri.html"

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
PAGE_URL = None
for a in BeautifulSoup(get(LIST_URL).content, "html.parser").find_all("a", href=True):
    yillar = [int(y) for y in re.findall(r"20\d\d(?!\d)", a["href"])]
    # Gelecek yılın tarifesi yıl başlamadan yayımlanırsa henüz geçerli değildir.
    if re.search(r"/TR-\d+/kamu-saglik-hizmetleri-fiyat-tarifesi-", a["href"]) and yillar \
            and max(yillar) <= datetime.datetime.now().year:
        PAGE_URL = urljoin(LIST_URL, a["href"])
        break

if not PAGE_URL:
    print("❌ HATA: Fiyat tarifeleri listesinde geçerli tarife sayfası bulunamadı.")
    sys.exit(1)

print(f"✅ Tarife sayfası: {PAGE_URL}")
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
bugunun_tarihi = datetime.datetime.now().strftime("%Y-%m-%d")
tam_dosya_yolu = OUT_DIR / f"kshft_{bugunun_tarihi}.csv"

satirlar, gorulen = [], set()
for h in tum_hizmetler:
    if h["product_name"] in gorulen:
        continue
    gorulen.add(h["product_name"])
    satirlar.append(coicop.row(h["product_name"], h["price"], h["section"], STORE))

if len(satirlar) < MIN_ROWS:
    print(f"⚠️ Excel'den yalnız {len(satirlar)} hizmet ayıklanabildi (beklenen en az {MIN_ROWS}); CSV yazılmadı.")
    sys.exit(1)

OUT_DIR.mkdir(parents=True, exist_ok=True)
with open(tam_dosya_yolu, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(coicop.FIELDS)
    writer.writerows(satirlar)
print(f"\n🧹 Toplam benzersiz hizmet sayısı: {len(satirlar)}")
print(f"📁 Dosya başarıyla kaydedildi:\n--> {tam_dosya_yolu}")
