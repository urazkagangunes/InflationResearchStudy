# Casper scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ⚠️ | Telefon (11 kart, 2026-12-18'de hepsi stokta yok, fiyat gösterilmiyor) |
| Bilgisayar | ✅ | Laptop Bilgisayar, Kurumsal Laptop, Gaming Laptop, Masaüstü, Masaüstü Oyun Bilgisayarı, All In One, Mini PC, Tablet |
| Bilgisayar çevre birimleri | ✅ | Excalibur Monitör, Nirvana Monitör, Aksesuar (klavye-mouse seti) |
| Ses ve görüntü ekipmanı | — | |
| Televizyon | — | |
| Diğer iletişim cihazları | — | |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuar (çanta vb.) |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Sitenin tamamı 08 kapsamında; `--all-categories` kabul edilir ama bir şey değiştirmez. Taranmayanlar:
Kurumsal Çözümler, blog, destek sayfaları (ürün listesi değil).

## Nasıl çalışır

**Düz HTML ayrıştırması.** casper.com.tr kendi altyapısını kullanıyor; JSON liste ucu bulunamadı.
Kategori sayfaları sunucuda üretiliyor ve tüm kartlar tek sayfada:

```
GET https://www.casper.com.tr/<kategori>        ör. /laptop-bilgisayar
```

- Her kart `/<slug>-p-<seri id>-<ürün id>` adresine bağlanır, seri adını ("Casper Nirvana S100"),
  model kodunu ("S100.1362-BE00A-G-F"), eski ve güncel fiyatı ("53.705 TL", "51.557 TL", "%4") gösterir.
  Scraper HTML'i ürün id'sine göre parçalara böler ve bu alanları okur. `price` = güncel (düşük) fiyat,
  `regular_price` = üstü çizili fiyat.
- Stokta olmayan kartlarda ("Stoğa Gelince Haber Ver") fiyat yok, bunlar atlanır (logda sayısı yazılır).
- Sayfalama yok: `?page=2` aynı kartları veriyor (2026-12-18 canlı kontrol), bu yüzden kategori başına tek
  istek atılır (`--max-pages 1` varsayılan).
- `sub_category_number`: sitenin kategorisi (`SITE_CODES`); isim kuralı sadece aksesuar / çevre birimi derse
  kazanır (isim kuralının "bilinmiyor" (`0`) demesi site kategorisini ezmez: "Casper Nirvana M300" mini PC
  bilgisayardır).
- Sitemap'te (`/sitemaps/product/product-1..9.xml`) ~81.000 ürün adresi var: bunlar "Özelleştir" ile
  oluşturulan konfigürasyon varyantları (RAM / SSD / işletim sistemi kombinasyonları), listede görünmezler
  ve fiyatları ürün sayfasında. Scraper listede görünen modelleri tarar.

Not: robots.txt sadece `/download*` ve `/*?q=` adreslerini yasaklıyor.

## Hacim (2026-12-18)

12 kategoride 322 kart: 230 fiyatlı + 92 stokta yok (fiyatsız). Tam çalışma 13 istek (ana sayfa + 12
kategori), istek başına ~0,4 sn, toplam ~40 sn.

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Casper/casper_scraper.py --limit 100         # kısa deneme
python InflationItems/Codes/08_Communication/Casper/casper_scraper.py                     # tam çalışma
python InflationItems/Codes/08_Communication/Casper/casper_scraper.py --category laptop-bilgisayar
```

## Çıktı

`InflationItems/Datas/08_Communication/Casper/casper_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, series, model_code, regular_price, discount_pct, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
