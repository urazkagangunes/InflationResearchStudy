# Gaming.gen.tr scraper

gaming.gen.tr oyuncu bilgisayarı / donanım mağazası (WordPress + WooCommerce); sitenin tamamı teknoloji ürünü.

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | |
| Bilgisayar | ✅ | Notebook (Gaming Laptop, Laptop, Premium), Masaüstü Bilgisayarlar, Tavsiye Sistemler, Tablet/iPad |
| Bilgisayar çevre birimleri | ✅ | Bilgisayar Bileşenleri, Monitör, Klavye, Mouse, Ağ ürünleri |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık, Ses Sistemleri, Projeksiyon |
| Televizyon | az | TV |
| Diğer iletişim cihazları | az | Akıllı Saat |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuar, Laptop Aksesuarları |
| Hizmet kalemleri | — | |

## Nasıl çalışır

Sitenin HTML sayfaları (ana sayfa, `robots.txt`, `sitemap.xml` dahil) tarayıcı olmayan her istemciye 403
"Checking your browser" iş-kanıtı (hashcash) sayfası döndürüyor. **Scraper bu doğrulamayı çözmez.** Sitenin
kendi blok sayfalarının kullandığı herkese açık WooCommerce Store API'si doğrulamasız cevap veriyor:

```
GET https://www.gaming.gen.tr/wp-json/wc/store/v1/products?per_page=100&page=N[&category=<id>]
```

- JSON liste + `X-WP-Total` / `X-WP-TotalPages` başlıkları (2026-12-18: 4.138 ürün, 100'lük 42 sayfa).
- Fiyatlar kuruş cinsinden metin: `"11299900"` = 112.999,00 TL (`currency_minor_unit` = 2).
- `_fields` parametresi sunucuda yasak (nginx 403), her sayfa tam ürün nesnesi taşıyor: 100 ürün ~3 MB,
  istek başına ~8-10 sn.
- Stokta olmayan ürünlerin çoğunda fiyat `"0"`; composite (hazır sistem, "Tavsiye Sistemler") ürünlerde fiyat
  bu API'de her zaman `"0"`. Fiyatsız ürünler atlanır, sayısı log'a yazılır (ilk 200 üründe 98).
- Kategoriler: `/wp-json/wc/store/v1/products/categories` (105). `--category` slug, ad ya da id alır.
- Site tamamen bilgisayar donanımı sattığı için varsayılan çalışma ve `--all-categories` aynı: tüm katalog.
- `sub_category_number`: `SITE_CODES`'taki kategorilerde sitenin kategorisi (isim kuralı aksesuar / çevre birimi
  / sepet dışı derse o kazanır), diğerlerinde `tuik08.classify_any(ad, kategoriler)`.
- `robots.txt` da doğrulama arkasında olduğu için okunamadı.

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/GamingGenTr/gaminggentr_scraper.py --limit 100     # kısa deneme
python InflationItems/Codes/08_Communication/GamingGenTr/gaminggentr_scraper.py                 # tüm katalog (42 istek, ~7 dk)
python InflationItems/Codes/08_Communication/GamingGenTr/gaminggentr_scraper.py --category gaming-laptop
```

## Çıktı

`InflationItems/Datas/08_Communication/GamingGenTr/gaminggentr_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, brand, regular_price, sale_price, on_sale, in_stock, product_type, product_id, sku, url`
