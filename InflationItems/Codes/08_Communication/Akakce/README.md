# Akakçe scraper

Akakçe bir fiyat karşılaştırma sitesi: her ürün kartında o ürünü listeleyen mağazalar arasındaki **en düşük
fiyat** ("En Ucuz") ve teklif sayısı var. Kendi stoğu yok; `price` = kartta görünen en düşük fiyat.

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (Akakçe yaprak kategorisi, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Cep Telefonu |
| Bilgisayar | ✅ | Laptop ve Notebook, Masaüstü Bilgisayar, Oyun Bilgisayarı, All in One PC, Mini/Mikro PC, Tablet |
| Bilgisayar çevre birimleri | ✅ | Monitör, Bilgisayar Bileşenleri, Çevre Birimleri, Yazıcı, Veri Depolama, Network Ürünleri |
| Ses ve görüntü ekipmanı | ✅ | Bluetooth Kulaklık, Kulaklık, Bluetooth Hoparlör, Ses Sistemleri, Sinema Sistemi, Projeksiyon |
| Televizyon | ✅ | Televizyon |
| Diğer iletişim cihazları | ✅ | Giyilebilir Teknoloji (akıllı saat, bileklik), Telsiz, GPS Takip Cihazı |
| Bilgi ve iletişim aksesuarları | ✅ | Telefon Aksesuarları, Şarj Ürünleri, Bilgisayar Aksesuarları, TV Aksesuarı |
| Hizmet kalemleri | — | |

Varsayılan kapsam: `/tum-kategoriler/` ağacında Elektronik altındaki dört grup (Bilgisayar-Donanım, Telefon
Ürünleri ve Aksesuarları, TV-Ses-Görüntü Sistemleri, Fotoğraf-Kamera), 354 yaprak kategori.

## Nasıl çalışır

Sayfalar sunucuda üretilen HTML (JSON uç noktası bulunamadı). Ev IP'sinden `curl_cffi` (Chrome parmak izi)
ile 200 dönüyor; başka bir ağdan "Your request was blocked." sayfası görülmüştü, scraper bu sayfayı görürse durur.

```
GET https://www.akakce.com/<yaprak>.html        1. sayfa
GET https://www.akakce.com/<yaprak>,N.html      N. sayfa (2..50)
```

- Sayfa başına 32 ürün, `ul#CPL > li[data-pr]`. Kart: `data-pr` ürün no, `data-mk` marka, `data-cp` teklif
  sayısı, `h3.pn_v8` ad, `span.pt_v9` en düşük fiyat, `span.db_v9 i` indirim rozeti.
- **Site 50. sayfada duruyor** (51. sayfa 404): bir liste en fazla 1.600 ürün gösterir. Sayfadaki
  "N farklı ..." sayacı (`span.cti_v8`) listedeki toplamı verir; 1.600'ü aşan yapraklar log'da yazılır.
- `--expand-filters`: 1.600'ü aşan yapraklarda yaprağın bağlandığı filtre sayfalarını da gezer
  (`/<yaprak>/<filtre>.html`: marka, model, renk...), ürün no ile tekilleştirir. En büyük yapraklarda
  (Telefon Kılıfı 89 bin) bu da her ürüne ulaşmaz.
- En ucuz fiyatı veren mağaza listede yok (sadece ürün sayfasında), kaydedilmiyor.
- `sub_category_number`: cihaz yapraklarında Akakçe kategorisi (`SITE_CODES`), isim kuralı aksesuar / çevre
  birimi / sepet dışı derse o kazanır; diğer yapraklar `tuik08.classify_any(ad, yaprak adı)` (grup adı ipucuna girmez: "Bilgisayar, Donanım" her ürünü bilgisayar yapıyordu).
- robots.txt `/<yaprak>.html` ve `/<yaprak>,N.html` adreslerine izin veriyor; sorgu parametreli adresleri
  (`?s=`, `?sayfa=`...) yasaklıyor, scraper bunları kullanmıyor.

## Sitenin büyüklüğü (2026-12-18)

Üst kategori sayfalarındaki sayaçların toplamı (tekrar eden gruplar bir kez sayıldı) **~23,6 milyon ürün**;
Elektronik'in dört teknoloji grubu ~5,2 milyon (Bilgisayar-Donanım 3,44 M, Telefon 1,49 M, TV-Ses 236 bin,
Fotoğraf 40 bin). Bunların çoğu tek teklifli pazaryeri ürünü (kılıf, yedek parça...). Liste başına 1.600 sınırı
yüzünden sayfalama ile ulaşılabilen kısım bundan çok daha az.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4 lxml
python InflationItems/Codes/08_Communication/Akakce/akakce_scraper.py --limit 100                 # kısa deneme
python InflationItems/Codes/08_Communication/Akakce/akakce_scraper.py                             # TÜİK 08 yaprakları
python InflationItems/Codes/08_Communication/Akakce/akakce_scraper.py --category cep-telefonu --expand-filters
python InflationItems/Codes/08_Communication/Akakce/akakce_scraper.py --all-categories            # tüm site (3.845 yaprak)
```

Yanıt süresi istek başına ~0,1-0,2 sn; asıl süre istekler arası 0,8-1,6 sn bekleme. Varsayılan çalışma en fazla
354 × 50 sayfa demek, ama yaprakların çoğu birkaç sayfa.

## Çıktı

`InflationItems/Datas/08_Communication/Akakce/akakce_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, category_group, brand, offer_count, discount_pct, listing, product_id, url`
(`listing` ürünün bulunduğu liste sayfası; filtre sayfasından geldiyse filtre adresi)
