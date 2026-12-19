# Arçelik scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Elektronik > Android Telefon Modelleri, iPhone Telefon Modelleri |
| Bilgisayar | ✅ | Elektronik > Bilgisayar (Laptop, Tablet, Masaüstü) |
| Bilgisayar çevre birimleri | ✅ | Elektronik > Bilgisayar Çevre Birimleri, Bilgisayar Aksesuarları |
| Ses ve görüntü ekipmanı | ✅ | Elektronik > Ses ve Görüntü Sistemleri (kulaklık, hoparlör, medya oynatıcı) |
| Televizyon | ✅ | Televizyon (49 ürün) |
| Diğer iletişim cihazları | ✅ | Elektronik > Giyilebilir Teknoloji (akıllı saat, bileklik) |
| Bilgi ve iletişim aksesuarları | ✅ | Elektronik > Cep Telefonu Aksesuar, Televizyon Aksesuarları |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Varsayılan çalışma sadece `televizyon` ve `elektronik` üst menülerini ve `televizyon-aksesuarlari`'nı tarar;
bunlara karışan başka dallardan çapraz satış kartları (`data-product-hierarchy` Beyaz Eşya, Ankastre, Küçük
Ev Aletleri, Isıtma Soğutma ... ile başlıyorsa) atılır. `--all-categories` sitenin tamamını tarar.

## Nasıl çalışır

arcelik.com.tr (ve beko.com.tr) Arçelik Global'in SAP Commerce (Hybris) vitrinini kullanıyor. JSON API
(`/ws/v2/...`, OCC) düz isteğe Akamai'den 403 dönüyor ve robots.txt'te yasak; başka bir JSON liste ucu
bulunamadı (`/<slug>/results`, `/<slug>/productList` 404). Bu yüzden **HTML ayrıştırma** kullanılıyor:
sunucuda render edilen kategori sayfaları

```
GET https://www.arcelik.com.tr/<kategori-slug>?page=N        (N 1'den başlar; parametresiz = 1. sayfa)
```

- Sayfa başına 20 kart. Sayfalar **1 tabanlı**: `?page=0` ve `?page=1` ikisi de 1. sayfayı verir
  (2026-12-18 canlı kontrol). Sayfadaki gizli `span[pagination]` içindeki `numberOfPages` ve
  `totalNumberOfResults` okunur; scraper `numberOfPages`'e kadar gider, fazladan istek atmaz.
- Üst menü sayfası (`/televizyon`, `/elektronik`, `/beyaz-esya` ...) dalındaki tüm ürünleri listeler
  (kontrol: `/televizyon`'un 49 ürünü `/hotel-tv`'nin 12 ürününü de içeriyor), bu yüzden sadece üst menü
  sayfaları taranır; alt kategoriler sadece üst sayfa boş gelirse kullanılır. Kategoriler ana sayfadaki
  menüden (`li.lv1-li`) okunur; adı olmayan (logo) menüler atlanır. Menü okunamazsa `fallback_categories`.
- Her ürün kartı `div.prd-inner`: `data-product-code`, `data-product-hierarchy`, ad `.prd-name .t`, fiyat
  `.prd-price .prc`, Oliz (finansman) fiyatı `.prc-third`.
- `price` kartta görünen satış fiyatı, `oliz_price` "Oliz'e Özel" fiyat (farklıysa), `regular_price` karttaki
  en yüksek fiyat. Aynı ürün birden fazla dalda çıkarsa ilk görüldüğü yerde tutulur (`product_code` ile).
- `sub_category_number`: `site_category` (ör. "Elektronik/iPhone Telefon Modelleri/iPhone 17 Pro") + slug
  `SITE_RULES` ile koda eşlenir, isim kuralı aksesuar / çevre birimi / sepet dışı derse o kazanır, eşleşme
  yoksa `tuik08.classify_any`. 08 dışı ürünlerde (`--all-categories`) kod `classify_any`'den gelir ve kaba:
  buzdolabı, klima, ütü, ısıtıcı gibi ürünler için `tuik08`'de kural yok, `0819103` alıyorlar.

Not: robots.txt `?page=N` adreslerini yasaklamıyor; `/ws/v2`, `?sort=`, `?q=`, `/*productList` yasak ve
kullanılmıyor.

## Hacim (2026-12-18, sitenin kendi sayaçları)

| Dal | Ürün | Sayfa |
|---|---|---|
| televizyon | 49 | 3 |
| elektronik | 619 | 31 |
| beyaz-esya | 175 | 9 |
| ankastre | 113 | 6 |
| kucuk-ev-aletleri | 423 | 22 |
| isitma-sogutma | 70 | 4 |
| yedek-parca-ve-aksesuar | 128 | 7 |
| yapay-zeka-destekli-urunler (diğer dallarla çakışır) | 41 | 3 |
| diğer 6 küçük dal | 107 | 8 |
| **Toplam** | **1.725 (çakışmalarla; tekil ~1.600-1.650)** | **93** |

Varsayılan (08) çalışma ~35 istek, `--all-categories` ~95 istek; istek başına ~0,2 sn + 0,8-1,6 sn bekleme.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4
python InflationItems/Codes/08_Communication/Arcelik/arcelik_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Arcelik/arcelik_scraper.py                      # TÜİK 08 dalları
python InflationItems/Codes/08_Communication/Arcelik/arcelik_scraper.py --all-categories     # sitenin tamamı
python InflationItems/Codes/08_Communication/Arcelik/arcelik_scraper.py --category televizyon
```

`--max-pages N` kategori başına sayfa sınırı (0 = sitenin bildirdiği tüm sayfalar, varsayılan).

## Çıktı

`InflationItems/Datas/08_Communication/Arcelik/arcelik_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, site_category, regular_price, oliz_price, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
