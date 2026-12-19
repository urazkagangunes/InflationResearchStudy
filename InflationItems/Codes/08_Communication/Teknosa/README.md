# Teknosa scraper

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Cep Telefonu |
| Bilgisayar | ✅ | Laptop, Notebook; Oyuncu Bilgisayarı; Masaüstü Bilgisayar; Tablet |
| Bilgisayar çevre birimleri | ✅ | Çevre Birimleri; Yazıcı, Tarayıcı; Veri Depolama; Bilgisayar Bileşenleri |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık, Hoparlör, Müzik ve Ses Sistemi, Projeksiyon, Media Player, Uydu Alıcıları, Fotoğraf Makinesi ve Kamera |
| Televizyon | ✅ | Televizyon, Monitör TV |
| Diğer iletişim cihazları | ✅ | Giyilebilir Teknoloji (akıllı saat, bileklik) |
| Bilgi ve iletişim aksesuarları | ✅ | Telefon Aksesuarı, Laptop ve Bilgisayar Aksesuarı, Tablet Aksesuarı, TV Aksesuarı |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (taranmıyor): Beyaz Eşya, Elektrikli Ev Aletleri, İklimlendirme, Güvenlik Kamera, Yazılım, Server.

## Nasıl çalışır

teknosa.com SAP Commerce (Hybris) üzerinde çalışıyor. Katalog API'si SAP Commerce OCC ürün araması:

```
GET https://www.teknosa.com/occ/v2/teknosa/products/search?query=<facet filtreleri>&pageSize=N&currentPage=N&fields=products(...),pagination
```

Varsayılan cevap XML'dir; `fields=products(code,name,price(value),visiblePrice(priceValue),loyaltyPrice(priceValue,generalPrice(value)),categoryHierarchy),pagination` yalnızca kullanılan alanları döker. `pageSize` üst sınırı 15000'dir (20000 istenince 15000 döner).

