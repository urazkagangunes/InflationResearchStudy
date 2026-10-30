# WOWTURKEY

Kaynak: https://www.wowturkey.com/konu/guncel-zamli-sigara-fiyatlari-agustos-2026.13949/

Python 3.10+ gerekir. Repo kokunden:

```sh
python -m pip install -r InflationItems/Codes/02_Alcohol_Tobacco/WOWTURKEY/requirements.txt
python InflationItems/Codes/02_Alcohol_Tobacco/WOWTURKEY/wowturkey_scraper.py
```

Ortak `InflationItems/Codes/daily_csv.py` ve `price_csv.py` repoda bulunmalidir.

Cikti: `InflationItems/Datas/02_Alcohol_Tobacco/WOWTURKEY/wowturkey_YYYY-MM-DD.csv`.
Baslik tam olarak `product_name,price,category_number,sub_category_number`.
Ana kategori 2. Ilk kaynak mesajindaki tablolar ve listeler okunur. Celisen Camel girdileri dislanir; gruplu varyantlar bolunmez. Sigara 230101, kodu bilinmeyen sarmalik tutun 0.

Sayfa her calistirmada yeniden indirilir. Dosya tarihi Europe/Istanbul gozlem gunudur;
kaynak fiyatinin o gun degistigi anlamina gelmez. Fiyat veya gramaj uydurulmaz.
Beklenmeyen tablo, celisen fiyat veya erisim hatasinda islem durur; eski veri kopyalanmaz.
Mevcut gunluk dosya varsayilan olarak korunur. `--output-dir` ile hedef secilebilir;
`--replace-day` yalniz acikca istenen yeniden toplamada kullanilir.
Yalniz CSV yazar; reports/JSON cikarmadan calisir. GitHub'a kendisi push yapmaz.
