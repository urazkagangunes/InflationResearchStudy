# Migros Türkiye Product Scraper

A Python-based web scraping tool that systematically extracts product data from [migros.com.tr](https://www.migros.com.tr) through direct integration with the site's REST API endpoints.

## Architecture Overview

The scraper operates through a modular architecture consisting of four core components:

- **`main.py`** - CLI interface and orchestration layer
- **`category_fetcher.py`** - Automated category discovery via API probing
- **`product_fetcher.py`** - Product data extraction and normalization
- **`config.py`** - Centralized configuration management

## Core Functionality

### Category Discovery

Maps the food part of the catalog (group 01) by probing the food sections (IDs 2-6, 70651 Atıştırmalık, 1051 Dondurma, 124 Dondurulmuş Gıda, 125 Hazır Yemek-Meze, 126 Fırın-Pastane, and only the "Bebek Beslenme" sub-category of 9 Bebek) against the `/rest/products/search` endpoint. Extracts sub-category filters from `aggregationGroups[kategoriler].aggregationInfos` arrays, skipping empty categories (count == 0). Non-food sections (detergents, cosmetics, home, toys, pets, books, electronics) are not scraped.

### Data Extraction

- **API Integration**: Direct REST API calls to `https://www.migros.com.tr/rest/products/search`
- **Pagination Handling**: Automatic navigation through all result pages per category
- **Rate Limiting**: One category at a time by default, 1.5 s base delay with jitter (0.5-1.5x multiplier)
- **Error Resilience**: 429 / 403 / 5xx and network errors are retried up to 5 times, honouring `Retry-After` (otherwise 5, 10, 20, 40 s). A category that still fails is not saved half-scraped: it is retried once more at the end, and if it still fails the run reports it and exits with code 1.

### Output Management

- **Format**: the shared 4-column CSV of group 01 (`product_name,price,category_number,sub_category_number`, see `../coicop_food/README.md`), UTF-8 with BOM. Every product from the scraped sections is written, including those with code 0.
- **Deduplication**: Automatic removal of cross-category duplicate products
- **Incremental Saving**: The day's CSV is rewritten after every successful category, so an interrupted run keeps what it scraped. There is no checkpoint or resume; an interrupted or incomplete run is started again from the beginning.
- **Date-stamped Files**: Daily output with the YYYY-MM-DD date in Istanbul time, so a server on UTC writes the right day

## Project Structure

```
InflationItems/Codes/01_Food/Migros/
├── scripts/
│   ├── main.py              # CLI entry point & orchestrator
│   ├── category_fetcher.py  # Discovers the food (sub)categories via the REST API
│   ├── product_fetcher.py   # Paginates through products for a single category
│   └── config.py            # All settings, paths, and API constants
├── requirements.txt
└── README.md

InflationItems/Datas/01_Food/Migros/                   ← output lives here (outside Codes/)
└── migros_<DATE>.csv
```

The daily CSV is the only file the scraper writes. The `checkpoints/` folder holds files from older versions and is no longer written.

## Scraping Pipeline

```
main.py
  │
  ├─ 1. fetch_categories()          ← category_fetcher.py
  │       Probes the food sections against the REST API and extracts
  │       sub-category filters from aggregationGroups.
  │       A section that cannot be fetched is reported as missing.
  │
  ├─ 2. (optional) filter by --category ID
  │
  ├─ 3. ThreadPoolExecutor  (--workers N, default 1)
  │       └─ _scrape_category_worker()  →  fetch_products_for_category()
  │               Paginates, retries, and normalises product records.
  │               After each successful category the CSV is rewritten.
  │
  ├─ 4. Failed categories: wait 60 s, retry once, one at a time
  │
  └─ 5. Final CSV, warn if it has fewer than 80% of the previous day's
         rows, list missing categories and exit 1 if any
```

## Data Schema

Each scraped product is reduced to its name, shown price and Migros sub-category; `coicop_food.write_csv` turns these into the shared format:

| Field                 | Description                                              |
| --------------------- | -------------------------------------------------------- |
| `product_name`        | Product display name (Turkish)                           |
| `price`               | Current shown price in TRY, dot decimal, two decimals    |
| `category_number`     | First two digits of the TÜİK basket item (0 if none)     |
| `sub_category_number` | TÜİK 2026 CPI basket item, with leading zero (0 if none) |

**Price Processing**: API returns prices in kuruş (1/100 TRY). Values are converted to TRY and rounded to 2 decimal places.

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Virtual environment (recommended)

### Installation Steps

```bash
# Navigate to project root
cd InflationResearchStudy

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate     # Windows

# Install dependencies
pip install -r InflationItems/Codes/01_Food/Migros/requirements.txt
```

### Dependencies

- `requests>=2.31.0` - HTTP client for API calls
- `lxml>=5.1.0` - XML processing
- `tqdm>=4.66.0` - Progress bars
- `pandas>=2.2.0` - Data manipulation and CSV export

## Operation Guide

### Execution Requirements

All commands must be executed from the `scripts/` directory to ensure proper module resolution:

```bash
cd InflationItems/Codes/01_Food/Migros/scripts
```

### Command Line Interface

#### Category Discovery

```bash
# Display all available categories with IDs
python main.py --list-categories
```

#### Targeted Scraping

```bash
# Scrape single category (ID 2 = Meyve, Sebze)
python main.py --category 2

# Scrape single category with page limit for testing
python main.py --category 2 --limit 2
```

#### Full Dataset Extraction

```bash
# Complete food scrape with CSV output
python main.py

# Slower requests if Migros still answers 429
python main.py --delay 3
```

More than one worker makes Migros answer 429 (Too Many Requests); keep the default of 1.

#### Debugging

```bash
# Verbose logging for debugging
python main.py --category 2 -v
```

`--category` and `--limit` runs also write today's file (with only what they scraped); run the full scrape afterwards.

### CLI Parameters

| Parameter           | Default         | Description                                   |
| ------------------- | --------------- | --------------------------------------------- |
| `--list-categories` | N/A             | Display category taxonomy and exit            |
| `--category ID`     | All categories  | Limit scraping to specific category ID        |
| `--workers N`       | `1`             | Parallel thread count for category processing |
| `--delay SECONDS`   | `1.5`           | Base delay between requests (with jitter)     |
| `--limit PAGES`     | `0` (unlimited) | Maximum pages per category for testing        |
| `-v, --verbose`     | N/A             | Enable debug-level logging                    |

### Exit Code

`0` when every category was scraped; `1` when a section or category is still missing after the retry pass (the CSV is written anyway, with the missing categories listed in the log) or when nothing was scraped. Schedulers should treat exit code 1 as a failed run and run `python main.py` again from the beginning.

### Output Files

| File Path                                               | Description                  |
| ------------------------------------------------------- | ---------------------------- |
| `InflationItems/Datas/01_Food/Migros/migros_<DATE>.csv` | CSV dataset (UTF-8 with BOM) |

File paths are automatically resolved relative to the script location, ensuring consistent operation regardless of execution directory.

## Configuration Management

### Core Settings

Configuration parameters are centralized in `scripts/config.py`:

| Parameter         | Default       | Function                                   |
| ----------------- | ------------- | ------------------------------------------ |
| `REQUEST_DELAY`      | `1.5` seconds | Base interval between API requests                    |
| `MAX_RETRIES`        | `5`           | Maximum attempts per request                          |
| `RETRY_BACKOFF`      | `5` seconds   | First retry wait, doubled each attempt                |
| `RETRY_BACKOFF_MAX`  | `60` seconds  | Longest retry wait (also caps `Retry-After`)          |
| `FAILED_RETRY_PAUSE` | `60` seconds  | Pause before the retry pass over failed categories    |
| `MIN_ROW_RATIO`      | `0.8`         | Warn below this share of the previous day's row count |
| `DEFAULT_SORT`       | `onerilenler` | API sorting parameter                                 |
| `DEFAULT_WORKERS`    | `1`           | Thread pool size                                      |
| `JITTER_MIN`         | `0.5`         | Minimum delay multiplier for rate limiting            |
| `JITTER_MAX`         | `1.5`         | Maximum delay multiplier for rate limiting            |

### Path Configuration

All file paths are computed relative to the config file location:

- `OUTPUT_DIR`: Target directory for data exports
- Daily file naming with the YYYY-MM-DD date in Istanbul (`Europe/Istanbul`)

### API Configuration

- **Base URL**: `https://www.migros.com.tr`
- **Endpoint**: `/rest/products/search`
- **Required Headers**: Custom `X-Device-PWA` and `X-FORWARDED-REST` for API authentication

## Category Taxonomy

The scraper processes the food sections only:

| ID  | Category         | Scraped                                                   |
| --- | ---------------- | --------------------------------------------------------- |
| 2   | Meyve, Sebze     | all sub-categories                                        |
| 3   | Et, Tavuk, Balık | all sub-categories                                        |
| 4   | Süt, Kahvaltılık | all sub-categories                                        |
| 5   | Temel Gıda       | all sub-categories                                        |
| 6   | İçecek           | all sub-categories                                        |
| 70651 | Atıştırmalık   | all sub-categories                                        |
| 1051  | Dondurma       | all sub-categories                                        |
| 124   | Dondurulmuş Gıda | all sub-categories                                      |
| 125   | Hazır Yemek, Meze | all sub-categories                                     |
| 126   | Fırın, Pastane | all sub-categories                                        |
| 9   | Bebek            | only sub-categories whose label matches `beslenme` (Bebek Beslenme) |

Not scraped: 7 Deterjan-Temizlik, 8 Kişisel Bakım, 10 Ev-Yaşam, 158 Oyuncak, 160 Evcil Hayvan, 165 Kitap, 166 Elektronik.

Atıştırmalık, Dondurma, Dondurulmuş Gıda, Hazır Yemek-Meze and Fırın-Pastane are not sub-categories of 2-6, so they are listed as sections of their own. Their IDs come from the category sitemap (`/hermes/api/sitemaps/sitemap-categories-1.xml`), where IDs are written in hex: `dondurulmus-gida-c-7c` is 124. Several sitemap entries share a name (e.g. six `atistirmalik` pages); only the IDs above return products.

### Subcategory Discovery

For each section, the scraper extracts subcategory filters from API response aggregation data. Categories with zero products are automatically excluded from processing. If Migros renames the baby-food sub-category so that it no longer matches, Bebek is reported as missing; check the labels with `python main.py --list-categories` and update the regex in `category_fetcher.py`.

## Error Handling & Troubleshooting

### Common Issues

| Symptom                    | Cause                            | Resolution                                           |
| -------------------------- | -------------------------------- | ---------------------------------------------------- |
| HTTP 403 Forbidden         | Rate limiting or missing headers | Increase `--delay`; verify API headers in config     |
| HTTP 429 Too Many Requests | Rate limit exceeded              | Keep `--workers 1`, increase `--delay`, run again    |
| Exit code 1, "missing"     | Categories failed after retries  | Run `python main.py` again later the same day        |
| Empty output files         | API structure changes            | Verify `storeProductInfos` key in product_fetcher.py |
| Module import errors       | Incorrect execution directory    | Run from `scripts/` directory                        |

### Debug Mode

Enable verbose logging with `-v` flag for detailed execution information:

```bash
python main.py --category 2 -v
```

## Technical Architecture

### Module Separation

The scraper follows a modular design pattern:

- **`config.py`** - Configuration constants and path management
- **`category_fetcher.py`** - Stateless category discovery via API
- **`product_fetcher.py`** - Stateless product extraction and normalization
- **`main.py`** - Orchestration, CLI handling, and output

### Concurrency Model

- `ThreadPoolExecutor` with one worker by default
- Independent `requests.Session` per thread
- The day's CSV is rewritten after each successful category
- Final deduplication pass across all collected products

### Data Flow

1. Category discovery via API probing
2. Product extraction per category
3. Real-time data validation and normalization
4. Incremental CSV writing
5. One retry pass over failed categories
6. Cross-category deduplication and final dataset export
7. Missing-category report and exit code

---

**Technical Notice**: This tool is designed for research and data analysis purposes. Users must comply with applicable terms of service and rate limiting policies.
