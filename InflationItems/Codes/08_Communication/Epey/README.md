# Epey scraper

Fiyat karşılaştırma / teknik özellik sitesi: her model için **en düşük fiyat**, **mağaza sayısı** ve
**fiyat (teklif) sayısı** kaydedilir.

## TÜİK 08 kalemleri

| Kalem | Ürün var mı | Kaynak (sitedeki kategori, 2026-12-18) |
|---|---|---|
| Cep telefonu | ✅ | Akıllı Telefonlar, Tuşlu Telefon |
| Bilgisayar | ✅ | Laptop, Masaüstü Bilgisayar, Tablet, E-Kitap Okuyucu |
| Bilgisayar çevre birimleri | ✅ | Monitör, Klavye / Mouse, Grafik Tablet |
| Ses ve görüntü ekipmanı | ✅ | Kulaklık, Ses Sistemi, Mikrofon, Medya Oynatıcı, Projeksiyon, Uydu Alıcısı, Fotoğraf Makinesi / Kamera, Lens, IP Kamera |
| Televizyon | ✅ | Televizyon |
| Diğer iletişim cihazları | ✅ | Akıllı Saat, Akıllı Yüzük, Telsiz Telefon, Lisanssız Telsiz |
| Bilgi ve iletişim aksesuarları | ✅ | Powerbank, Şarj Aleti, Şarj Kablosu, Görüntü ve Ses Aktarıcı, Gimbal, Tripod |
| Cep telefonu hizmet ücreti | — | |
| İnternet hizmet ücreti | — | |
| Bilgi ve iletişim ekipmanı bakım / onarım ücreti | — | |
| Dijital içerik / streaming platform aboneliği | — | |

Kapsam dışı (taranmıyor): Drone, Sanal Gerçeklik, Beyaz Eşya ve Küçük Ev Aletleri.

## Nasıl çalışır

**Düz HTML ayrıştırması (son çare).** Epey'de kullanılabilir bir JSON yolu yok: liste AJAX ucu
(`POST /kat/listele/`) ve `/api/` robots.txt'te yasak, sayfada gömülü JSON da yok. Kategori sayfaları
serbest:

```
GET https://www.epey.com/<kategori>/          1. sayfa
GET https://www.epey.com/<kategori>/<N>/      N. sayfa
```

- Her model bir satır: `<ul id="<id>" class="metin row">`, ad `<a class="urunadi">`, fiyat hücresi
  `<li class="fiyat cell"><a>199.899,00 TL<span>16 site, 77 fiyat</span></a></li>`.
  `price` = Epey'in gösterdiği en düşük fiyat, `site_count` = mağaza sayısı, `offer_count` = fiyat sayısı.
- Fiyat hücresi boş modeller (satışta değil) atlanır; art arda 3 sayfada hiç fiyatlı model yoksa kategori biter.
- 2026-12-18 tarayıcıda kontrol: /laptop/2/ başlığı "Laptop Fiyatları - Epey - Sayfa 2", "8791 Laptop
  bulundu", sayfada ~39 satır. Satır yapısı üçüncü taraf koddan ve tarayıcı görüntüsünden; site
  tasarımı değişirse regex'ler bozulur.
- Kategoriler uzun (laptop ~8.800 model, çoğu artık satılmıyor); `--max-pages` (varsayılan 30 ≈ 1.200
  model) her kategoriyi sınırlar, `--max-pages 0` hepsini gezer.
- Tarayıcı oturumunda "Satıştakiler" filtresi açıktı (oturum çerezi); çerezsiz istekte satışta olmayan
  modeller de listelenebilir, bunlar fiyatsız olduğu için atlanır.

### Canlı doğrulama (2026-12-18, curl_cffi, ev IP'si)

- Satır regex'leri ham HTML'de doğrulandı. Çerezsiz istekte sayfa başına 24-36 satır (telefon 31, laptop 32),
  fiyatlı ve fiyatsız modeller karışık (telefon sayfalarında ~%60-80 fiyatlı). Sayfa ~1,9-2,6 sn'de geliyor.
- Listelenen varyant adın yanında `<span class="aile">2 TB</span>` olarak duruyor; ada eklenir
  ("Apple iPhone 18 Pro Max 2 TB"). Her satır tek bir varyant (Epey modeli varyantlarıyla gruplar).
- "N ... bulundu" sayacı her kategoride yok. Sayfa sayısı sayfalayıcıdaki son bağlantıdan okunur
  (telefon: 83 sayfa); son sayfadan sonrası 1. sayfayı tekrar döndürür, scraper bunu görüp durur.
- `--all-categories`: ana sayfa menüsündeki ~300 kategori (hesap, iletişim, fırsat, lise/üniversite
  tercih sayfaları hariç), sayfa sınırı yok.
- Boyut (2026-12-18): 29 teknoloji kategorisinde **3.003 liste sayfası ≈ 85.200 model satırı** (sayfa 1'lerin
  sayfalayıcısından). Ürün site haritası (`/sitemap/urun.xml` → 22 dosya) **538.283 ürün adresi**, tercih
  sayfaları hariç 513.651; laptop (55.449 → listede 8.800) ve telefon (4.874 → 2.573) dışında liste ≈ site haritası.
  Tüm site listesi bu yüzden ≈ 460.000 satır ≈ 16.000 sayfa (tahmin).
- 403/429 alınırsa scraper tekrar denemeden durur. robots.txt kategori sayfalarına izin veriyor; `ClaudeBot`,
  `GPTBot` gibi eğitim tarayıcılarına tüm siteyi kapatıyor (bu scraper tarayıcı parmak iziyle, kullanıcı adına çalışır).

## Çalıştırma

```bash
pip install curl_cffi
python InflationItems/Codes/08_Communication/Epey/epey_scraper.py --limit 100          # kısa deneme
python InflationItems/Codes/08_Communication/Epey/epey_scraper.py                      # tam çalışma
python InflationItems/Codes/08_Communication/Epey/epey_scraper.py --category akilli-telefonlar --max-pages 0
python InflationItems/Codes/08_Communication/Epey/epey_scraper.py --all-categories     # tüm site
```

Tam çalışma 29 kategori × en fazla 30 sayfa (~850 istek), istek başına ~2 sn cevap + ~1,2 sn bekleme ile
yaklaşık 45 dakika sürer. Tüm teknoloji kategorileri (`--max-pages 0`) ~3.000 istek ≈ 2,7 saat;
tüm site ~16.000 istek ≈ 14 saat (tek IP).

## Çıktı

`InflationItems/Datas/08_Communication/Epey/epey_YYYY-MM-DD.csv`

`product_name, price, category_number, sub_category_number, category, site_count, offer_count, product_code, url` (ilk dört kolon `product_name, price, category_number, sub_category_number` (bkz. `../README.md`))
