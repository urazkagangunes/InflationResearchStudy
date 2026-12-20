# Game Garaj scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | (Game Garaj telefon satmıyor) |
| Bilgisayar | ✅ | Laptop, OEM Paketler (kasa + PSU dahil tam masaüstü sistem, ör. "Hypernova 5F - RTX5070") |
| Bilgisayar çevre birimleri | ✅ | Bilgisayar Parçaları (ekran kartı, işlemci, anakart, RAM, SSD, kasa, PSU, soğutma), Çevre Birimleri / Oyuncu Monitörü (monitör, klavye, mouse, ağ ürünleri) |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık (Çevre Birimleri / Oyuncu Ekipmanları) |
| Televizyon | — | |
| Diğer iletişim cihazları | — | |
| Bilgi ve iletişim aksesuarları | ✅ | Mouse pad, laptop çantası / soğutucu, monitör standı |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Site tamamen PC / oyuncu donanımı sattığı için varsayılan çalıştırma bütün ürün kategorilerini gezer;
sadece kampanya sayfaları, "En Çok Satanlar" ve marka sayfaları (aynı ürünleri tekrarlar) dışarıda kalır.
Oyuncu koltuğu / masası ve yazılım da CSV'ye girer, isim kuralı bunlara 08 dışı kod verir.

## Nasıl çalışır

gamegaraj.com sunucuda HTML üreten kendi altyapısında çalışıyor (Cloudflare CDN). Herkese açık JSON API
yok, ama her kategori sayfası ürün listesini iki makine-okur kopyayla gömüyor; scraper görünen kartlar
yerine bunları okur:

```
GET https://www.gamegaraj.com/<kategori-yolu>/?page=N      (1'den başlar, sayfa başına 24 ürün)
```

- `<script type="application/ld+json">` içindeki `ItemList`: `numberOfItems` (kategorinin toplam ürün
  sayısı), her ürün için `url`, `name`, `sku`, `offers.price`, `offers.availability`.
- `var ga4Data = {...}` (Google Analytics verisi): `item_id` (= sku), `item_brand`, `item_category`,
  `discount`, `in_stock`.

Sayfa sayısı `ceil(numberOfItems / 24)`. Üst kategori bütün alt kategorilerin ürünlerini listeler
(`bilgisayar-parcalari/` = 464 ürün), bu yüzden üst kategoriler gezilir. İstekler `curl_cffi` ile Chrome
parmak iziyle atılır; önce ana sayfa ziyaret edilir. 2026-12-18'de ev IP'sinden ~70 istekte doğrulama,
403 veya 429 görülmedi; sayfa başına ~0,2-0,5 sn.

- `price` listede görünen fiyat, `discount` GA4 verisindeki indirim, `regular_price` = `price + discount`.
- Stokta olmayan ürünler listede kalır (`in_stock = False`, fiyatlı).
- `sub_category_number`: sitenin kendi üst kategorisi (`SITE_CODES`: Laptop ve OEM Paketler = Bilgisayar,
  Bilgisayar Parçaları = Çevre birimleri); isim kuralı sadece "aksesuar" derse kazanır. Çevre Birimleri ve
  Oyuncu Ekipmanları `tuik08.classify_any` ile isimden sınıflanır.
- Aynı ürün birden fazla kategoride çıkarsa ilk görüldüğü yerde tutulur (`product_code` = sku).
- Sitemap'teki `bilgisayar/oyun-bilgisayarlari/`, `bilgisayar/masaustu-bilgisayarlar-/` ve
  `bilgisayar/all-in-one-pc/` sitenin kendisinde HTTP 500 veriyor (menüde yoklar); scraper bunları
  tekrar denemeden geçer.
- `--all-categories`: `/categories.xml` içindeki, üst kategorisi listede olmayan tüm kategoriler
  (kampanya sayfaları dahil, marka sayfaları hariç; 2026-12-18'de 26 kategori).

Site büyüklüğü (2026-12-18, `--all-categories` tam çalışma): kategori sayaçları toplamı 833 (tekrarlar
dahil), tekilleştirilmiş fiyatlı ürün 702 (418'i stokta). `/products.xml` 1.595 ürün URL'si listeliyor,
buna satıştan kalkmış ürünler de dahil.

robots.txt kategori sayfalarını yasaklamıyor (`/sepet/`, `/hesabim/`, `/tr/`, `product-custom` yasak).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Gamegaraj/gamegaraj_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Gamegaraj/gamegaraj_scraper.py                      # tam çalışma
python InflationItems/Codes/08_Communication/Gamegaraj/gamegaraj_scraper.py --category laptop/
python InflationItems/Codes/08_Communication/Gamegaraj/gamegaraj_scraper.py --all-categories     # tüm site
```

Tam çalışma ~35 sayfa isteği, ~1-2 dakika.

## Çıktı

`InflationItems/Datas/08_Communication/Gamegaraj/gamegaraj_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, gamegaraj_category, brand, regular_price, discount, in_stock, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
