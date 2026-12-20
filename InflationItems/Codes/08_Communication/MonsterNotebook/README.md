# Monster Notebook scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | — | |
| Bilgisayar | ✅ | Laptop (Abra, Tulpar, Semruk, Huma, Markut ...), Masaüstü Bilgisayarlar |
| Bilgisayar çevre birimleri | ✅ | Oyuncu Ekipmanları (mouse, klavye, mousepad, monitör), USB bellek |
| Ses ve görüntü ekipmanı | ✅ | Oyuncu kulaklığı |
| Televizyon | — | |
| Diğer iletişim cihazları | — | |
| Bilgi ve iletişim aksesuarları | ✅ | Aksesuarlar (çanta, kılıf, şarj cihazı, kablo, notebook soğutucu) |

Sepet dışı ama yazılan: oyuncu koltuğu, gamepad (`classify_any` kodu).

## Nasıl çalışır

monsternotebook.com.tr eski bir ASP.NET mağazası. XHR uçları (`Page/Get`, `Widget/Get`) robots.txt'te
yasaklı ve çözülmedi; ama kategori sayfaları ürün kartlarıyla birlikte sunucuda basılıyor:

```
GET https://www.monsternotebook.com.tr/<kategori>/?page=N      (1'den başlar, sayfa başı 24 kart)
```

- Kart: `<li data-compare-group=".." data-product-id=".." data-stock-barcode-id=".." ...>`; ad
  `h3.product_names_box`, satış fiyatı `.card-price p` ("71.299,00 TL"), indirimliyse eski fiyat
  `.card-price-first`. Stokta olmayan üründe "SEPETE EKLE" yerine "GELİNCE HABER VER" (`stock-alert`) var.
- Sayfa sayısı gizli `.ems-paging` listesindeki `data-pageIndex` değerlerinden okunur.
- Sitenin tamamı ~245 ürün (`sitemap-products.xml` ile birebir aynı sayı). Varsayılan 4 üst kategori
  (Laptop, Masaüstü Bilgisayarlar, Oyuncu Ekipmanları, Aksesuarlar) tüm kataloğu kapsıyor: tam çalışma
  15 istek. `--all-categories` ayrıca `sitemap-categories.xml`'deki ~100 filtre/kampanya kategorisini
  de gezer (çoğu tekrar, sadece kontrol amaçlı).
- `sub_category_number`: `data-compare-group` (Notebook/Desktop → bilgisayar, Gaming Mouse/Keyboard/
  Mousepad/Monitor → çevre birimi, Gaming Headset → ses-görüntü), isim kuralı aksesuar/sepet dışı derse o
  kazanır; grubu boş kartlar isimle sınıflanır.
- HTML'deki "captcha" kelimesi sadece giriş formu bileşeni; curl_cffi'ye challenge gelmedi (2026-12-18).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/MonsterNotebook/monsternotebook_scraper.py --limit 100
python InflationItems/Codes/08_Communication/MonsterNotebook/monsternotebook_scraper.py            # tam çalışma (~30 sn)
python InflationItems/Codes/08_Communication/MonsterNotebook/monsternotebook_scraper.py --category oyuncu-mouse
python InflationItems/Codes/08_Communication/MonsterNotebook/monsternotebook_scraper.py --all-categories
```

## Çıktı

`InflationItems/Datas/08_Communication/MonsterNotebook/monsternotebook_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, product_group, brand, regular_price, in_stock, product_id, stock_barcode_id, url`
(ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))

## Bilinen sınırlar

- Ad sitedeki gibi tutulur ("Abra A5 V22.5.5 15,6" Oyun Bilgisayarı"); "Monster" ön eki `brand` kolonunda.
- Kart HTML'i değişirse (sınıf adları) regex'ler güncellenmeli.
