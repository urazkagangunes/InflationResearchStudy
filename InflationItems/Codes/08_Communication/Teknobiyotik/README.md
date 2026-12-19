# Teknobiyotik scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | |
| Bilgisayar | ✅ | Bilgisayar / All In One PC, Mini PC (mini bilgisayar, notebook, tablet). Oyuncu PC kategorileri bugün boş |
| Bilgisayar çevre birimleri | ✅ | Donanım (işlemci, anakart, RAM, ekran kartı, kasa, PSU, soğutma), Depolama, Çevre Birimleri (monitör, klavye, mouse, ağ, yazıcı), Yapay Zeka (sunucu bileşenleri) |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık, hoparlör, Ev Sineması (projeksiyon, soundbar) |
| Televizyon | ✅ | Taşınabilir TV (az) |
| Diğer iletişim cihazları | ✅ | Smart Device (akıllı saat) |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuar & Yazılım, Kablolar |
| Hizmet kalemleri | — | |

Varsayılan çalıştırmada taranmayanlar: elektronik (konsol, oyun, fotoğraf makinesi; bugün hepsi boş), oto /
bahçe / yapı market, süpermarket, enerji, arctic-store, outlet ve kampanya sayfaları. `--all-categories`
bunları da gezer.

## Nasıl çalışır

teknobiyotik.com Magento 1 üzerinde (Cloudflare CDN). Herkese açık JSON liste API'si yok; kategori sayfaları
sunucuda HTML üretiliyor ve fiyat kartta var. Sitenin kendi "Göster" seçicisi 500'e kadar çıkıyor:

```
GET https://www.teknobiyotik.com/<kategori>.html?limit=500          1. sayfa
GET https://www.teknobiyotik.com/<kategori>.html?limit=500&p=N      N. sayfa
```

- `p.amount`: "Gösterilen 1 - 500 / Toplam : 534" (tek sayfada "N Ürün").
- Kart `.products-grid li.item`: tam ad `h3.product-name a[title]` (link metni kısaltılmış), fiyat
  `.special-price .price` ya da `.regular-price .price`, liste fiyatı `.old-price .price`, havale fiyatı
  `.price_havale strong`, ürün id `#product-price-<id>`.
- "Stokta yok" kartlarında fiyat yok; CSV'ye yazılmaz (sayıları logda).
- Üst kategoriler çoğunlukla "anchor": alt kategorilerin bütün ürünlerini listeler (`donanim.html` = 534
  ürün). Bazıları (`bilgisayar.html`, `oyuncu-pc-gamer-pc.html`) ürünsüz açılış sayfası; `mini-pc.html`
  kardeş site minikpc.com'a yönlendiriyor. Bu durumda scraper sitemap'teki alt kategorilere iner.
- robots.txt `Crawl-delay: 5` istiyor; istekler arası 5-6,5 sn beklenir. Sayfa yanıtı ~0,3-1 sn
  (500 ürünlük sayfa ~2 sn, ~2 MB). 2026-12-18'de ev IP'sinden ~130 istekte doğrulama / 403 / 429 yok.
- `brand` ürün adının ilk kelimesi (kartta marka alanı yok).
- `sub_category_number`: sitenin yolu (`SITE_CODES`, en uzun önek): bilgisayar / mini PC = Bilgisayar,
  donanım / depolama / monitör = Çevre birimleri, akıllı saat = Diğer iletişim cihazları; isim kuralı
  sadece "aksesuar" derse kazanır. Diğerleri `tuik08.classify_any(ad, kategori + yol)`.
- `--all-categories`: `/assets/sitemap.xml` içindeki kategoriler (priority 0.5; fırsat / kampanya /
  vitrin / PC sihirbazı klasörleri hariç), üst kategorisi listede olmayanlar.

Site büyüklüğü (2026-12-18, `--all-categories --max-pages 1`, ~93 istek, 12,8 dakika): 1.227 fiyatlı
(stokta) + 673 stoksuz tekil ürün; `donanim` 2. sayfası (34 ürün) okunmadı, yani ~1.930 listelenen ürün.
Sitemap 2.141 ürün URL'si listeliyor.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4 lxml
python InflationItems/Codes/08_Communication/Teknobiyotik/teknobiyotik_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Teknobiyotik/teknobiyotik_scraper.py                      # tam çalışma
python InflationItems/Codes/08_Communication/Teknobiyotik/teknobiyotik_scraper.py --category cevre-birimleri/monitor
python InflationItems/Codes/08_Communication/Teknobiyotik/teknobiyotik_scraper.py --all-categories     # tüm site
```

Tam çalışma ~25 istek (~3 dakika), tüm site ~95 istek (~13 dakika; boş yapı market kategorileri dahil).

## Çıktı

`InflationItems/Datas/08_Communication/Teknobiyotik/teknobiyotik_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, brand, regular_price, transfer_price, in_stock, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
