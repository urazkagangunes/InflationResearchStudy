# İncehesap scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Cep Telefonu |
| Bilgisayar | ✅ | Notebook, Tablet, Masaüstü Bilgisayar, Hazır Sistem, Mini PC, All In One PC |
| Bilgisayar çevre birimleri | ✅ | Monitör, Klavye, Mouse, Web Kamera, bileşenler (İşlemci, Anakart, RAM, Ekran Kartı, Kasa, PSU, Soğutucu, Fan, Optik Sürücü), depolama (SSD, Harddisk, Taşınabilir Disk/SSD, USB Bellek, Hafıza Kartı, NAS), ağ (Modem, Router, Access Point, Menzil Genişletici, Switch, Kablosuz Adaptör), Yazıcı, Tarayıcı, Kartuş |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık ve Mikrofon, Bluetooth Kulaklık, Yayıncı Mikrofonu, Hoparlör, Projektör |
| Televizyon | — | |
| Diğer iletişim cihazları | ✅ | Akıllı Saat |
| Bilgi ve iletişim aksesuarları | ✅ | Cep Telefonu Aksesuarı, Powerbank, Notebook Aksesuarı, Kablo ve Dönüştürücü, Network Kablo, USB Ürünler, Harddisk Aksesuarı, Mouse Pad, Monitör Askı Aparatı, Kulaklık / Mouse Standı, TV Aksesuarı |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (taranmıyor): klima, hava temizleyici, süpürge, fırın, ütü, mutfak aletleri, saç bakım, konsol
aksesuarı, drone, oyuncu koltuğu / masası, 3D yazıcı, UPS / güç ürünleri, güvenlik kamerası, işletim sistemi.
`gaming-*` ve `en-ucuz-*` kategorileri aynı ürünlerin filtrelenmiş görünümü olduğu için ayrıca gezilmiyor.

## Nasıl çalışır

incehesap.com'da herkese açık bir liste API'si yok (`/ajax/*` robots.txt ile yasak ve sadece log / sepet
çağrıları için). Kategori sayfaları sunucuda HTML olarak üretiliyor ama her ürün kartı verisini gömülü
JSON özniteliği olarak taşıyor; scraper görünen metin yerine bu JSON'u okur:

```
GET https://www.incehesap.com/<slug>-fiyatlari/            1. sayfa
GET https://www.incehesap.com/<slug>-fiyatlari/sayfa-N/    N. sayfa

<a class="product ..." href="/<ad>-fiyati-<id>/" data-product='{"id":..,"name":..,"price":..}'
   data-gaitem='{"item_name":..,"item_brand":..,"item_category":..,"price":..}'>
```

Sayfa "... kategorisindeki N adet ürün listelenmektedir." der ve diğer sayfalara `sayfa-N/` bağlantısı
verir (sayfa başına 18 ürün); scraper görünen en büyük `sayfa-N` numarasına kadar (her sayfada
güncellenir, en fazla `--max-pages`, varsayılan 50) gezer. İstekler `curl_cffi` ile Chrome parmak iziyle
atılır (site Cloudflare arkasında; 2026-12-18'de ev IP'sinden ~120 istekte hiç doğrulama / 403 / 429
görülmedi, sayfa başına ~0,5-1 sn).

- Sadece `#product-grid` altındaki kartlar okunur. Sayfada ayrıca "çok satanlar" kaydırıcısı ve yan
  listeler var (2026-12-18 canlı denemede bir sayfada 66 `data-product` kartı vardı, 18'i kategoriye ait).
- `price` kartın JSON'undaki fiyat (yoksa karttaki "98.999 TL" metni). Stokta olmayan ürünlerin
  JSON'unda `"price": 0` var ve fiyat görünmüyor; bu kartlar CSV'ye yazılmaz.
- Ürünler `product_code` (ürün id) ile tekilleştirilir; `category` ürünün ilk görüldüğü sayfa,
  `incehesap_category` kartın kendi JSON'undaki kategori.
- `sub_category_number`: `tuik08.classify_any(ürün adı, JSON kategorisi + sayfa kategorisi)`.
- `in_stock`: kartta "Tükendi" / "Stokta yok" yazıyorsa `False`.
- `--all-categories`: `/sitemap/categories.php` içindeki tüm kategoriler (2026-12-18'de 103 kategori;
  `gaming-*`, `en-ucuz-*`, `pc-hocasi-*` filtre görünümleri hariç). Ana kategoriler (`aksesuar`,
  `network-urunleri`, ...) ürün sayacı göstermiyor, ürünleri alt kategorilerden gelir.

Site büyüklüğü (2026-12-18): kategori sayaçlarının toplamı 6.231 ürün (tüm site, `--all-categories
--max-pages 1` ile okundu; TÜİK 08 dışı küçük ev aletleri, güvenlik kamerası, UPS vb. dahil). Ürün
sitemap'i (`/sitemap/products.php?page=1..4`) 17.468 URL listeliyor, buna satıştan kalkmış ürünler de dahil.

Not: robots.txt sadece `/uye/*` ve `/ajax/*` yollarını yasaklıyor; kategori sayfaları serbest. Kart
öznitelikleri değişirse scraper karttaki "TL" metnine düşer.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4 lxml
python InflationItems/Codes/08_Communication/Incehesap/incehesap_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Incehesap/incehesap_scraper.py                      # tam çalışma
python InflationItems/Codes/08_Communication/Incehesap/incehesap_scraper.py --category notebook-fiyatlari --max-pages 0
python InflationItems/Codes/08_Communication/Incehesap/incehesap_scraper.py --all-categories --max-pages 0   # tüm site
```

Tüm site yaklaşık 6.200 ürün / 18 = ~350 sayfa isteği; istek arası ~1,2 sn beklemeyle ~12-15 dakika.

## Çıktı

`InflationItems/Datas/08_Communication/Incehesap/incehesap_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, incehesap_category, brand, in_stock, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
