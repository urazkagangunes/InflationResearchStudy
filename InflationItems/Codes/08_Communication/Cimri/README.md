# Cimri scraper

Fiyat karşılaştırma sitesi: her ürün için sitede görünen **en düşük fiyat** ve **teklif (fiyat) sayısı** kaydedilir.

> **Durum 2026-12-18: ENGELLİ.** Ev IP'sinden `curl_cffi` (Chrome) ile ana sayfa 200 dönüyor ama her kategori
> sayfası (`/cep-telefonlari`) ve `/sitemap.xml` HTTP 403 + Cloudflare JS doğrulaması ("Güvenlik doğrulaması |
> Cimri", "Enable JavaScript and cookies to continue") veriyor. Doğrulama çözülmüyor; scraper bu sayfayı görünce
> tekrar denemeden durur (çıkış kodu 1, dosya yazılmaz). Gömülü JSON anahtarları bu yüzden hâlâ doğrulanmadı.
>
> Açık kalan yol sadece site haritası: `/sitemaps/sitemap.xml` → `product.xml` (59 dosya × 50.000):
> **2.900.927 ürün adresi** (kitaplar dahil tüm site; fiyat yok), `category.xml` 4.706 kategori.
> Ürün sayfaları da aynı korumanın arkasında olduğu için bu adreslerden fiyat okunamıyor.

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Cep Telefonları |
| Bilgisayar | ✅ | Dizüstü Bilgisayar, Oyun Bilgisayarı, Bilgisayarlar, Tablet, Monitör / All in One PC |
| Bilgisayar çevre birimleri | ✅ | Çevre Birimleri, Yazıcılar, SSD, Ekran Kartları |
| Ses ve görüntü ekipmanı | ✅ | Bluetooth Kulaklık, Medya Oynatıcı, Görüntü Sistemleri, Dijital Fotoğraf Makineleri, Aksiyon Kameralar |
| Televizyon | ✅ | Televizyonlar |
| Diğer iletişim cihazları | ✅ | Akıllı Saat, Giyilebilir Teknoloji |
| Bilgi ve iletişim aksesuarları | ✅ | Telefon Aksesuarları, TV Aksesuarları, Powerbank, Sabitleyiciler |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (taranmıyor): Küçük Ev Aletleri, Beyaz Eşya, Isıtma-Soğutma, Oyun Konsolları.

## Nasıl çalışır

Cimri'nin herkese açık bir JSON API'si yok (GraphQL ucu `/api/cimri` robots.txt'te yasak). Kategori
sayfaları sunucuda üretiliyor ve sayfa verisini gömülü JSON olarak taşıyor:

```
GET https://www.cimri.com/<kategori>?page=N
<script id="__OCTOPUS_DATA__" type="application/json">{"props": {"pageProps": ...}}</script>
```

- Scraper JSON'u gezer, `title` + `topOffers` içeren her nesneyi ürün kabul eder; fiyat = teklifler
  içindeki en düşük `price`, `lowest_merchant` o teklifin satıcısı. Teklif sayısı `offerCount` vb.
  anahtarlardan okunur (`OFFER_COUNT_KEYS`).
- Gömülü JSON yoksa / ürün çıkmazsa HTML kartlarına düşer ("En Ucuz ... TL", "N fiyatı incele").
  Bu yedek yol düz HTML ayrıştırmasıdır, site tasarımı değişince bozulur. `source` kolonu hangi yolun
  kullanıldığını gösterir.
- 2026-12-18 tarayıcıda kontrol: /cep-telefonlari "2.584 Ürün", 50 sayfa, `?page=2` çalışıyor; kartlarda
  en ucuz fiyat ve "N fiyatı incele" var. JSON anahtarları üçüncü taraf koddan; tarayıcıda ham JSON
  görülemedi (ilk çalıştırmada `source` kolonuna bakın).
- Cimri kategori başına en fazla 50 sayfa gösteriyor; `--max-pages` (varsayılan 50) bunu sınırlar.
  Arama sonuçlarında tek teklifli pazaryeri ürünleri de olabiliyor (`offer_count` = 1).

Not: robots.txt `/api/`, `*?q=*`, `*sort=*`, `*filtre=*` vb. adresleri yasaklıyor; kategori sayfaları ve
`?page=` serbest. robots.txt'te `Content-Signal: ai-train=no` satırı var.

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Cimri/cimri_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Cimri/cimri_scraper.py                      # tam çalışma
python InflationItems/Codes/08_Communication/Cimri/cimri_scraper.py --category cep-telefonlari --max-pages 5
python InflationItems/Codes/08_Communication/Cimri/cimri_scraper.py --all-categories     # category.xml'deki 4.706 kategori
```

Tam çalışma 22 kategori × en fazla 50 sayfa, istek başına ~1 sn bekleme ile yaklaşık 20-30 dakika sürer.

## Çıktı

`InflationItems/Datas/08_Communication/Cimri/cimri_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, offer_count, lowest_merchant, top_offer_count, source, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
