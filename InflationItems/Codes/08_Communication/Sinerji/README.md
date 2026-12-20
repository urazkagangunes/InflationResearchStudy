# Sinerji scraper

sinerji.gen.tr bilgisayar bileşeni / oyuncu donanımı satan bir mağaza; sitenin tamamı teknoloji ürünü.

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | |
| Bilgisayar | ✅ | Bilgisayarlar (Notebook, Masaüstü), OEM Paketler (hazır sistem) |
| Bilgisayar çevre birimleri | ✅ | Bilgisayar Bileşenleri, Monitör, Çevre Birimleri, Gaming Ekipman, Ağ Ürünleri |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık ve Mikrofon, Hoparlör |
| Televizyon | — | |
| Diğer iletişim cihazları | az | Akıllı Saatler |
| Bilgi ve iletişim aksesuarları | ✅ | Kablo ve Çevirici, Telefon Aksesuarları, Şarj Cihazları |
| Hizmet kalemleri | — | |

## Nasıl çalışır

Site sunucuda üretilen HTML (ASP.NET MVC); ürün JSON'u bulunamadı. `curl_cffi` (Chrome parmak izi) ile doğrudan
200 dönüyor.

```
GET https://www.sinerji.gen.tr/<slug>-c-<id>?px=N      (N 1'den, sayfa başına 24 ürün)
```

- Her ürün bir `article.product` kartı: ad (`div.title > a`), `span.sku`, `span.price` (TL), ürün no
  (`button.addToCart[value]`, adresteki `-p-<id>`). Stokta olmayanlar `article.product.outOfStock`, fiyatsız
  ("Çok yakında stoklarımızda") ve listenin sonunda; atlanır, log'da sayısı yazılır.
- Üst kategoriler alt kategorilerin ürünlerini de listeler (Bilgisayar Bileşenleri 75 sayfa).
- Sayfalayıcı sadece bir pencere gösterir (son sayfa her zaman görünmez), bu yüzden scraper 24'ten az kart
  gelene ya da `span.current` istenen sayfadan farklı olana kadar ilerler.
- Kategori listesi sitenin kendisinden: varsayılan ana sayfadaki "ÜRÜNLER" menüsü (10 üst + 66 alt kategori,
  önce alt kategoriler, böylece ürün en dar kategorisiyle yazılır); `--all-categories` buna
  `/sitemaps/categories-v3.xml`'deki 120 kategoriyi ekler. Ürünler ürün no ile tekilleştirilir.
- `brand` ürün adının ilk kelimesi (kartta ayrı marka alanı yok).
- `sub_category_number`: `SITE_CODES`'taki kategorilerde sitenin kategorisi (bileşenler çevre birimi sayılır,
  yoksa "ASUS TUF Gaming ... Anakart" laptop kuralına takılıyordu), diğerlerinde `tuik08.classify_any`.

## Sitenin büyüklüğü (2026-12-18)

Menüdeki 10 üst kategori sayfalanarak sayıldı: **~2.750 ürün kartı** (Bilgisayar Bileşenleri 1.787, OEM
Paketler 242, Görüntü ve Ses 236, Gaming 172, Ağ 153, Bilgisayarlar 73, Çevre Birimleri 48, Akıllı Ev 27,
Yazılım 6, Konsol 1); bunların bir kısmı stokta yok / fiyatsız. Ürün sitemap'inde (`/sitemaps/products-v3.xml`)
10.224 ürün adresi var, çoğu artık listelenmeyen eski ürünler.

## Çalıştırma

```bash
pip install curl_cffi beautifulsoup4 lxml
python InflationItems/Codes/08_Communication/Sinerji/sinerji_scraper.py --limit 100        # kısa deneme
python InflationItems/Codes/08_Communication/Sinerji/sinerji_scraper.py                    # menüdeki tüm kategoriler
python InflationItems/Codes/08_Communication/Sinerji/sinerji_scraper.py --all-categories   # + kategori sitemap'i
python InflationItems/Codes/08_Communication/Sinerji/sinerji_scraper.py --category notebook-c-2025
```

Yanıt süresi istek başına ~0,2-0,35 sn. Varsayılan çalışma alt + üst kategorileri birlikte gezdiği için yaklaşık
250 istek, istekler arası 0,8-1,6 sn beklemeyle ~6-7 dakika.

## Çıktı

`InflationItems/Datas/08_Communication/Sinerji/sinerji_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, category_slug, brand, in_stock, product_id, sku, url`
