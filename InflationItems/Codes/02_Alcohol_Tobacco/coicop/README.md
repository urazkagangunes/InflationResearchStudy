# TÜİK basket codes for group 02

Every scraper in `02_Alcohol_Tobacco` writes four columns, the same as groups 05 and 06:

```
product_name,price,category_number,sub_category_number
Yeni Rakı Yeni Seri 70 cl,1525.00,02,0211001
Mumm Cordon Rouge 75 cl,4750.00,02,0212101
MARLBORO EDGE,123.0,02,0230101
Beefeater London Dry 70 cl,1425.00,0,0
```

(HaberGazetesi, KarekodMigros, RizeTakip and HaberGazetesi, 2026-10-30 test run.)

`sub_category_number` is the product's item in TÜİK's 2026 CPI basket, with its leading zero; `category_number` is its first two digits; a product the basket has no item for gets 0 in both. Group 02 has six items: raki, vodka, whisky, wine, beer and cigarettes. Gin, tequila, rum, liqueurs, rolling tobacco and Butikicki's preparation and serving goods get 0. `mapping_guide.md` says which product belongs to which item.

## How a code is chosen

`coicop.codes(name, category, store)` returns the pair; `coicop.row(name, price, category, store)` returns a CSV row in `coicop.FIELDS` order. The engine is the one in `05_Furnishings/coicop` (same normalisation, rule format and audit), with its own `rules.py` and `basket_2026.csv` copy. The scraper passes the drink type the product was listed under: the page (AlkolFiyatlari, BirGun's guides, EnUcuzFiyatlari, PiyasaDetay, TekelList), the table heading (AydinHavadisleri, HaberGazetesi, KarekodMetro), the product type (IyiSarap), the scraper's own brand classification (KarekodMigros) or "Sigara" for cigarette articles and the WOWTURKEY thread. A drink type in the name decides first, then the category.

## Daily files

`coicop/daily.py` writes the file, so all 16 scrapers behave the same:

- `InflationItems/Datas/02_Alcohol_Tobacco/<Source>/<source>_YYYY-MM-DD.csv`, the data folder mirroring the code folder; the prefix is the folder name in lower case.
- The day is taken in Europe/Istanbul, also on a server running on UTC.
- Rows without a price are left out.
- If the folder already has a file for the day, under any prefix, the scraper stops before fetching and the file is left as it is. To redo a day, delete its file first.
- Sources that put a new list under a new link look the newest one up before reading it: RizeTakip, MilliGazete and EnUcuzFiyatlari in the site's sitemap (`daily.sitemap_links`), WOWTURKEY in its forum section. If the newest list cannot be read, nothing is written; an old list is not filed as today's.

Scrapers find this folder by walking up from their own path:

```python
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402
```

The group no longer uses `InflationItems/Codes/daily_csv.py` or `price_csv.py`; those stay for 04 and 07.

## Running

From the repository root, one source at a time:

```bash
python InflationItems/Codes/02_Alcohol_Tobacco/TekelList/tekellist_scraper.py
```

The scrapers need `requests` and `beautifulsoup4`; none uses a browser.

## Changing the rules

Add or move a rule in `rules.py`, then check that nothing else moved:

```bash
python InflationItems/Codes/02_Alcohol_Tobacco/coicop/validation/validate.py <gold.csv>
```

Setting `COICOP_AUDIT=<folder>` while the scrapers run keeps every call's inputs in `audit_<source>.tsv`; `validation/sample.py` draws a fresh stratified sample from such a run.

## Validation

See `validation/README.md`.
