# Yakıt ve ulaşım tarifeleri

22 Ekim 2026 tarihinde güncel `master` (`99b2b1a99df6b4176f07152e5113744b474638bd`)
incelendi. Repoda `PublicTransportation/Minibus/Scraper.py` ile minibüs hatları,
`PublicTransportation/Taxi/scraper.py` ile **taksi-dolmuş** hatları için kod bulunuyor.
Taksi-dolmuş kodu taksimetre tarifesi değildir. Bu dosyalara dokunulmadı.
Yakıt, şarj, KGM, İETT, EGO, ESHOT, okul servisi ve taksimetre için bu yeni modüller hazırlandı.

## Çalıştırma

Python 3.10 veya üstü kullanın. Bu klasörde:

```powershell
python -m pip install -r requirements.txt
python run_tariffs.py
```

Varsayılan çıktı: `InflationItems/Datas/07_Transport/FuelAndTariffs/<Kaynak>/<kaynak>_YYYY-MM-DD.csv`.
Gün Europe/Istanbul saatine göre belirlenir. Çıktı **yalnız** şu alanları içerir:

```text
product_name,price,category_number,sub_category_number
```

Ürün adında il, araç/yolculuk türü, güzergâh, kart türü ve birim gibi fiyatı anlamlandıran
özellikler korunur. Ana kategori `7` olur. Kaynaklar doğrudan CSV yazar; rapor veya JSON
oluşturmaz. Kod GitHub'a gönderim yapmaz, zamanlayıcı oluşturmaz. Aynı günlük dosya aynıysa
korunur; farklıysa üzerine yazılmaz ve hata döner. İçe aktarınca ağ isteği çalışmaz.

Örnek sınırlı denemeler:

```powershell
python run_tariffs.py --sources ZES Trugo EGO ESHOT IETT TUHIM
python run_tariffs.py --sources EPDKPetrol EPDKLPG --provinces 6 35 341 342
python run_tariffs.py --sources KGM
python -m unittest -v test_tariffs
```

`--output-root` ile alternatif veri kökü verilebilir. EPDK varsayılanı tüm illerdir;
İstanbul için `34` yerine resmi kılavuzdaki `341` ve `342` kullanılır.
İlk canlı testler EPDK için Ankara, İzmir, İstanbul Anadolu ve Avrupa bölgelerinde yapıldı.
Varsayılan yayın koşusu tüm illeri sorgular; her ilin sonuç verip vermediği ayrıca denetlenir.

## Kaynaklar ve kapsam

| Kaynak | Resmi adres | İşlenen kapsam |
| --- | --- | --- |
| EPDKPetrol | https://www.epdk.gov.tr/Detay/Icerik/3-0-158/akaryakıtfiyat | Kılavuzdaki SOAP sorgu 72; il/firma bazında benzin ve motorin |
| EPDKLPG | Aynı resmi sayfadaki LPG web servisi | SOAP sorgu 54; sadece otogaz, tüplü/dökme LPG dışarıda |
| ZES | https://zes.net/tr/fiyatlandirma | İlan edilen AC tarifesi ve DC-1/DC-2 aralığının iki sınırı |
| Trugo | https://www.trugo.com.tr/price | İlan edilen AC tarifesi ve DC aralığının iki sınırı |
| KGM | https://www.kgm.gov.tr/Sayfalar/KGM/SiteTr/Otoyollar/UcretlerYeni.aspx | Güncel sayfadaki PDF'lerden köprü ve otoyol tabloları; altı araç sınıfı |
| İETT | https://www.iett.istanbul/icerik/IETT-Toplu-Ulasim-ucret-Tarifesi | İETT görseliyle eşleşen İBB İstanbulkart PDF'sinin ortak otobüs/metro/tramvay biniş ve aktarmaları |
| EGO | https://www.ego.gov.tr/tr/sayfa/2098/tasima-ucretleri | Ana biniş/aktarma tablosu; ayrıca HTML ilçe hatları ve kart türleri |
| ESHOT | https://www.eshot.gov.tr | Resmi sitenin güncel Ücret Tarifesi bağlantısını izler; İzmirim Kart A/B/C/D/E/F/G/J/K tablolarının parasal biniş ve ilave km alanları; A tarifesi metro ve tramvay için de uygulanır |
| TUHİM | https://tuhim.ibb.gov.tr/ucret-tarifeler/ | Güncel okul servisi, taksimetre segmentleri ve minibüs genel mesafe tarifesi PDF'leri |

