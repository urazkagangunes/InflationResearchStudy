# Beko scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Elektronik > telefon modelleri |
| Bilgisayar | ✅ | Elektronik > Bilgisayar (Tablet, Laptop) |
| Bilgisayar çevre birimleri | ✅ | Elektronik altında (isim / hiyerarşiyle sınıflanır) |
| Ses ve görüntü ekipmanı | ✅ | Elektronik > Ses & Görüntü Sistemleri (kulaklık, hoparlör) |
| Televizyon | ✅ | Televizyon (45 ürün) |
| Diğer iletişim cihazları | ✅ | Elektronik > giyilebilir teknoloji |
| Bilgi ve iletişim aksesuarları | ✅ | Telefon aksesuarları, Televizyon Aksesuarları |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Varsayılan çalışma `televizyon`, `elektronik` ve `televizyon-aksesuarlari`; `--all-categories` sitenin
tamamı (Beyaz Eşya, Ankastre, Küçük Ev Aletleri, Isıtma Soğutma ve Enerji ...).

## Nasıl çalışır

beko.com.tr, arcelik.com.tr ile aynı Arçelik Global SAP Commerce vitrinini kullanıyor (aynı robots.txt, aynı
kart yapısı). Kod ortak: `beko_scraper.py` yalnızca site ayarını (`base_url`, üst menüler) verir, işi
`../Arcelik/arcelik_scraper.py` yapar. Ayrıntılar `../Arcelik/README.md`'de: JSON API (`/ws/v2`) Akamai'den
403 ve robots.txt'te yasak, bu yüzden **HTML ayrıştırma**:
`https://www.beko.com.tr/<üst-menü-slug>?page=N` (1 tabanlı, 20 kart/sayfa, sayfa sayısı sayfadaki
`numberOfPages`'ten), kart `div.prd-inner`, fiyat `.prd-price .prc`, Oliz fiyatı `.prc-third`.

Beko'nun menüsünde bir de marka logoları menüsü var (`/grundig`, `/lenovo` ...); `/grundig` 500 dönüyor.
Adı olmayan bu menüler atlanır (ürünleri zaten Televizyon / Elektronik dallarında).

## Hacim (2026-12-18, sitenin kendi sayaçları)

televizyon 45, elektronik 601, beyaz-esya 172, ankastre 99, kucuk-ev-aletleri 420,
isitma-sogutma-ve-enerji 68, yedek-parca-ve-aksesuar 119, yapay-zeka-destekli-urunler 41 (çakışır),
diğer 6 küçük dal 104: toplam 1.669 (çakışmalarla; tekil ~1.550-1.600), 90 sayfa isteği.
İstek başına ~0,15 sn.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4
python InflationItems/Codes/08_Communication/Beko/beko_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Beko/beko_scraper.py                      # TÜİK 08 dalları
python InflationItems/Codes/08_Communication/Beko/beko_scraper.py --all-categories     # sitenin tamamı
python InflationItems/Codes/08_Communication/Beko/beko_scraper.py --category televizyon
```

## Çıktı

`InflationItems/Datas/08_Communication/Beko/beko_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, site_category, regular_price, oliz_price, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
