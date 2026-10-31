# WOWTURKEY

Kaynak: https://www.wowturkey.com/konu/guncel-zamli-sigara-fiyatlari-agustos-2026.13949/

Python 3.10+ gerekir. Repo kokunden:

```sh
python -m pip install -r InflationItems/Codes/02_Alcohol_Tobacco/WOWTURKEY/requirements.txt
python InflationItems/Codes/02_Alcohol_Tobacco/WOWTURKEY/wowturkey_scraper.py
```

Kodlar ve gunluk dosya grubun ortak paketinden (`02_Alcohol_Tobacco/coicop`); koktaki `daily_csv.py` ve `price_csv.py` kullanilmaz.

Cikti: `InflationItems/Datas/02_Alcohol_Tobacco/WOWTURKEY/wowturkey_YYYY-MM-DD.csv`.
Baslik tam olarak `product_name,price,category_number,sub_category_number`.
Kodlar metin: ana kategori 02, sigara 0230101; sarmalik tutun ve Captain Black 0. Ilk kaynak mesajindaki tablolar ve listeler okunur. Celisen Camel girdileri dislanir; gruplu varyantlar bolunmez.

Konu numarasiyla (13949) okunur: moderator konunun basligini degistirdikce adresi degisiyor, site eski adresi yenisine yonlendiriyor. Forumun "Sicak Firsatlar" bolumunun ilk uc sayfasinda daha yeni bir "guncel zamli sigara fiyatlari" konusu varsa o okunur.
Dosya tarihi Europe/Istanbul gozlem gunudur; kaynak fiyatinin o gun degistigi anlamina gelmez. Fiyat veya gramaj uydurulmaz.
Beklenmeyen tablo, celisen fiyat veya erisim hatasinda islem durur; eski veri kopyalanmaz.
Gunun dosyasi varsa hicbir sey cekilmez ya da yazilmaz; bir gunu yeniden toplamak icin once dosyasi silinir. `--output-dir` ile hedef secilebilir.
Yalniz CSV yazar; reports/JSON cikarmadan calisir. GitHub'a kendisi push yapmaz.
