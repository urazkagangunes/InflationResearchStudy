# TÜİK basket codes and the daily CSV for group 01

Since October 2026 every market scraper in `01_Food` writes the four columns the other groups use:

```
product_name,price,category_number,sub_category_number
Sütaş Tam Yağlı Süt 1 L,42.50,01,0114111
Fairy Bulaşık Deterjanı 650 ml,89.90,05,0561102
Nivea Krem 30 ml,64.95,13,1312023
Oyuncak Araba,149.90,0,0
```

`sub_category_number` is the product's item in TÜİK's 2026 CPI basket (CPI methodological notes, Appendix 1), written with its leading zero; `category_number` is its first two digits; a product the basket has no item for gets 0 in both. Prices are written with a dot and two decimals. The file is `InflationItems/Datas/01_Food/<Store>/<prefix>_YYYY-MM-DD.csv`, dated in Istanbul time.

## Writing the file

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # .../Codes/01_Food
import coicop_food

rows = [(name, price, site_category), ...]   # or just (name, price)
path, count = coicop_food.write_csv("Migros", rows, prefix="migros")
```

`write_csv` parses prices in any of the usual forms (`12,50`, `1.234,56 TL`, `₺49,95`, numbers), drops rows without a name or a positive price, and keeps the first price of a name seen twice. Pass the site category the product was listed under when the scraper has it; it settles names that are ambiguous on their own. `coicop_food.codes(name, category, store)` and `coicop_food.row(...)` give the codes or one row if a scraper writes the file itself (Hakmar and Şok keep their own 7-digit codes and use `codes` only for products without one).

## How a code is chosen

1. `rules.py` `FOOD`: food, drinks, alcohol and tobacco. Skipped when the name has a `NON_FOOD` word (deterjan, şampuan, kedi maması...), so "limon kokulu deterjan" never becomes a lemon.
2. `rules.py` `MARKET`: the non-food shelves of a supermarket (diapers, pads, cosmetics, insecticides, detergents by brand).
3. Group 05's package `05_Furnishings/coicop` for everything else (household goods, appliances, personal care it already covers).

The rule format is the same as group 05's (see its README): `(code, name regex, category regex, unless regex, stores, note)` on normalized text, first match wins, so prepared and composite products come before their ingredients ("domates salçası" before "domates", "çikolatalı gofret" before "çikolata", "meyve suyu" before the fruit).

On the 25 October scrape of 23 markets (101,028 products) 92% of products get a code; a hand check of 120 random coded products found about 93% right, and on Hakmar and Şok the codes agree with the hand-assigned ones for 83% of products. What is left without a code is mostly outside the basket (vitamins, electronics, toys).

## Changing the rules

Add or move a rule in `rules.py` and check a few names:

```bash
python -c "import sys; sys.path.insert(0, 'InflationItems/Codes/01_Food'); import coicop_food as c; print(c.match('Pınar Süt 1 L'))"
```

`match` returns the code and the rule that gave it (`food:N`, `market:N` or `coicop:N`), which is the quickest way to see why a product landed where it did. Do not change `05_Furnishings/coicop` for food; it belongs to group 05 and its scrapers depend on it.

The nightly server checkout must include `InflationItems/Codes/05_Furnishings/coicop` next to `InflationItems/Codes/01_Food` (sparse checkout).
