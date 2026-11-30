# Beymen teknoloji scraper (sunucu)

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (Beymen "Teknoloji" kategorisi 95935, 2026-10-10 verisinden örnek) |
|---|---|---|
| Cep telefonu | ✅ | iPhone 17 / 17 Pro akıllı telefonlar |
| Bilgisayar | ✅ | Dizüstü bilgisayarlar (ThinkPad, Legion, ROG), tabletler |
| Bilgisayar çevre birimleri | ✅ | Monitör, klavye, mouse, yazıcı, harici disk |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık, hoparlör, fotoğraf makinesi, projeksiyon cihazı |
| Televizyon | ✅ | Smart / QNED / Crystal UHD TV'ler |
| Diğer iletişim cihazları | ✅ | Akıllı saatler (Garmin Venu, Huawei Watch GT) |
| Bilgi ve iletişim aksesuarları | ✅ | Telefon / laptop kılıfları, şarj cihazları, saat kordonları |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (aynı CSV'ye yazılır): oyun konsolları ve VR gözlükleri, küçük ev aletleri
(süpürge, kahve makinesi, ütü), kişisel bakım cihazları. Bunlar kendi gruplarının TÜİK kalem kodunu alır
(ör. süpürge `0531401`, saç kurutma `1311103`; `category_number` koda göre); sepette karşılığı olmayanlar `0` (ürün adından `tuik08.classify`).

## Nasıl çalışır

Beymen'in listeleme API'si (`/api/product/list`, `categoryId=95935`) Akamai arkasında.
Çoğu çalıştırmada Chrome TLS parmak izli `curl_cffi` istemcisi cookie olmadan geçer ve tarayıcı
açılmaz. API sadece 403 dönerse tek bir headless undetected-chromedriver açılır, Akamai
cookie'leri alınıp diske yazılır (`.beymen_cookies.json`, git'te yok sayılıyor) ve istekler
`curl_cffi` ile devam eder. Toplu isteklerden önce tarayıcı her zaman kapatılır.

Bir sayfa 6 denemede (5-60 sn bekleme) alınamazsa tarama durmaz: sayfa atlanır, sonraki sayfalarla devam
edilir ve atlanan sayfalar en sonda yeni bir oturumla tekrar denenir. Üst üste 5 sayfa başarısız olursa
(API çökmüş) durur. Sonunda hâlâ eksik sayfa varsa veri yine kaydedilir ama çıkış kodu 1 olur, yani
`log.txt`'de FAILED görünür.

## Çalıştırma

```bash
python InflationItems/Codes/08_Communication/Beymen/scraper.py
```

Sunucuda `bin/run_scraper.sh beymen` ile her gün 02:00'de çalışır (`deploy/scraper-server/`).
Aynı kategoriyi SeleniumBase ile çeken eski `BeymenTech` scraper'ı 2026-10-27'de kaldırıldı;
geçmiş çıktısı aynı klasörde `beymen_tech_*.csv` olarak duruyor.

## Çıktı

`InflationItems/Datas/08_Communication/Beymen/beymen_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, UrunID` (ilk dört kolon bkz. `../README.md`;
`UrunID` Beymen'in ürün ID'si). Tarih dosya adında; eski dosyalardaki `Tarih` kolonu 2026-10-27'de silindi.
