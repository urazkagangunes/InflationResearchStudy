# Getmobil scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Yenilenmiş Telefon (286 model) |
| Bilgisayar | ✅ | Bilgisayar / Tablet (61 model) |
| Bilgisayar çevre birimleri | — | (Aksesuar'da çıkarsa isimle sınıflanır) |
| Ses ve görüntü ekipmanı | ✅ | Aksesuar (kulaklık; isimle sınıflanır) |
| Televizyon | — | |
| Diğer iletişim cihazları | ✅ | Akıllı Saat ve Bileklik (51 model) |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuar (14.336 ürün; şarj, kablo, kılıf, ekran koruyucu) |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Sitenin üst menüsü tam bu dört kategori, hepsi 08: varsayılan çalışma sitenin tamamıdır, `--all-categories`
kabul edilir ama bir şey değiştirmez. Kapsam dışı: "telefonunu sat" / takas sayfaları.

## Nasıl çalışır

Getmobil bir Next.js (app router) sitesi; verisini veren `/api/` yolları robots.txt ile yasak, scraper onlara
gitmez. Model kartları tarayıcıda çiziliyor (HTML'de kart yok), ama her kategori sayfası o sayfanın
ürünlerini **schema.org JSON-LD** olarak gömüyor (`<script type="application/ld+json">`, `@graph` içinde
`Product` / `Brand` / `ProductGroup`). Scraper bunu okur:

```
GET https://getmobil.com/satin-al/<kategori>/?pageNumber=N     (1'den başlar, sayfa başına 12 ürün)
```

- `Product.name` ("Yenilenmiş Apple iPhone 15"), `url` (bir varyant, `...-<id>/`), `offers.lowPrice`
  (modelin satıcı / kozmetik durum / hafıza fark etmeksizin en düşük teklifi), `offers.itemCondition`
  (Refurbished / Used → yenilenmiş, New → sıfır), `offers.availability`. `offers` olmayan ürün stokta yok,
  atlanır (logda sayısı yazılır).
- Toplam sayı Next.js flight verisindeki `"totalCount":N` ("286 model", aksesuarda "14336 ürün"); sayfa
  sayısı = ceil(N / 12).
- Telefon / saat / bilgisayar: satır başına bir **model** (`price` = modelin en düşük teklifi, sabit bir
  konfigürasyon değil). Aksesuar: satır başına bir ürün.
- `brand` JSON-LD `Brand` düğümünden (sadece telefonlarda var), `site_category` URL'deki kategori altı
  yol parçası (ör. `sarj-aleti`, `apple-watch`), `product_code` URL sonundaki numara.
- `sub_category_number`: telefon / akıllı saat / bilgisayar-tablet için sitenin kategorisi (`SITE_CODES`),
  isim kuralı aksesuar / çevre birimi / sepet dışı derse o kazanır. Aksesuar isim + alt kategoriyle sınıflanır.

Not: Getmobil bir pazar yeri. robots.txt `/api/`, `/ara` ve filtre parametrelerini (`?condition=`,
`?brands=`, `?sortStrategy=`, `?vendors=`, `?minPrice=` ...) yasaklıyor; `pageNumber` yasak değil ve scraper
sadece onu kullanır. Sitemap'te (`sitemap_products.xml`) 981 varyant adresi var (renk / hafıza).

## Hacim (2026-12-18)

286 + 51 + 61 + 14.336 = **14.734** liste ürünü → 24 + 5 + 6 + 1.195 = **1.230 sayfa isteği**. İstek başına
~0,2-0,3 sn + 0,8-1,6 sn bekleme: tam çalışma ~30 dakika (aksesuarsız ~1 dakika).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Getmobil/getmobil_scraper.py --limit 100         # kısa deneme
python InflationItems/Codes/08_Communication/Getmobil/getmobil_scraper.py                     # tam çalışma (sitenin tamamı)
python InflationItems/Codes/08_Communication/Getmobil/getmobil_scraper.py --category /satin-al/cep-telefonu/
python InflationItems/Codes/08_Communication/Getmobil/getmobil_scraper.py --max-pages 3       # her kategoriden 3 sayfa
```

## Çıktı

`InflationItems/Datas/08_Communication/Getmobil/getmobil_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, site_category, brand, condition, in_stock, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
