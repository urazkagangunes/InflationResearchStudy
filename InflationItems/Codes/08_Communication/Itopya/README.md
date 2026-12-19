# İtopya scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | (İtopya telefon satmıyor) |
| Bilgisayar | ✅ | Notebook, Tablet, Hazır Sistem (Gaming), All In One, Workstation, Mini PC |
| Bilgisayar çevre birimleri | ✅ | Monitör, Klavye, Mouse, Webcam, bileşenler (İşlemci, Anakart, RAM, Ekran Kartı, Kasa, PSU, Soğutucu), depolama (SSD, Disk, USB Bellek, Hafıza Kartı, NAS), ağ (Router, Mesh, Modem, Access Point, Switch, Adaptörler), Yazıcı, Kartuş, Toner |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık, Ses Sistemi, Mikrofon, Projeksiyon, Aksiyon Kamerası |
| Televizyon | — | |
| Diğer iletişim cihazları | — | |
| Bilgi ve iletişim aksesuarları | ✅ | Mouse Pad, kablolar, Şarj Cihazı, Notebook Çantası / Soğutucu / Standı, USB Çoklayıcı, Kart Okuyucu, Disk Kutusu, Monitör Askı Aparatı, Kulaklık Standı |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (taranmıyor): Konsollar, oyunlar, gamepad / direksiyon / VR, oyuncu koltuğu ve masası, yazılım,
küçük ev aletleri (robot süpürge, fritöz, saç şekillendirme, epilasyon), IP / güvenlik kameraları.

## Nasıl çalışır

itopya.com'da JSON veren bir liste API'si bulunamadı (`__NEXT_DATA__`, `ld+json` ürün listesi ya da JSON
dönen arama isteği yok; `/XmlFeed/` robots.txt ile yasak). Kategori sayfaları sunucuda HTML olarak
üretiliyor, scraper bu HTML'i okur (son çare olan HTML ayrıştırma):

```
GET https://www.itopya.com/<slug>_k<id>?pg=N
```

`pg` birikimli çalışır: `?pg=3` 1-60. ürünleri tek sayfada verir (adım başına 20 ürün, sitenin sonsuz
kaydırması). Scraper önce `?pg=1` ile "N ürün bulundu" sayısını okur, sonra kategorinin tamamını içeren
tek bir `?pg=ceil(N/20)` sayfasını çeker (`--max-pages` ile sınırlı, varsayılan 50 = 1.000 ürün).
İstekler `curl_cffi` ile Chrome parmak iziyle atılır.

- Kart yapısı: `div.product[data-urun-id]`, ad `h2.truncate-text a.title`, fiyat `.product-price strong`,
  sepet fiyatı `.product-price-warning` ("Sepette 11.499,00 TL"). 2026-12-18'de ev IP'sinden canlı
  doğrulandı (doğrulama / 403 / 429 yok, küçük sayfa ~0,3 sn).
- Stokta olmayan ürünlerin kartında fiyat yok; site bunları listenin sonuna koyuyor (ör. notebook'ta
  315 üründen ilk 45'i fiyatlı). Fiyatsız kartlar CSV'ye yazılmaz.
- `brand` ürün adının ilk kelimesi (kartta sadece logo resmi var).
- `--all-categories`: `/xml/itopya_categories_0.xml` içindeki tüm yaprak kategoriler (`_k<id>`, 2026-12-18'de
  110 kategori; konsol, oyun, koltuk, küçük ev aletleri dahil).
- `price` kartta görünen fiyat, `basket_price` kampanyalı üründe sepette uygulanan fiyat (varsa),
  `regular_price` üstü çizili liste fiyatı (yoksa `price`).
- `sub_category_number`: cihaz kategorilerinde İtopya'nın kendi kategorisi (`SITE_CODES`), isim kuralı
  aksesuar / çevre birimi / sepet dışı derse o kazanır (ör. "Notebook" altındaki MSI Claw el konsolu).
  Bilgisayar kategorilerinde "çevre birimi" kazanmaz: hazır sistemlerin adı parça listesi içerir
  ("... RTX 5070 ... 1TB SSD").
  Aksesuar kategorileri sadece isimle sınıflanır.
- Aynı ürün birden fazla kategoride çıkarsa ilk görüldüğü yerde tutulur (`product_code` = `data-urun-id`).

Not: itopya.com/robots.txt kategori sayfalarını ve `pg` parametresini yasaklamıyor (`/*=stokvar*`,
`/XmlFeed/`, `/Urun/` gibi yollar yasak; scraper bunlara gitmiyor). HTML yapısı değişirse scraper
"0 kart" loglar ve hiç satır yoksa 1 ile çıkar.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4 lxml
python InflationItems/Codes/08_Communication/Itopya/itopya_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Itopya/itopya_scraper.py                      # tam çalışma
python InflationItems/Codes/08_Communication/Itopya/itopya_scraper.py --category notebook_k14 --max-pages 0
python InflationItems/Codes/08_Communication/Itopya/itopya_scraper.py --all-categories --max-pages 0   # tüm site
```

Tam çalışma 61 kategori × 2 istek (~1 sn bekleme) ile birkaç dakika sürer; büyük kategorilerde tek sayfa
birkaç MB olabilir. Tüm site (`--all-categories`) 110 kategori × 2 istek = ~220 istek. Ürün sitemap'i
(`/xml/itopya_products_0..7.xml`) 2026-12-18'de 6.975 ürün URL'si listeliyordu (stokta olmayanlar dahil).

## Çıktı

`InflationItems/Datas/08_Communication/Itopya/itopya_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, brand, regular_price, basket_price, in_stock, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
