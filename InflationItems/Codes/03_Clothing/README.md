# Category 03 — Clothing and Footwear (Giyim ve Ayakkabı) Scrapers

This directory contains the automated daily web scrapers for **Category 03 (03_Clothing / ClothingStores)** of the Inflation Research Study, aligned with the **TÜİK COICOP 2026** classification standard.

---

## 📋 Table of Contents
1. [Architecture & Workflow](#architecture--workflow)
2. [Data Output Standard](#data-output-standard)
   - [COICOP Basket Codes](#coicop-basket-codes)
3. [Master Runner (`run_clothing_scrapers.py`)](#master-runner)
4. [Store Scrapers Technical Reference](#store-scrapers-technical-reference)
   - [Addax](#1-addax)
   - [adL](#2-adl)
   - [Altınyıldız Classics](#3-altınyıldız-classics)
   - [Avva](#4-avva)
   - [Bershka](#5-bershka)
   - [Beymen Club](#6-beymen-club)
   - [Civil](#7-civil)
   - [Colin's](#8-colins)
   - [DeFacto](#9-defacto)
   - [H&M](#10-hm)
   - [Koton](#11-koton)
   - [LC Waikiki](#12-lc-waikiki)
   - [Loft](#13-loft)
   - [Lufian](#14-lufian)
   - [Mudo](#15-mudo)
   - [Pull & Bear](#16-pull--bear)
   - [Stradivarius](#17-stradivarius)
   - [Vakko](#18-vakko)
   - [Zara](#19-zara)
5. [Anti-Bot & Performance Strategies](#anti-bot--performance-strategies)
6. [Daily Auditing & Verification](#daily-auditing--verification)

---

## 🏛 Architecture & Workflow

Each store scraper is fully self-contained inside its respective subfolder under `InflationItems/Codes/03_Clothing/<Store>/`.

```
InflationItems/
├── Codes/
│   └── 03_Clothing/
│       ├── Altınyıldız/
│       ├── Avva/
│       ├── Bershka/
│       ├── Civil/
│       ├── Colins/
│       ├── Defacto/
│       ├── H&M/
│       ├── Koton/
│       ├── LCWaikiki/
│       ├── Loft/
│       ├── Lufian/
│       ├── Mudo/
│       ├── PullandBear/
│       ├── Stradivarius/
│       ├── Vakko/
│       ├── Zara/
│       ├── adL/
│       ├── addax/
│       ├── beymenclub/
│       └── README.md
└── Datas/
    └── 03_Clothing/
        ├── <Store>/
        │   └── <store_name>_<YYYY-MM-DD>.csv
```

### Scraping Paradigms Used
Depending on the target site's architecture, scrapers utilize one of three optimized paradigms:
1. **Direct REST / Catalog JSON APIs** (`Zara`, `Bershka`, `Stradivarius`, `PullandBear`, `adL`, `LCWaikiki`, `Vakko`):
   Fastest and most reliable. Fetches structured product arrays directly from backend or mobile catalog APIs.
2. **Shopify Batch JSON Endpoint** (`Civil`):
   Uses Shopify's native `/products.json?limit=250&page=N` endpoint to retrieve 250 products per single HTTP call with zero browser overhead.
3. **Static Server-Rendered HTML Parsing** (`Avva`, `Beymen Club`, `DeFacto`, `Lufian`):
   Uses `curl_cffi` (impersonating a modern Chrome TLS fingerprint to bypass Cloudflare/Akamai bot checks) and parses HTML elements directly via `BeautifulSoup`.
4. **Headless Selenium Automation** (`Altınyıldız`, `Colin's`, `Addax`):
   Employed when products require client-side execution, infinite scrolling triggers, or complex button clicks. All Selenium drivers run with `--headless=new`, `--no-sandbox`, and `--disable-dev-shm-usage` for Linux server stability.

---

## 💾 Data Output Standard

All scrapers write output directly into the canonical COICOP data folder:
```
InflationItems/Datas/03_Clothing/<Store>/<filename>_<YYYY-MM-DD>.csv
```

Every file is UTF-8 encoded (with BOM `utf-8-sig` where applicable) and must contain at least:
- Product name / title
- Cleaned numeric price (TL)
- Category classification

---

## 🏷 COICOP Basket Codes & Standard 4 Columns

Every Category 03 data file is standardized to strictly 4 columns by `standardize_group03.py`:

| Column | Description |
| :--- | :--- |
| `product_name` | Cleaned product title / name |
| `price` | Product selling price (e.g. `1499.99` or `"1.599,99 TL"`) |
| `category_number` | `03` (Clothing & Footwear) |
| `sub_category_number` | 7-digit TÜİK 2026 basket code with leading zero (e.g. `0312152` boys' trousers), or `0` when the basket has no item for the product |

`coicop_group03.py` decides the code in two steps: who the product is for (baby, girls, boys, women, men) and what it is (trousers, sweatshirt, socks, ...). It reads the product name first and the store's own category columns (`Category`, `kategori`, `product_type`, ...) second, so `Pierre Cardin 6-9 Yaş Pantolon` listed under `Erkek Çocuk Pantolon` becomes `0312152`. When a name has more than one garment word, the last one decides (`Triko Bluz` is a blouse, `Kapüşonlu Hırka` a cardigan, `Oxford Gömlek` a shirt). Babies are under 2 years (`6-18 Ay`), as in the basket.

The master runner (`runs/run_group3.sh`) does this for the run's date after the scrapers finish. By hand:

```bash
# Add codes to one day's files
python3 InflationItems/Codes/03_Clothing/standardize_group03.py 2026-10-24

# Re-code every file after a rule change
python3 InflationItems/Codes/03_Clothing/standardize_group03.py
```

Stores whose files do not say who a product is for (`Zara`, `Pull & Bear`, `Bershka`, and Koton files before its `category` column) mostly get `0` until their scrapers write the site category.

---

## 🚀 Master Runner (`runs/run_group3.sh`)

A centralized runner script is located in the `runs/` directory:
```bash
./runs/run_group3.sh [OPTIONS] [STORE_NAMES...]
```

### Key Features
- **Automatic Environment Detection:** Detects and activates `venv` or `.venv` automatically.
- **Parallel Subprocess Execution:** Defaults to 2 worker threads (prevents server CPU/RAM exhaustion while completing all 18 scrapers promptly).
- **Automated Logging:** Each store's stdout/stderr is redirected to `logs/<YYYY-MM-DD>/03_Clothing__<Store>.log`.
- **Integrity Validation:** Inspects whether a valid CSV was created/updated for the current date and contains at least 10 non-empty rows (`DATA_OK` vs `NO_DATA` vs `PROCESS_ERROR`).
- **Timeout Protection:** Configurable per-scraper timeout (default 2 hours).
- **Basket Codes:** After all scrapers finish, runs `standardize_group03.py` for the run's date, so every new CSV gets `category_number` and `sub_category_number`. Its output goes to `logs/<YYYY-MM-DD>/03_Clothing__standardize.log`, and the summary shows `Codes: OK` or `Codes: FAILED`.

### Usage Examples
```bash
# Run all 18 scrapers with 2 parallel workers
./runs/run_group3.sh

# Run with 4 parallel workers
./runs/run_group3.sh --workers 4

# Run specific scrapers only
./runs/run_group3.sh Zara Civil Avva

# List all configured stores and paths
./runs/run_group3.sh --list
```

---

## 📖 Store Scrapers Technical Reference

### 1. Addax
- **Directory:** `InflationItems/Codes/03_Clothing/addax/`
- **Main Script:** `scraper.py`
- **Method:** Selenium WebDriver (`--headless=new`, `--no-sandbox`, `--disable-dev-shm-usage`).
- **Target Categories:** `yeni-urunler`, `ust-giyim`, `alt-giyim`, `dis-giyim`.
- **Workflow:** Navigates to each category, monitors the DOM for `.product-item` cards, scrolls dynamically while handling lazy loading, deduplicates product codes, and exports to CSV.
- **Output:** `InflationItems/Datas/03_Clothing/addax/addax_urunler_<YYYY-MM-DD>.csv`

### 2. adL
- **Directory:** `InflationItems/Codes/03_Clothing/adL/`
- **Main Script:** `adL_scraper.py`
- **Method:** Internal REST API (`requests` / JSON).
- **Target Categories:** All major clothing categories (`elbise`, `pantolon`, `gomlek`, `canta`, `aksesuar`, etc.).
- **Workflow:** Calls adL's listing API page-by-page (page 0 to N), extracts product names, prices, and subcategories, writing partial batches safely to avoid data loss.
- **Output:** `InflationItems/Datas/03_Clothing/adL/adL_<YYYY-MM-DD>.csv`

### 3. Altınyıldız Classics
- **Directory:** `InflationItems/Codes/03_Clothing/Altınyıldız/`
- **Main Script:** `altinyildiz_scraper.py`
- **Method:** Selenium WebDriver with server-optimized flags (`--headless=new`, `--no-sandbox`, `--disable-dev-shm-usage`, `--disable-gpu`).
- **Workflow:**
  1. Loads home page and discovers all category links ending with `-c`.
  2. Paginates via `?pagenumber=N`.
  3. Extracts product cards (`.ac-pc`), links, names, and prices.
  4. Saves progress after every completed category to allow seamless daily resume.
- **Output:** `InflationItems/Datas/03_Clothing/Altınyıldız/altinyildiz_tum_urunler_<YYYY-MM-DD>.csv`

### 4. Avva
- **Directory:** `InflationItems/Codes/03_Clothing/Avva/`
- **Main Script:** `avva_scraper.py`
- **Method:** Direct HTTP requests using `curl_cffi` / `BeautifulSoup` (No heavy browser required).
- **Target Categories:** 18 men's clothing categories (`takim-elbise`, `ceket`, `pantolon`, `gomlek`, `t-shirt`, `mont`, etc.).
- **Workflow:** Paginates via `?sayfa=N`, parses `.productItem` containers, extracts title from `.productName` / `a.detailLink[title]` and current price from `.discountPriceSpan`, cleaning out the "KDV Dahil" suffix.
- **Output:** `InflationItems/Datas/03_Clothing/Avva/avva_<YYYY-MM-DD>.csv`

### 5. Bershka
- **Directory:** `InflationItems/Codes/03_Clothing/Bershka/`
- **Main Script:** `scripts/run_scraper.py` (orchestrates `scripts/main.py`)
- **Method:** Inditex ITXREST API (`itxrest/2/catalog/store/...`) using `curl_cffi`.
- **Workflow:**
  1. Recursively traverses category tree from Inditex catalog endpoint.
  2. Batches product IDs into `/productsArray` requests.
  3. Parses color, sizing, and buyable SKU prices.
  4. Deduplicates and writes output to CSV.
- **Output:** `InflationItems/Datas/03_Clothing/Bershka/ProductData/bershka_<YYYY-MM-DD>.csv`

### 6. Beymen Club
- **Directory:** `InflationItems/Codes/03_Clothing/beymenclub/`
- **Main Script:** `beymenclubscraper.py`
- **Method:** Direct HTTP requests using `curl_cffi` / `BeautifulSoup`.
- **Target Categories:** Men (`/tr/erkek-30060`) and Women (`/tr/kadin-30058`).
- **Workflow:** Paginates via `?sayfa=N` (50 products/page), parses `.m-productCard` elements, extracts name from `.m-productCard__desc` and active price from `.m-productCard__newPrice`.
- **Output:** `InflationItems/Datas/03_Clothing/beymenclub/<YYYY-MM-DD>.csv`

### 7. Civil
- **Directory:** `InflationItems/Codes/03_Clothing/Civil/`
- **Main Script:** `civil_scraper.py`
- **Method:** Shopify Bulk Catalog API (`https://www.civilim.com/products.json?limit=250&page=N`).
- **Workflow:**
  1. Pulls 250 products per request directly in JSON format.
  2. Applies strict clothing filtering on `product_type` and `title` (keeps baby/child sweatshirts, dresses, trousers, jackets, sets; filters out non-clothing items such as toys, car seats, strollers, and diapers).
  3. Finds the lowest available variant price.
  4. Completes full store scrape in seconds without hitting rate limits (429).
- **Output:** `InflationItems/Datas/03_Clothing/Civil/civilim_<YYYY-MM-DD>.csv`

### 8. Colin's
- **Directory:** `InflationItems/Codes/03_Clothing/Colins/`
- **Main Script:** `colins-scraper.py`
- **Method:** Selenium WebDriver with stealth options (`--headless=new`, `--disable-blink-features=AutomationControlled`).
- **Workflow:** Visits 13 Women's and Men's apparel categories, triggers lazy-load scrolling, clicks the "Daha Fazla Ürün Göster" button across pages, parses embedded product JSON metadata from `data-ga`, and saves directly to the canonical COICOP folder.
- **Output:** `InflationItems/Datas/03_Clothing/Colins/colins_urunler_<YYYY-MM-DD>.csv`

### 9. DeFacto
- **Directory:** `InflationItems/Codes/03_Clothing/Defacto/`
- **Main Script:** `clothingScraper.py`
- **Method:** Direct HTTP requests using `curl_cffi` (`impersonate="chrome120"`).
- **Target Categories:** Women (`yeni-sezon-secim-kadin`), Men (`yeni-sezon-secim-erkek`), Kids & Babies (`yeni-sezon-secim-cocuk-bebek`).
- **Workflow:** Bypasses Akamai TLS fingerprint protection via `curl_cffi`. Reads total item count from `#totalCount`, calculates total pages, iterates `?page=N`, extracts `.product-card__details` names and active prices.
- **Output:** `InflationItems/Datas/03_Clothing/Defacto/defacto_<YYYY-MM-DD>.csv`

### 10. H&M
- **Directory:** `InflationItems/Codes/03_Clothing/H&M/`
- **Main Script:** `hm_scraper.py`
- **Method:** Direct JSON Search API (`https://api.hm.com/search-services/v1/tr_tr/listing/resultpage`) using `curl_cffi` (`impersonate="chrome"`).
- **Target Categories:** 26 clothing, footwear, and accessory categories across Baby (`Bebek`), Girls (`Kız Çocuk` 2-8Y & 9-14Y), Boys (`Erkek Çocuk` 2-8Y & 9-14Y), Women (`Kadın`), and Men (`Erkek`).
- **Workflow:** Queries H&M's search-services REST endpoint (`page-size=72`), extracts product titles, article IDs, active and regular prices, colors, and category codes (`mainCatCode`), deduplicates across categories in segment-priority order, and assigns TÜİK 2026 COICOP basket codes (`category_number`, `sub_category_number`).
- **Output:** `InflationItems/Datas/03_Clothing/H&M/hm_<YYYY-MM-DD>.csv`

### 11. Koton
- **Directory:** `InflationItems/Codes/03_Clothing/Koton/`
- **Main Script:** `scripts/main.py`
- **Method:** S3 XML category sitemap discovery + multi-threaded catalog extraction.
- **Workflow:**
  1. Downloads category sitemap from AWS S3 (`sitemap-categories-1.xml.gz`).
  2. Filters for main clothing categories (`kadin`, `erkek`, `bebek`, `cocuk`).
  3. Fetches products with checkpoint resume support (`checkpoints/koton_checkpoint_<DATE>.json`).
  4. Writes validated CSV dataset.
- **Output:** `InflationItems/Datas/03_Clothing/Koton/koton_<YYYY-MM-DD>.csv` with `product_name`, `price` and `category` (Koton's taxonomy path, e.g. `KIDSWEAR > GIRLSWEAR > GIRLS > DENIM > TROUSERS`, which says whether a product is for girls, boys, babies, women or men).

### 12. LC Waikiki
- **Directory:** `InflationItems/Codes/03_Clothing/LCWaikiki/`
- **Main Script:** `lcwaikiki_scraper.py`
- **Method:** Internal REST API with JSON response parsing (`curl_cffi` impersonating Chrome).
- **Target Categories:** 5 core demographic categories (`kadin`, `erkek`, `kiz-cocuk`, `erkek-cocuk`, `bebek`), 4,000 unique products each (~20,000 total).
- **Workflow:** Queries the internal catalog JSON endpoint (`/tr/ajax/ProductList/ProductListPageData`), extracts brand, title, regular & cart discount prices, and full breadcrumb category taxonomy, exporting clean records with COICOP codes.
- **Output:** `InflationItems/Datas/03_Clothing/LCWaikiki/LCWaikiki_<YYYY-MM-DD>.csv`

### 13. Loft
- **Directory:** `InflationItems/Codes/03_Clothing/Loft/`
- **Main Script:** `loftscraper.py`
- **Method:** Direct HTTP API / HTML catalog crawling.
- **Workflow:** Queries Loft category endpoints, parses products, normalizes numeric prices, and stores results.
- **Output:** `InflationItems/Datas/03_Clothing/Loft/loft_<YYYY-MM-DD>.csv`

### 14. Lufian
- **Directory:** `InflationItems/Codes/03_Clothing/Lufian/`
- **Main Script:** `lufian_scraper.py`
- **Method:** Direct HTTP requests using `requests` + `BeautifulSoup`.
- **Target Categories:** Men (`erkek`) and Women (`kadin`).
- **Workflow:** Iterates paginated listings, parses product card titles, original prices, and cart discount prices, exporting to CSV.
- **Output:** `InflationItems/Datas/03_Clothing/Lufian/lufian_urunler_<YYYY-MM-DD>.csv`

### 15. Mudo
- **Directory:** `InflationItems/Codes/03_Clothing/Mudo/`
- **Main Script:** `scrape_mudo.py`
- **Method:** REST API queries.
- **Workflow:** Fetches Women's and Men's clothing categories, extracts titles, original/discounted prices, discount rates, and outputs clean CSV rows.
- **Output:** `InflationItems/Datas/03_Clothing/Mudo/mudo_clothing_<YYYY-MM-DD>.csv`

### 16. Pull & Bear
- **Directory:** `InflationItems/Codes/03_Clothing/PullandBear/`
- **Main Script:** `main.py`
- **Method:** Inditex ITXREST API (`itxrest/2/catalog` and `itxrest/3/catalog`) using `curl_cffi`.
- **Workflow:** Retrieves all category IDs via `CATALOG_V2_URL/category`, requests batch product arrays via `CATALOG_V3_URL/productsArray`, extracts buyable sizes and pricing in kuruş, converting to TL.
- **Output:** `InflationItems/Datas/03_Clothing/PullandBear/pullandbear_<YYYY-MM-DD>.csv`

### 17. Stradivarius
- **Directory:** `InflationItems/Codes/03_Clothing/Stradivarius/`
- **Main Script:** `StradivariusScraper.py`
- **Method:** Inditex ITXREST API using `curl_cffi`.
- **Workflow:** Traverses category tree, distinguishes real product categories from editorial/campaign categories to avoid duplicate misclassifications, extracts color-level SKU items, and writes deduplicated records.
- **Output:** `InflationItems/Datas/03_Clothing/Stradivarius/stradivarius_<YYYY-MM-DD>.csv`

### 18. Vakko
- **Directory:** `InflationItems/Codes/03_Clothing/Vakko/`
- **Main Script:** `vakko_master_scraper.py`
- **Method:** Category discovery via `vakko_categories.xml` + REST API data extraction.
- **Workflow:** Iterates through category IDs, fetches product JSON batches, parses stock codes, product names, and TL prices, deduplicating records.
- **Output:** `InflationItems/Datas/03_Clothing/Vakko/vakko_<YYYY-MM-DD>.csv`

### 19. Zara
- **Directory:** `InflationItems/Codes/03_Clothing/Zara/`
- **Main Script:** `zara_scraper.py`
- **Method:** Direct JSON Ajax API (`https://www.zara.com/tr/tr/category/<id>/products?ajax=true`) using `curl_cffi`.
- **Workflow:**
  1. Iterates through predefined Men's and Women's category URLs.
  2. Extracts category ID (`v1` parameter) and requests the Ajax endpoint directly.
  3. Bypasses Akamai edge protection via `impersonate="chrome120"` without needing a browser.
  4. Parses `productGroups -> elements -> commercialComponents` products, converts kuruş prices to TL, and saves clean records.
- **Output:** `InflationItems/Datas/03_Clothing/Zara/zara_<YYYY-MM-DD>.csv`

---

## 🛡 Anti-Bot & Performance Strategies

| Challenge | Solution Implemented |
| :--- | :--- |
| **Akamai / Cloudflare TLS Fingerprint blocking** (`DeFacto`, `Zara`, `Pull & Bear`, `Bershka`, `Stradivarius`) | Replaced standard `requests` / heavy headless browsers with `curl_cffi` using Chrome TLS fingerprint impersonation (`impersonate="chrome120"`). |
| **Shopify 429 Too Many Requests** (`Civil`) | Switched from 20,000 sequential single-product page requests to Shopify's bulk JSON API (`/products.json?limit=250`), reducing network calls from 20,000 to ~50. |
| **Missing Headless / Sandbox flags on Linux** (`Altınyıldız`, `Addax`, `Colin's`) | Configured `--headless=new`, `--no-sandbox`, `--disable-dev-shm-usage`, and custom user agents to ensure stability on headless Linux servers. |
| **Missing Heavy Browser Packages (`patchright` / `Camoufox`)** | Eliminated brittle dependencies on heavy browser binaries. Replaced with fast HTTP/REST parsing, preventing disk space exhaustion (`Errno 28`). |
| **COICOP Directory Normalization** | Consolidated all paths from legacy `ClothingStores` to the canonical `03_Clothing` standard, ensuring compatibility with the daily audit system. |

---

## 🔍 Daily Auditing & Verification

The daily health of all Category 03 scrapers is verified using the project audit tool:
```bash
python3 check_daily_data.py --category 03_Clothing
```

This verifies that:
1. Every store folder under `InflationItems/Datas/03_Clothing/` has a valid CSV for today's date.
2. The CSV is non-empty and contains valid data rows.
3. Summary reports are logged to `InflationItems/Logs/Audit/`.
