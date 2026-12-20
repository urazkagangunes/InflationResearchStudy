# Vestel scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | Vestel sitesinde artık telefon satılmıyor |
| Bilgisayar | — | Tablet / bilgisayar satılmıyor |
| Bilgisayar çevre birimleri | — | |
| Ses ve görüntü ekipmanı | ✅ | Kulaklıklar, Bluetooth Hoparlörler |
| Televizyon | ✅ | Televizyonlar (tüm TV'ler) |
| Diğer iletişim cihazları | ✅ | Akıllı Saatler |
| Bilgi ve iletişim aksesuarları | ✅ | Akıllı Saat Kordonu, Televizyon Aksesuar ve Bakım Ürünleri (kumanda vb.), Hareketli Televizyon Stantları |

`--all-categories` ile mağazanın tamamı taranır: beyaz eşya, ankastre, küçük ev aletleri, klima/ısıtıcı,
akıllı ürünler, şarj istasyonu, yedek parça ve aksesuarlar.

## Nasıl çalışır

vestel.com.tr ürün listeleme sayfalarını (PLP) sunucuda basıyor. Gridin kendi sonsuz kaydırma
script'i sonraki partiyi şu adresten çekiyor; scraper da aynısını kullanır:

```
GET https://www.vestel.com.tr/<slug>-c-<id>?page=N&dropListingPageSize=96&contentOnly=true
```

- `contentOnly=true` sadece grid bölümünü döndürür; `dropListingPageSize` dikkate alınıyor (96 ile
  denendi), grid `data-total-pages` taşır.
- Kart: `<div class="plp-card ..." data-product-id data-an-product-code data-an-product-name data-an-brand
  data-an-product-type data-an-sub-product-type data-an-original-price data-an-quantity>` (analitik
  alanları). `price` = `.plp-card-price__sale` (herkese gösterilen fiyat), `member_price` =
  `.plp-card-price__member-amount` (Vestel üyelerine özel), `regular_price` = üstü çizili liste fiyatı.
- Üst sekmeler (`tv-ses-c-2`, `beyaz-esya-c-1` ...) gridsiz vitrin sayfaları, bu yüzden mega menünün
  kolon başlığı kategorileri gezilir.
- `quantity` = kartın `data-an-quantity` değeri. Anlamı doğrulanmadı (0 olan ürünlerde de "İNCELE"
  butonu ve fiyat var), stok bayrağına çevrilmedi.
- `sub_category_number`: TÜİK 08 kategorilerinde Vestel'in kategorisi (`SITE_CODES`), isim kuralı
  aksesuar / sepet dışı derse o kazanır; diğer kategoriler `classify_any` ile.
- Aynı ürün birden fazla kategoride çıkarsa ilk görüldüğü yerde tutulur (`product_id` ile).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Vestel/vestel_scraper.py --limit 100
python InflationItems/Codes/08_Communication/Vestel/vestel_scraper.py                    # TÜİK 08 (~8 istek)
python InflationItems/Codes/08_Communication/Vestel/vestel_scraper.py --all-categories   # tüm mağaza (~44 istek, ~3-4 dk)
python InflationItems/Codes/08_Communication/Vestel/vestel_scraper.py --category televizyonlar-c-26
```

## Çıktı

`InflationItems/Datas/08_Communication/Vestel/vestel_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, product_type_group, product_type, sub_product_type, brand, regular_price, member_price, original_price, quantity, product_id, product_code, url`
(ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))

## Bilinen sınırlar

- Sayfalar ağır (96 ürünlük sayfa ~1-2 MB, 20-30 sn); istek süresi ürün sayısıyla artıyor.
- Tüm mağaza 2026-12-18'de 744 ürün; `product.xml` sitemap'inde 817 URL var (aradaki fark büyük ihtimalle
  satıştan kalkmış ürünler).
- robots.txt `/api/` ve `/search?` yasaklıyor; kullanılan kategori adresleri yasak değil.
