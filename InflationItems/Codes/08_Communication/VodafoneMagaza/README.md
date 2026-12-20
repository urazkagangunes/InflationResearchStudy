# Vodafone Mağaza (Faturaya Ek) scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki sekme, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Telefonlar, Yenilenmiş |
| Bilgisayar | ✅ | Tablet-Bilgisayar |
| Ses ve görüntü ekipmanı | ✅ | Aksesuarlar (HEARABLE: kulaklık, hoparlör) |
| Diğer iletişim cihazları | ✅ | Giyilebilir (akıllı saat, bileklik) |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuarlar (ENERGY: şarj, powerbank) |
| Televizyon | — | |

## Nasıl çalışır

Eski `vodafone.com.tr/cihazlar/telefonlar` adresi kalktı (404). Cihaz mağazası artık `/faturaya-ek/<sekme>`
altında, Next.js (pages router). Her sekme sayfası tüm ürün listesini `__NEXT_DATA__` içinde getiriyor
(sayfalama yok):

```
GET https://www.vodafone.com.tr/faturaya-ek/<sekme>             -> pageProps.deviceList
GET https://www.vodafone.com.tr/faturaya-ek/<familyId>/p/<sekme> -> pageProps.detail.products (varyantlar)
```

Vodafone cihazları faturaya taksitle satıyor; listede tek bir plan görünüyor ("Ayda ₺3099 x12 Ay").
Ürün sayfası her varyant (renk/hafıza) için tüm planları (12/6/3 ay), bazı ürünlerde kredi kartı tek çekim
fiyatını (`creditCardOffers`, x1) ve stok durumunu veriyor. Varsayılan çalışma her ürün ailesi için ürün
sayfasını açar (1 istek), her varyant bir satır olur:

- `price_type = cash` → kredi kartı tek çekim fiyatı (açık olan teklif varsa).
- `price_type = installment_total` → toplamı en düşük taksit planı (aylık × ay). Plan `installment_monthly`,
  `installment_months`; tüm planlar `offers` kolonunda (`12x3099|6x5829|3x10099|kk1x...`).

`--no-details` sadece liste sayfalarını okur (7 istek): aile başına bir satır, listede görünen plan.

`sub_category_number`: sitenin `productType` (PHONE, TABLET, Secondhand) ve `productSubType` (HEARABLE,
WEARABLE, ENERGY) alanları; isim kuralı aksesuar derse (kordon, kılıf) o kazanır.

Site boyutu (2026-12-18, liste sayfalarındaki ürün sayısı): 895 ürün ailesi (Telefonlar 172, Tablet-Bilgisayar
90, Giyilebilir 157, Aksesuarlar 219, Yenilenmiş 257, İlk Teknoloji Dünyam 13 (bir kısmı tekrar),
Yeni Nesil Ürünler 0). Mağazanın tamamı teknoloji; `--all-categories` varsayılanla aynı listeyi gezer.

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/VodafoneMagaza/vodafonemagaza_scraper.py --limit 100   # kısa deneme
python InflationItems/Codes/08_Communication/VodafoneMagaza/vodafonemagaza_scraper.py               # tam mağaza
python InflationItems/Codes/08_Communication/VodafoneMagaza/vodafonemagaza_scraper.py --no-details  # sadece liste
python InflationItems/Codes/08_Communication/VodafoneMagaza/vodafonemagaza_scraper.py --category telefonlar
```

Tam çalışma ~900 ürün sayfası, istek arası ~1 sn beklemeyle ~20 dakika.

## Çıktı

`InflationItems/Datas/08_Communication/VodafoneMagaza/vodafonemagaza_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, product_type, product_sub_type, brand, price_type, cash_price, installment_monthly, installment_months, offers, in_stock, seller, capacity, color, handset_code, product_id, family_id, url`

## Bilinen sınırlar

- Fiyatların çoğu taksit toplamı (peşin değil); `price_type` kolonu ayırıyor. Hangi planın gösterildiği
  kampanyaya göre değişebilir, bu yüzden toplamı en düşük plan seçiliyor.
- `vodafone.com.tr/faturaya-ek/sitemap.xml` 30 sn'de yanıt vermedi; kullanılmıyor.
