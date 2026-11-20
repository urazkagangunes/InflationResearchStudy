# Ulaştırma araç fiyatları

Kodlar `InflationItems/Codes/07_Transport/VehiclePrices/`, günlük CSV'ler
`InflationItems/Datas/07_Transport/VehiclePrices/<Kaynak>/` altındadır.
Her kaynak ayrı tutulur; Akakçe `Akakce/`, ikinci el ilanları `Arabam/` klasörüne
gider. Klasör düzenlemesinde geçmiş CSV'lerin içerikleri ve tarihleri korunmuştur.

Çıktı sütunları:

```text
product_name,price,category_number,sub_category_number
```

Dosya adı `toyota_YYYY-MM-DD.csv` gibi gözlem tarihini içerir. Fiyatlar TL
cinsindedir; ondalık ayıracı noktadır. Alt kategori kodu belirlenemeyen ürünlerin
`0` kodu, tamamlanmış sınıflandırma olarak yorumlanmamalıdır.

## Çalıştırma

Mevcut proje Python ortamını kullanın. Kaynağın Python bağımlılıkları ve tarayıcı
kullanan kaynaklar için Playwright Chromium kurulu olmalıdır. Repo kökünden:

```powershell
python InflationItems/Codes/07_Transport/VehiclePrices/run_prices.py --list-sources
python InflationItems/Codes/07_Transport/VehiclePrices/run_prices.py --sources Toyota Honda Lastikcim
```

`--sources` verilmezse bu çalıştırıcının dokuz kaynağı denenir: Toyota, Renault,
Hyundai, Honda, Mondial, Decathlon, Salcano, Lastikcim ve Euromaster.
`--non-interactive`, görünür tarayıcı kullanan Decathlon ve Salcano'yu atlar.
`--data-root <deneme-klasörü>` bağımsız bir çıktı kökü seçer; bu kökün altına
kaynak klasörleri yazılır. Bugünün dosyası varsa normal çalıştırmada korunur.

Windows'taki `ARAC_FIYATLARINI_CEK.cmd`, aynı çalıştırıcıyı repo içindeki doğru
konumundan açar; varsa reponun `.venv` ortamını, yoksa PATH üzerindeki Python'u
kullanır. Özel ortam kullanıyorsanız yukarıdaki komutlarda kendi Python yolunuzu
belirtin.

Akakçe ve Arabam bu dokuz kaynaklı komutun parçası değildir; kendi ham veri
toplayıcıları ve [otomasyon adaptörü](../../Codes/07_Transport/Automation/README.md)
üzerinden ayrı işlenir. Ham dışa aktarımları günlük dört sütunlu araştırma CSV'si
olarak doğrudan yayımlamayın.

Kaynak, stok, fiyat türü ve gözlem sayısı güne göre değişebilir. Eksik/engellenmiş
kaynak için önceki günün dosyasının tarihi değiştirilmez. Kaynak kapsamı bütün
araç pazarının veya bütün COICOP alt maddelerinin eksiksiz örneklemi değildir.

Dört ana grubun güncel eşlemesi için
[kategori 07 dizinini](../../Codes/07_Transport/README.md) kullanın.
