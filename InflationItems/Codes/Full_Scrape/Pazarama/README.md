# Pazarama Multi-Category Scraper

Scrapes daily product names and prices across Pazarama (`https://www.pazarama.com`) categories discovered from `https://www.pazarama.com/sitemaps/kategoriler/sitemap_0.xml`, maps each item to its TÜİK COICOP 2026 `category_number` and 7-digit `sub_category_number`, and writes per-category daily CSVs into:

```
InflationItems/Datas/<Category>/Pazarama/pazarama_YYYY-MM-DD.csv
```

## Usage

Run with default settings (all sitemap categories, up to 5 pages per category, 6 workers):

```bash
python InflationItems/Codes/Full_Scrape/Pazarama/pazarama_scraper.py
```

Run a bounded test (e.g. 5 categories, 2 pages each):

```bash
python InflationItems/Codes/Full_Scrape/Pazarama/pazarama_scraper.py --limit-categories 5 --max-pages 2
```

Filter by Pazarama category prefix (e.g. `K04` Electronics, `K08` Clothing, `K11` Supermarket):

```bash
python InflationItems/Codes/Full_Scrape/Pazarama/pazarama_scraper.py --prefix K04 K11 --max-pages 3
```
