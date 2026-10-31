# EnUcuzFiyatlari

Kaynak: https://enucuzfiyatlari.com/en-ucuz-bira/

Python 3.10+ gerekir. Repo kokunden:

```sh
python -m pip install -r InflationItems/Codes/02_Alcohol_Tobacco/EnUcuzFiyatlari/requirements.txt
python InflationItems/Codes/02_Alcohol_Tobacco/EnUcuzFiyatlari/enucuzfiyatlari_scraper.py
```

Kodlar ve gunluk dosya grubun ortak paketinden (`02_Alcohol_Tobacco/coicop`); koktaki `daily_csv.py` ve `price_csv.py` kullanilmaz.

Cikti: `InflationItems/Datas/02_Alcohol_Tobacco/EnUcuzFiyatlari/enucuzfiyatlari_YYYY-MM-DD.csv`.
Baslik tam olarak `product_name,price,category_number,sub_category_number`.
Kodlar metin: ana kategori 02, bira 0213001. Bira tablolarindaki urun ve ambalaj bilgisi korunur.

Sayfa her calistirmada yeniden indirilir. Sitenin yazi haritasinda daha yeni bir `en-ucuz-bira...` sayfasi varsa o okunur; tablolari okunamazsa dosya yazilmaz, eski liste bugunun diye yazilmaz.
Dosya tarihi Europe/Istanbul gozlem gunudur; kaynak fiyatinin o gun degistigi anlamina gelmez. Fiyat veya gramaj uydurulmaz.
Beklenmeyen tablo, celisen fiyat veya erisim hatasinda islem durur; eski veri kopyalanmaz.
Gunun dosyasi varsa hicbir sey cekilmez ya da yazilmaz; bir gunu yeniden toplamak icin once dosyasi silinir. `--output-dir` ile hedef secilebilir.
Yalniz CSV yazar; reports/JSON cikarmadan calisir. GitHub'a kendisi push yapmaz.