İETT ve EGO abonmanları, metrobüsün mesafe tablosu, İZBAN, vapur, özel bölgesel İETT
tarifeleri bu ilk modülün kapsamı dışındadır. ESHOT yolcu grubunun parasal ücretlerini
alır; kontör adedini veya hat numarasını fiyat saymaz. Okul servisinde aylık/yıllık azami
ücretler ayrı kalır, rehber personel yüzdesi hesaplanmaz. İlave km ücreti ayrıca adlandırılır.
Taksi açılış/km/saat/100 metre/dakika/minimum bedelleri ayrı kalemlerdir; yolculuk fiyatı uydurulmaz.

KGM'de sadece PDF'de bulunan yön ve ücret hücreleri yazılır; boş karşı yönler türetilmez.
Aynı gişe maksimum/U dönüşü bedelleri, Aydın-Denizli özel Kumkısık A/B U dönüşü bedelleri,
mesafe hücreleri ve açıkça sıfır olan ücretsiz geçişler çıktı dışındadır.
FSM PDF'sinde eski ek sütun yerine köprü geçiş ücreti başlıklı sütun okunur.
Aydın-Denizli'nin bozuk hücre sınırları için başlık/gişe/sınıf/sütun sayısını kontrol eden
koordinatlı metin okuyucu kullanılır. Yeni biçim okunamazsa atlanan PDF konsolda açıkça belirtilir.

Şarj aralıkları istasyon fiyatı değildir. Alt/üst sınırlar adlarında açıkça gösterilir;
kampanya, park veya işgal bedelleri kWh fiyatına eklenmez.

## Tarih ve doğrulama

EPDK petrol servisinde yıllar önceki bildirimler de bulunur. Varsayılan yalnız gözlem
günüyle aynı **kaynak tarihindeki** benzin/motorini alır. Eski kayıtlar sayılıp dışlanır;
bugünün verisi yoksa başarılı gibi davranılmaz. İstenirse açık tercihle
`--max-fuel-age-days 1` verilebilir; kaynak tarihi ürün adında yine korunur.
LPG sorgusunda tarih açıkça sunucuya gönderilir. İlgili ilde sonuç yoksa eksik bildirilir.
EPDK firma bildirim fiyatlarıdır; tek tek istasyonun fiili pompa fiyatı diye sunulmaz.
Tarife PDF'sinin yürürlükte kalması, fiyatın toplama günü değiştiği anlamına gelmez.

İETT fiyatı yalnız görselde bulunur. 22 Ekim'de görsel ile İBB PDF'si görsel olarak
karşılaştırıldı. Görselin SHA-256 değeri ve PDF yürürlük tarihi kodda kontrol edilir.
Görsel değişirse otomatik OCR tahmini yapılmaz; yeni görsel/PDF eşleşmesi kontrol edilip
`REVIEWED_IETT_IMAGE_SHA256` ve tarih kontrolü güncellenmelidir.

HTTP, kaynak biçimi, eksik il/PDF, eski tarih veya fiyat çelişkisi konsolda belirtilir;
bu durumda süreç başarısız çıkış kodu `1` döner. Başarılı kaynaklar korunur. KGM/EPDK'nin
bir kısmı alınırsa CSV **KISMİ** olarak konsolda bildirilir; tam başarı diye sunulmaz.
CAPTCHA/oturum/izin engeli aşılmaz, fiyat tahmin edilmez.

## Alt kategoriler

Kullanıcının Excel'indeki kodların başındaki sıfır kaldırıldı: motorin `722101`, benzin
`722201`, otogaz `722301`, şarj `722398`, köprü `724202`, metro `731201`, tramvay `731203`,
şehir içi otobüs `732101`, minibüs/dolmuş `732106`, taksi `732201`, otoyol `724201`,
okul servisi `732301`.

## Testler

Dokuz bağımsız test; Türkçe fiyat biçimi ve EPDK hassasiyeti, eski yakıtın dışlanması,
SOAP hata yanıtları, otogaz/tüplü LPG ayrımı, şarj aralıkları, ESHOT bölüm geçişleri,
KGM mesafe/ücretsiz/aynı gişe ayrımı, okul servisinin aylık/yıllık ayrımı ve
aynı gün dosyası korumasını doğrular. Canlı örnek CSV'ler ayrıca Datas altında sunulur.

Her koşunun sayıları kaynağın o günkü yanıtına bağlıdır. Bugünün benzin/motorin
bildirimleri henüz yoksa petrol CSV'si üretilmez; diğer başarılı kaynaklar korunur.