- `query=` boşken tüm katalog; filtreler `:` ile zincirlenir: `:relevance:category:116:category:116004`, `:relevance:price:500 - 1000 TL arası`, `:relevance:brand:2328`, `:relevance:seller:teknosa`, kategori özellikleri... Her facet değerinin `<query><query><value>`'su bir sonraki `query`'dir (`unquote_plus` ile çözülür).
- **Tüm sonucu sayfalayarak çekmek yanlış:** canlı indeks istekler arasında yeniden sıralandığı için 15000'lik 25 sayfa 370k ürünün yalnızca 286k-303k tekil kodunu getirdi (sayfa dilimleri üst üste biniyor; `sort=price-asc` / `newProduct-desc` de kesişiyor). Scraper bu yüzden facet ağacını gezer: sonucu 15000'den büyük olan sorgu facet değerleriyle bölünür (`Alt Kategoriler`, `Fiyat Aralığı`, `Marka`, son çare `Satıcı` / özellik facet'leri; facet sayıları ebeveyn toplamını karşılar), 15000 ve altındaki yaprak sorgu TEK istekle (`currentPage=0`) alınır — sayfa kayması olmaz. Satırlar yine `product_code` ile tekilleştirilir; facet sayı toplamı ebeveynden küçükse fark loglanır, hiçbir facet bölmüyorsa sayfalı yedek yol kullanılır.
- Varsayılan mod (`--all-categories` yok): `CATEGORIES` listesindeki cihaz alt kategorileri `query=:relevance:category:<id>` ile taranır; `--max-pages` kategori başına `max-pages×20` ürünle sınırlar (varsayılan 100 → 2000; 0 = sınırsız).
- `--all-categories`: tüm katalog (`query=`), yukarıdaki facet bölümlemesiyle; `--max-pages` verilmezse sınırsızdır.
- `--category <slug>`: slug'ın `-c-<id>` kısmından kategori sorgusu kurulur (tekrarlanabilir).
- `--max-minutes`: istekler arasında durur, o ana kadar toplananı tarihli CSV'ye yazar.
- `sub_category_number`: cihaz kategorisi modunda Teknosa'nın kendi taksonomisi (`SITE_CODES`); `--all-categories`'de ürün adı + `categoryHierarchy` ile `tuik08.classify_any`.
- `price`: **normal (üye olmayan) fiyat** — `loyaltyPrice.generalPrice.value` varsa o, yoksa görünen fiyat (`visiblePrice.priceValue`, o da yoksa `price.value`). TeknoClub üye fiyatı (`loyaltyPrice.priceValue`) kullanılmaz.
- Site Cloudflare arkasında (`__cf_bm` pasif çerez); OCC oturumsuz/çerezsiz de çalışıyor, `curl_cffi` Chrome parmak izi kullanılır. İstekler sıralı ve `blockwait.pause` (0.8-1.6 sn) ile yavaşlatılır; 403/429/503 `blockwait.py` ile beklenir (OCC hızlı ardışık istekte 429 döndü: 2026-12-19 yerel testte eşzamanlı istek + yüzlerce küçük facet isteği).
- robots.txt notu: OCC sorgusu `fields=` parametresiyle `s=` içerdiğinden `*s=*` kuralına girer; önceki `/results?s=` uç noktası da aynı kurala giriyordu (bkz. `docs/site-analysis/recreation/README.md`).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Teknosa/teknosa_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Teknosa/teknosa_scraper.py                      # 26 cihaz kategorisi
python InflationItems/Codes/08_Communication/Teknosa/teknosa_scraper.py --category cep-telefonu-c-100001 --max-pages 0
python InflationItems/Codes/08_Communication/Teknosa/teknosa_scraper.py --all-categories   # tüm katalog
```

Canlı deneme 2026-12-19 (yerel IP, tam katalog): `--all-categories` 370.327 ürün bildiren katalogdan **370.193 tekil ürünü** ~16 dakikada topladı (357 yaprak, ~383 istek, 0 blok); CSV 40,3 MB. Eksik ~134 (%0,04) büyük ölçüde facet sayımlarının %100 olmaması (en büyüğü bir `Marka` bölünmesinde 38 ürün) ve tarama sırasında değişen canlı katalog sayacı. 40.125 ürünlük `laptop-notebook-c-116004` kategorisi tek başına 87 saniyede 40.125/40.125 tamamlandı.

Tüm site eski `/search/results` yoluyla 18.517 sayfa × 20 ürün ≈ 15-22 saat sürüyordu (ve sayfa kayması nedeniyle yine de bir kısmı tekrarlıyordu). Yeni scraper aynı katalogu ~16 dakikada tarar.

Günlük tam katalog (2026-12-19'dan beri ana 08 sunucusunda `run_queue.sh` kuyruğunun sonunda `teknosa_full`):
`--all-categories --max-minutes 45`, run_scraper timeout 60m. Satırlar doğrudan `<csv>.part` dosyasına yazılır,
bitince tarihli CSV'ye çevrilir. ~40 MB'lık CSV GitHub'a da push edilir (`push_data.sh`, 100 MB dosya sınırının altında),
ayrıca Hugging Face dataset'ine aynalanır (`bin/hf_upload.sh`, yalnız `teknosa_full` için `HF_THIS=1`; aynı yol:
`InflationItems/Datas/08_Communication/Teknosa/teknosa_YYYY-MM-DD.csv`).

Ana sunucuda canlı koşu 2026-12-19: 16:14-16:34 (19 dk), **370.318/370.414** tekil ürün, 0 blok; HF commit
`8aa5f1a`; o gün git dışı bırakılmıştı (`push: no new CSVs`), 2026-12-19 akşamı GitHub push'u açıldı ve
`teknosa_2026-12-19.csv` ayrıca GitHub'a eklendi. Önceki kendi sunucusu (`.138`) boşta, timer kapalı.

## Çıktı

`InflationItems/Datas/08_Communication/Teknosa/teknosa_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, product_code` (ilk dört kolon ortak kolonlar; bkz. `../README.md`; `product_code` Teknosa ürün kodu)

- UTF-8 BOM (`utf-8-sig`), `csv.DictWriter`, yazma sırasında `<dosya>.csv.part`; normal bitişte `os.replace` ile tarihli CSV'ye atomik taşınır; hiç satır yoksa `.part` silinir ve çıkış kodu 1 olur. Kesilen koşuda `.part` kalır (günlük temizlik 2 günden eski `.part`'ları siler).
- Satırlar `product_code` ile tekilleştirilir; adı, kodu veya fiyatı olmayan ürünler atlanır.
