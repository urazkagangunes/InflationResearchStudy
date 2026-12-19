# Türk Telekom eMağaza scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Akıllı Telefon (57) |
| Bilgisayar | ✅ | Tablet (3) |
| Bilgisayar çevre birimleri | ✅ | Modem (4) |
| Ses ve görüntü ekipmanı | ✅ | Aksesuarlar (kulaklık, hoparlör; isimle sınıflanır) |
| Televizyon | — | |
| Diğer iletişim cihazları | ✅ | Aksesuarlar (akıllı saat; isimle sınıflanır) |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuarlar (77 ürün toplam; şarj, kablo; isimle sınıflanır) |
| Cep telefonu hizmet ücreti | — | (tarifeler `../Telecom` scraper'ında) |
| İnternet hizmet ücreti | — | (`../Telecom/internet.py`) |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Mağazanın tamamı bu dört kategori + Dijital Servisler (`/tr/dijital-servisler`: Muud, McAfee ... tanıtım
kartları, listede fiyat yok) olduğundan varsayılan çalışma sitenin tamamıdır; `--all-categories` kabul
edilir ama bir şey değiştirmez.

## Nasıl çalışır

Türk Telekom'un cihaz mağazası `emagaza.turktelekom.com.tr` (Drupal Commerce). JSON veren bir liste
yolu bulunamadı: `/jsonapi` cevap veriyor ama hiçbir kaynak listelemiyor, ürün sayfasında `?_format=json`
"view any unpublished content" yetkisi istiyor. Kategori sayfaları sunucuda HTML olarak üretiliyor,
scraper bu HTML'i okur:

```
GET https://emagaza.turktelekom.com.tr/tr/<kategori>?page=N     (N 0'dan başlar, sayfa başına 15 ürün)
```

- Kart: `a.dls-device-card`, `href="/tr/<tür>/<marka>/<slug>?v=<varyasyon>"` (tür: products, tablets,
  wifi-devices, accessories), `<h3>` ürün adı ve fiyat metni. Sayfadaki "popüler aramalar" ve alt bilgi
  linkleri kart değildir, sayılmaz.
- Cihaz sayısı `.plp-device-count .count-span` ("57 Cihaz görüntüleniyor"); sayfa sayısı = ceil(N / 15).
- Fiyat:
  - "166.999 TL Kredi Kartı ile Peşin" → `payment_type = pesin`, `price` peşin fiyat.
  - "Faturaya Ek 6.100 TL x6 Ay Taksitli" (peşin fiyat yok) → `payment_type = faturaya_ek`,
    `monthly_price` 6100, `months` 6, `price` = aylık × ay (36.600). Bu fiyat bir hat / taahhüt koşuluna
    bağlı olabilir; endeks için `payment_type` ile süzün.
  - İkisi birden varsa (tabletler: "Faturaya Ek 12.000 TL Kredi Kartı ile Peşin 2.000 TL x6 Ay") peşin
    fiyat kullanılır.
- `product_code` linkteki `v` (varyasyon) numarası (yoksa slug), `brand` link yolundaki marka.
- `sub_category_number`: Akıllı Telefon / Tablet / Modem için sitenin kategorisi (`SITE_CODES`), isim kuralı
  aksesuar / çevre birimi / sepet dışı derse o kazanır. Aksesuarlar sadece isimle sınıflanır; ürün adları
  çoğu zaman sadece marka + model ("JBL TUNE 520BT", "SWORD SW-9001") olduğu için bazı kulaklık / akıllı
  saatler `0819201` (aksesuar) alıyor.

Not: robots.txt kategori sayfalarını ve `page` parametresini yasaklamıyor (`/core/`, `/admin/`,
`/search/`, `/user/` gibi yollar yasak; scraper bunlara gitmiyor).

Telekom tarifeleri `Datas/08_Communication/TurkTelekom/turktelekom_*.csv` dosyalarına yazıldığı için bu
scraper ayrı bir klasör kullanır (`TurkTelekomEmagaza`).

## Hacim (2026-12-18)

57 + 3 + 4 + 77 = **141 cihaz**, 4 + 1 + 1 + 6 = 12 sayfa isteği (+ ana sayfa). İstek başına ~0,05 sn,
tam çalışma ~25 sn.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4 lxml
python InflationItems/Codes/08_Communication/TurkTelekomEmagaza/turktelekom_emagaza_scraper.py --limit 100  # kısa deneme
python InflationItems/Codes/08_Communication/TurkTelekomEmagaza/turktelekom_emagaza_scraper.py              # tam çalışma
python InflationItems/Codes/08_Communication/TurkTelekomEmagaza/turktelekom_emagaza_scraper.py --category /tr/akilli-telefon
```

## Çıktı

`InflationItems/Datas/08_Communication/TurkTelekomEmagaza/turktelekom_emagaza_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, brand, payment_type, monthly_price, months, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
