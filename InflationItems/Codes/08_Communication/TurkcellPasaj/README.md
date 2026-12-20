# Turkcell Pasaj scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Android Telefonlar, iOS Telefonlar (iPhone xx), Tuşlu, Yenilenmiş Telefonlar |
| Bilgisayar | ✅ | Laptoplar, MacBook, iMac, Mac mini, Masaüstü / Oyun Bilgisayarları, Tabletler |
| Bilgisayar çevre birimleri | ✅ | Monitörler, Klavye, Mouse, Yazıcılar, Modemler |
| Ses ve görüntü ekipmanı | ✅ | Kulaklıklar, AirPods, Hoparlörler, Projeksiyon |
| Televizyon | ✅ | 4K TV, QLED TV, Smart TV |
| Diğer iletişim cihazları | ✅ | Akıllı Saatler, Akıllı Çocuk Saatleri |
| Bilgi ve iletişim aksesuarları | ✅ | Kılıflar, Şarj Cihazları, Ekran Koruyucular, Çantalar |

## Nasıl çalışır

Pasaj Next.js (app router) ile çalışıyor; listeler için herkese açık bir JSON API yok. Her kategori sayfası
sunucuda üretiliyor ve ürün kartları sayfanın içindeki React flight verisinde (`self.__next_f.push(...)`)
duruyor:

```
GET https://www.turkcell.com.tr/pasaj/c/<slug>-<id>?page=N
```

Flight metninde `"initialInfiniteProductsData":{"pages":[{"paging":{...},"items":[...]}]}` var. Sayfa başına
48 ürün (değiştirilemiyor), `paging.totalPage` / `totalCount` sayfa ve ürün sayısını verir. Sonsuz kaydırma
da aynı `?page=N` adresini kullanıyor.

Kartlardaki fiyat üç şekilde geliyor:

- `price.salePriceText` → peşin fiyat, `price_type = cash`.
- `contractedPrice` → kartta sadece "Kartsız X TL'den başlayan taksitlerle" (çoğunlukla Android telefonlar).
  Bu kartlar için ürün sayfası açılır (kart başına 1 istek): `<meta name="cashPrice">` peşin fiyatı,
  `<meta name="price">` + `<meta name="priceText" content="TL x 3 AY">` taksit tutarı ve ay sayısını verir.
  Peşin fiyat varsa `price_type = cash_product_page`, yoksa `price` = aylık × ay ve `installment_total`.
  Taksit tutarı / ay `installment_monthly`, `installment_months` kolonlarında. `--no-details` bu kartları atlar.
- `priceReplacement` ("Hediye Ürün") → fiyat yok, satır yazılmaz.

`sub_category_number`: cihaz kategorilerinde Pasaj'ın kart kategorisi (`SITE_CODES`, ör. "Android Telefonlar"
→ cep telefonu; isim kuralı "Nothing CMF Phone 1"i aksesuar sanıyordu), geri kalanı `tuik08.classify_any`.
Aynı ürün birden fazla kategoride çıkarsa `product_id` (psiId) ile bir kez tutulur.

Kategoriler: varsayılan çalışma teknoloji üst kategorilerini gezer (Cep Telefonu-Aksesuar, Bilgisayar-Tablet,
TV-Ses Sistemleri, Hobi-Oyun). `--all-categories` ana sayfadaki menünün tüm üst kategorilerini okur
(Elektrikli Ev Aletleri, Sağlık-Kişisel Bakım, Ev-Yaşam, Kurumsal, ...).

Site boyutu (2026-12-18, üst kategori sayaçlarının toplamı): ~1.830 ürün; teknoloji kategorileri ~1.395.

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/TurkcellPasaj/turkcellpasaj_scraper.py --limit 100     # kısa deneme
python InflationItems/Codes/08_Communication/TurkcellPasaj/turkcellpasaj_scraper.py                 # teknoloji kategorileri
python InflationItems/Codes/08_Communication/TurkcellPasaj/turkcellpasaj_scraper.py --all-categories
python InflationItems/Codes/08_Communication/TurkcellPasaj/turkcellpasaj_scraper.py --category cep-telefonu-352 --max-pages 2
```

Tam site ~40 liste sayfası + taksitli kartlar için ~60-80 ürün sayfası, istek arası ~1 sn beklemeyle 3-4 dakika.

## Çıktı

`InflationItems/Datas/08_Communication/TurkcellPasaj/turkcellpasaj_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, turkcell_category, brand, price_type, cash_price, original_price, installment_monthly, installment_months, discount_text, in_stock, product_id, url`

## Bilinen sınırlar

- Kartlarda stok durumu hep `AVAILABLE` geliyor (tükenen ürünler listeden düşüyor gibi).
- "Kartsız" taksit tutarı Financell kredisi; kredi sorgusuna göre değişebileceği sitede yazıyor. Peşin fiyatı
  olmayan kartta `price` taksit toplamıdır, peşin fiyatla karıştırmamak için `price_type` kolonuna bakılmalı.
