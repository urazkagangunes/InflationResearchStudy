# Gürgençler scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | iPhone |
| Bilgisayar | ✅ | Mac, iPad |
| Bilgisayar çevre birimleri | ✅ | Aksesuarlar (klavye, mouse, depolama, fotoğraf yazıcısı ...) |
| Ses ve görüntü ekipmanı | ✅ | AirPods, TV ve Ev (Apple TV, HomePod), Beats, diğer kulaklık/hoparlör, aksiyon kamera, projeksiyon |
| Televizyon | — | |
| Diğer iletişim cihazları | ✅ | Apple Watch |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuarlar (kılıf, ekran koruyucu, kordon, kablo, adaptör, powerbank ...) |

## Nasıl çalışır

gurgencler.com.tr bir Apple Premium Partner mağazası, Magento 2 üzerinde. Kategori sayfaları curl_cffi'ye
normal sunuluyor: eski notta geçen Cloudflare Turnstile 2026-12-18'de görülmedi; HTML'deki "captcha"
kelimesi Magento giriş formunun captcha ayarı. Her kategori sayfası, sayfadaki ürünleri Insider takip
kodu için JSON olarak gömüyor:

```
GET https://www.gurgencler.com.tr/<kategori>?page=N        (1'den başlar, sayfa başı 24 ürün, sabit)

window.insider_object.listing = {"items": [{"id", "sku", "name", "taxonomy": [...],
    "unit_price", "unit_sale_price", "url", "stock"?}, ...]};
```

- Toplam ürün `<p id="toolbar-amount">117 ürün</p>`'den okunur, sayfa sayısı = toplam / 24.
  `product_list_limit` / `limit` parametreleri yok sayılıyor.
- `price` = `unit_sale_price` (kartta görünen fiyat), `regular_price` = `unit_price` (indirim öncesi).
- `stock` bazı üründe hiç yok ama ürün "Satın Al" butonlu; ham olarak yazılır, stok bayrağına çevrilmedi.
- Mağaza tamamen teknoloji: 7 üst kategori (iPhone, Mac, iPad, Apple Watch, AirPods, TV ve Ev, Aksesuarlar)
  tüm kataloğu kapsar (2026-12-18: 117 + 125 + 180 + 181 + 14 + 17 + 3.527 = 4.161 ürün, ~175 istek).
  Bu yüzden varsayılan çalışma ile `--all-categories` aynıdır.
- `sub_category_number`: taksonominin kökü iPhone/Mac/iPad/Watch/AirPods ise mağazanın kendi kategorisi
  (Mac ağacında isim çevre birimi derse o, ör. Studio Display). Aksesuarlar ağacında isim + alt ağaç
  (`Aksesuarlar` kelimesi hariç) ile `classify_any`; isimdeki cihaz adı "o cihaz için" anlamına geldiği
  için telefon/bilgisayar/saat sonucu aksesuara çevrilir.
- `brand`: Apple ağaçları ve Apple parça numaralı ("MY8W2ZM/A") ürünler `Apple`, diğerleri adın ilk
  kelimesi (tahmini).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Gurgencler/gurgencler_scraper.py --limit 100
python InflationItems/Codes/08_Communication/Gurgencler/gurgencler_scraper.py                 # tüm mağaza (~175 istek, ~5 dk)
python InflationItems/Codes/08_Communication/Gurgencler/gurgencler_scraper.py               # robots.txt Crawl-delay: 10 sn (~30 dk)
python InflationItems/Codes/08_Communication/Gurgencler/gurgencler_scraper.py --category aksesuarlar/beats
```

## Çıktı

`InflationItems/Datas/08_Communication/Gurgencler/gurgencler_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, taxonomy, brand, regular_price, stock, sku, url`
(ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))

## Bilinen sınırlar

- robots.txt `Crawl-delay: 10` istiyor ve `=` içeren adresleri (dolayısıyla `?page=N`) yasaklıyor.
  Varsayılan bekleme bu yüzden 10 sn (crawl-delay). `--delay 0` repo standardı 0,8-1,6 sn'ye döner, yalnızca kısa elle testler için.
- Sitemap'te ~10.850 ürün URL'si var ama çoğu `g` önekli kopya veya satıştan kalkmış ürün; geçerli sayı
  kategori sayaçlarından (4.161).
- Bir challenge / 403 / 429 gelirse scraper durur (aşılmaz).
