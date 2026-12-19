# Reeder scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki `product_type`, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | cep telefonu |
| Bilgisayar | ✅ | tablet, laptop / bilgisayar türleri (varsa) |
| Bilgisayar çevre birimleri | ? | ayrı tür görülmedi, isimle sınıflanır |
| Ses ve görüntü ekipmanı | ✅ | hoparlör, kulaklık |
| Televizyon | ? | ayrı tür görülmedi, isimle sınıflanır |
| Diğer iletişim cihazları | ? | akıllı saat (varsa) |
| Bilgi ve iletişim aksesuarları | ✅ | Powerbank, aksesuar türleri |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (atlanıyor, `SKIP_TYPES`): Kitap, kahve makinesi, süpürge, fan, araba, scooter. `--all-types` ile
bunlar da yazılır. Oyun konsolu gibi diğer yeniden satılan ürünler atlanmaz, `tuik08.classify_any` ile isimden
sınıflanır.

## Nasıl çalışır

reeder.com.tr bir Shopify mağazası. Tüm katalog Shopify'ın açık JSON ucundan gelir:

```
GET https://reeder.com.tr/products.json?limit=250&page=N
```

`products` listesi döner (sayfa 1'den başlar, en fazla 250 ürün). Boş liste ya da 250'den az ürün gelince
durulur. İstekler `curl_cffi` ile Chrome parmak iziyle atılır.

- Her ürünün bir veya birkaç `variants` kaydı (renk / hafıza) var. Her varyant bir satırdır; `product_name`
  = ürün adı + varyant adı (`Default Title` hariç).
- `price` varyantın satış fiyatı, `regular_price` üstü çizili fiyat (`compare_at_price`, satıştan yüksekse),
  `in_stock` = `available`, `product_code` = SKU.
- `sub_category_number`: `product_type` bir cihaz türüyse (`TYPE_CODES`) o kod, isim kuralı aksesuar /
  çevre birimi / sepet dışı derse o kazanır. Diğer türler isimle sınıflanır.
- Önce ana sayfa ziyaret edilir: 2026-12-18'de ana sayfasız doğrudan `products.json` isteği HTTP 429 aldı,
  ana sayfadan sonra 200 döndü. 429 gelirse scraper tekrar denemeden durur.
- `--all-categories`: tüm mağaza (`--all-types` + sayfa sınırı yok). 2026-12-18: **277 ürün / 277 varyant**
  (2 istek: 250 + 27), istek ~0,3 sn.

Not: reeder.com.tr/robots.txt `/products.json` uç noktasını yasaklamıyor (sepet, ödeme ve `/recommendations/products`
gibi uçlar yasak). Mağaza Reeder'in kendi ürünleri dışında Apple, Sony gibi markaları ve kitap da satıyor.

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Reeder/reeder_scraper.py --limit 100   # kısa deneme
python InflationItems/Codes/08_Communication/Reeder/reeder_scraper.py               # tam çalışma
python InflationItems/Codes/08_Communication/Reeder/reeder_scraper.py --all-categories   # tüm mağaza
```

Tam çalışma birkaç sayfa (250 ürün / sayfa) ve birkaç saniye sürer.

## Çıktı

`InflationItems/Datas/08_Communication/Reeder/reeder_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, brand, regular_price, in_stock, product_code, variant, product_id, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
