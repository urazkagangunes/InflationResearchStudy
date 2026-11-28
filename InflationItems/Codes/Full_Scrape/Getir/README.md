# Getir Multi-Category Scraper

Scrapes daily product names and prices across Getir categories via Getir's client API (`https://getirx-client-api-gateway.getirapi.com`), maps each item to TÜİK COICOP 2026 `category_number` and 7-digit `sub_category_number`, and writes per-category daily CSVs into:

```
InflationItems/Datas/<Category>/Getir/getir_YYYY-MM-DD.csv
```

## Usage

Run all categories:

```bash
python3 InflationItems/Codes/Full_Scrape/Getir/getir_scraper.py
```

Run a bounded test (3 categories):

```bash
python3 InflationItems/Codes/Full_Scrape/Getir/getir_scraper.py --limit-categories 3
```
