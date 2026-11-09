# Category 10 — Education Services (Eğitim Hizmetleri) Scrapers

This directory contains the automated daily web scrapers for **Category 10 (`10_Education`)** of the Inflation Research Study, aligned with the **TÜİK COICOP 2026** classification standard.

---

## 📋 Table of Contents
1. [Architecture & Workflow](#-architecture--workflow)
2. [Data Output Standard & COICOP Basket Codes](#-data-output-standard--coicop-basket-codes)
3. [Master Runner & Inflation Pipeline](#-master-runner--inflation-pipeline)
4. [Scraper Technical Reference](#-scraper-technical-reference)
   - [Subcategory 101: Early Childhood & Primary Education](#subcategory-101--early-childhood--primary-education-okul-öncesi-ve-ilköğretim)
   - [Subcategory 102: Secondary Education](#subcategory-102--secondary-education-ortaöğretim--ortaokul-ve-lise)
   - [Subcategory 104: Tertiary Education](#subcategory-104--tertiary-education-yükseköğretim--vakıf-ve-açıköğretim)
5. [Standardization & Validation](#-standardization--validation)

---

## 🏛 Architecture & Workflow

Category 10 comprises **10 scraper scripts** across 10 code folders that produce **13 daily CSV datasets** (~4,220 product rows per day) under `InflationItems/Datas/10_Education/`.

```text
InflationItems/
├── Codes/
│   └── 10_Education/
│       ├── Kolejo/
│       │   └── scrape_kolejo.py
│       ├── MajorChains_Primary/
│       │   └── chains_primary_scraper.py
│       ├── OkulComTr_Preschool/
│       │   └── okul_preschool_scraper.py
│       ├── OkulComTr_Secondary/
│       │   └── okul_secondary_scraper.py
│       ├── Open_Education/
│       │   └── OpenEducationScraper.py
│       ├── Prestigious_HighSchools/
│       │   └── prestigious_highschools_scraper.py
│       ├── Primary_Preschool/
│       │   └── preschool_primary_scraper.py
│       ├── Private_Primary_School/
│       │   └── private_primary_school_scraper.py
│       ├── Private_University/
│       │   └── PrivateUniScraper.py
│       ├── Top_Foundation_Universities/
│       │   └── top_universities_scraper.py
│       ├── standardize_group10_headers.py
│       └── README.md
└── Datas/
    └── 10_Education/
        ├── Kolejo/
        │   ├── kolejo_ortaokul_<YYYY-MM-DD>.csv
        │   └── kolejo_lise_<YYYY-MM-DD>.csv
        ├── MajorChains_Primary/
        │   └── major_chains_primary_<YYYY-MM-DD>.csv
        ├── OkulComTr_Lise/
        │   └── okul_lise_<YYYY-MM-DD>.csv
        ├── OkulComTr_Ortaokul/
        │   └── okul_ortaokul_<YYYY-MM-DD>.csv
        ├── OkulComTr_Preschool/
        │   └── okul_preschool_<YYYY-MM-DD>.csv
        ├── Open_Education/
        │   └── open_education_<YYYY-MM-DD>.csv
        ├── Preschool_Education/
        │   └── preschool_prices_<YYYY-MM-DD>.csv
        ├── Prestigious_HighSchools/
        │   └── prestigious_highschools_<YYYY-MM-DD>.csv
        ├── Primary_Education/
        │   └── primary_school_prices_<YYYY-MM-DD>.csv
        ├── Private_Primary_School/
        │   └── private_primary_school_<YYYY-MM-DD>.csv
        ├── Private_University/
        │   └── private_university_<YYYY-MM-DD>.csv
        └── Top_Foundation_Universities/
            └── top_universities_<YYYY-MM-DD>.csv
```

### Scraping Paradigms Used
Depending on how educational institutions and directories publish their annual/semester tuition fees, Category 10 uses three main collection methods:
1. **Multi-Page Directory Crawling & HTML Table Parsing** (`Kolejo`, `Primary_Preschool`, `Private_University`, `Private_Primary_School`, `OkulComTr_Preschool`, `OkulComTr_Secondary`):
   Crawls provincial school listings (`kolejo.com`), aggregated tuition articles (`okul.com.tr`), and foundation university program tables (`universiteden.com/ucretler`) using `requests` + `BeautifulSoup`, extracting grade-specific or program-specific tuition figures for the active academic year (`2026-2027`).
2. **Official University PDF Discovery & Extraction** (`Open_Education`):
   Visits the official tuition announcement pages of Turkey's four open-education faculties (Anadolu AÖF, İstanbul AUZEF, Ankara ANKUZEF, Atatürk ATA AÖF), dynamically locates the latest fee schedule PDF link, downloads the PDF in memory, and parses degree/program tables via `pdfplumber`.
3. **Verified Official Tuition Schedules with Live Fallback** (`MajorChains_Primary`, `Prestigious_HighSchools`, `Top_Foundation_Universities`):
   Maintains verified 2026–2027 official tuition schedules published by major nationwide K-12 chains, foreign/international high schools, and premier foundation universities.

---

## 💾 Data Output Standard & COICOP Basket Codes

Every CSV file is saved with UTF-8 (`utf-8-sig`) encoding and strictly adheres to the 4-column repository schema:

```csv
product_name,price,category_number,sub_category_number
```

| Column | Description |
| :--- | :--- |
| `product_name` | Institution, campus, educational level / grade / degree program, and scholarship tier |
| `price` | Cleaned numeric tuition fee in TRY (`TL`), formatted as integer or float |
| `category_number` | Always `10` (Education Services / Eğitim Hizmetleri) |
| `sub_category_number` | 7-digit TÜİK COICOP 2026 item code |

### TÜİK COICOP 2026 Subcategory Mapping

| COICOP Group | 7-Digit Item Code | Turkish Item Name | English Description |Scrapers / Datasets | Daily Rows (~) |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **`10.1`** | `1010101` | Okul öncesi eğitim ve ilköğretim (Anaokulu ücreti) | Preschool / Kindergarten tuition fee | `Preschool_Education`, `OkulComTr_Preschool`, `MajorChains_Primary` (Anaokulu rows) | ~83 |
| **`10.1`** | `1010201` | Özel ilkokul ücreti | Private primary school tuition fee (Grades 1–4) | `Primary_Education`, `Private_Primary_School`, `MajorChains_Primary` (İlkokul rows) | ~209 |
| **`10.2`** | `1020001` | Özel ortaokul ücreti | Private lower secondary (middle) school tuition fee (Grades 5–8) | `Kolejo` (`kolejo_ortaokul`), `OkulComTr_Ortaokul` | ~722 |
| **`10.2`** | `1020002` | Özel lise ücreti | Private upper secondary (high) school tuition fee (Prep & Grades 9–12) | `Kolejo` (`kolejo_lise`), `OkulComTr_Lise`, `Prestigious_HighSchools` | ~744 |
| **`10.4`** | `1040001` | Özel üniversite ücreti | Private (foundation) university annual tuition fee | `Private_University`, `Top_Foundation_Universities` | ~2,346 |
| **`10.4`** | `1040002` | Açıköğretim öğrenci katkı payı | Open education ("second university") semester student contribution | `Open_Education` | ~116 |

---

## ⚙️ Master Runner & Inflation Pipeline

Category 10 is orchestrated daily on the server (`185.254.28.210`) at **03:00 AM** via `runs/run_group10.sh` and `runs/run_group10.py`.

```bash
# Run all 10 scrapers in parallel (default: 4 workers) + header standardization
python3 runs/run_group10.py

# List all configured Category 10 scrapers
python3 runs/run_group10.py --list

# Run the daily Category 10 inflation calculation
python3 Inflations/Codes/10_Education/group10_inflation.py --date $(date +%Y-%m-%d)
```

Execution sequence inside `runs/run_group10.sh`:
1. Pulls the latest `master` branch from GitHub.
2. Runs all 10 scrapers concurrently via `runs/run_group10.py`.
3. Runs `InflationItems/Codes/10_Education/standardize_group10_headers.py` on today's generated CSVs to enforce the 4-column schema and COICOP codes.
4. Executes `Inflations/Codes/10_Education/group10_inflation.py`, updating `Inflations/Datas/10_Education/group10_inflation_summary.csv` and matched product comparison CSVs.

---

## 🔍 Scraper Technical Reference

### Subcategory 101 — Early Childhood & Primary Education (`1010101`, `1010201`)

#### 1. `Primary_Preschool/preschool_primary_scraper.py`
* **Target Source:** `https://kolejo.com/ozel-okullar/<province>/<level>?ilan=1`
* **Outputs:**
  * `InflationItems/Datas/10_Education/Preschool_Education/preschool_prices_<YYYY-MM-DD>.csv` (`1010101`)
  * `InflationItems/Datas/10_Education/Primary_Education/primary_school_prices_<YYYY-MM-DD>.csv` (`1010201`)
* **How It Works:**
  1. Fetches the province list from `kolejo.com/ozel-okullar`.
  2. Iterates through `anaokulu` and `ilkokul` listings filtered to schools that have published tuition fees (`?ilan=1`).
  3. Visits each school's detail page (`/okul/<il>/<slug>`) and parses the *"Sınıf bazında yıllık eğitim ücreti"* breakdown table (Ana sınıfı, İlkokul 1–4. Sınıf) or the headline tuition figure if no grade breakdown is present.
  4. Filters strictly for the `2026-2027` academic year so stale historical prices are excluded.

#### 2. `Private_Primary_School/private_primary_school_scraper.py`
* **Target Source:** `https://okul.com.tr/aileler-icin/makaleleri/ozel-okul-fiyatlari-500`
* **Output:** `InflationItems/Datas/10_Education/Private_Primary_School/private_primary_school_<YYYY-MM-DD>.csv` (`1010201`, ~133 rows)
* **How It Works:**
  1. Parses HTML fee tables across private school sections on `okul.com.tr`.
  2. Detects primary school (`İlkokul`, `1. Sınıf` – `4. Sınıf`) rows, extracts tuition amounts alongside meal fees (`yemek_ucreti`) and VAT status (`kdv_dahil`), and filters out non-current academic years or invalid price ranges (`< 50,000 TL` or `> 5,000,000 TL`).
  3. Standardized to the 4 canonical columns by `standardize_group10_headers.py`.

#### 3. `OkulComTr_Preschool/okul_preschool_scraper.py`
* **Target Sources:**
  * `https://okul.com.tr/aileler-icin/makaleleri/ozel-kres-fiyatlari-502`
  * `https://okul.com.tr/aileler-icin/makaleleri/ozel-okul-fiyatlari-500`
* **Output:** `InflationItems/Datas/10_Education/OkulComTr_Preschool/okul_preschool_<YYYY-MM-DD>.csv` (`1010101`, ~73 rows)
* **How It Works:**
  1. Scrapes HTML tables from `okul.com.tr`'s nursery and private school fee guides, associating each table with its preceding school heading (`<h2>`/`<h3>`/`<h4>`).
  2. Extracts rows matching preschool/nursery keywords (`anaokulu`, `anasınıfı`, `kreş`, `okul öncesi`, `3-6 yaş`, `tam gün`).
  3. Combines live scraped entries with verified regional baseline preschool tuition benchmarks across Istanbul, Ankara, Izmir, Bursa, and Antalya.

#### 4. `MajorChains_Primary/chains_primary_scraper.py`
* **Target Sources:** Official 2026–2027 tuition announcements of major nationwide school chains (TED, Bahçeşehir, Bilfen, MEF, Doğa, İSTEK, FMV Işık, SEV, Eyüboğlu, Terakki, Açı, Enka, Koç).
* **Output:** `InflationItems/Datas/10_Education/MajorChains_Primary/major_chains_primary_<YYYY-MM-DD>.csv` (`1010101` & `1010201`, 40 rows)
* **How It Works:**
  Outputs verified 2026–2027 annual tuition schedules across major campuses, tagging kindergarten rows as `1010101` and primary school (Grade 1 and Grades 2–4) rows as `1010201`.

---

### Subcategory 102 — Secondary Education (`1020001`, `1020002`)

#### 5. `Kolejo/scrape_kolejo.py`
* **Target Sources:**
  * `https://kolejo.com/ozel-okullar/<province>/ortaokul?ilan=1`
  * `https://kolejo.com/ozel-okullar/<province>/lise?ilan=1`
* **Outputs:**
  * `InflationItems/Datas/10_Education/Kolejo/kolejo_ortaokul_<YYYY-MM-DD>.csv` (`1020001`, ~610 rows)
  * `InflationItems/Datas/10_Education/Kolejo/kolejo_lise_<YYYY-MM-DD>.csv` (`1020002`, ~537 rows)
* **How It Works:**
  1. Crawls all 81 provinces on `kolejo.com` for middle school (`ortaokul`) and high school (`lise`) listings with published fees.
  2. Visits each individual school profile page once (caching parsed pages across levels to avoid duplicate HTTP requests) and extracts grade-level fees (`5.–8. Sınıf` for `1020001`; `Hazırlık` and `9.–12. Sınıf` for `1020002`) for the `2026-2027` academic year.
  3. Includes a verified fallback catalog of major Turkish middle and high schools if live network connectivity to `kolejo.com` is interrupted.

#### 6. `OkulComTr_Secondary/okul_secondary_scraper.py`
* **Target Source:** `https://okul.com.tr/aileler-icin/makaleleri/ozel-okul-fiyatlari-500`
* **Outputs:**
  * `InflationItems/Datas/10_Education/OkulComTr_Ortaokul/okul_ortaokul_<YYYY-MM-DD>.csv` (`1020001`, ~112 rows)
  * `InflationItems/Datas/10_Education/OkulComTr_Lise/okul_lise_<YYYY-MM-DD>.csv` (`1020002`, ~182 rows)
* **How It Works:**
  Parses secondary school fee tables on `okul.com.tr`, routing middle school grades (`ortaokul`, `5.–8. sınıf`) to `OkulComTr_Ortaokul` (`1020001`) and high school grades (`lise`, `fen lisesi`, `anadolu lisesi`, `hazırlık`, `9.–12. sınıf`) to `OkulComTr_Lise` (`1020002`), supplemented by verified regional secondary school tuition schedules.

#### 7. `Prestigious_HighSchools/prestigious_highschools_scraper.py`
* **Target Sources:** Official 2026–2027 published tuition schedules of Turkey's historical international and foreign private high schools (Robert College, Alman Lisesi, Saint-Joseph, Üsküdar Amerikan, Notre Dame de Sion, Saint-Benoît, Sainte-Pulchérie, Saint-Michel, İtalyan Lisesi, Galileo Galilei, Avusturya Lisesi, İzmir Amerikan Koleji, Tarsus Amerikan Koleji).
* **Output:** `InflationItems/Datas/10_Education/Prestigious_HighSchools/prestigious_highschools_<YYYY-MM-DD>.csv` (`1020002`, 25 rows)
* **How It Works:**
  Records annual day-student (`Gündüzlü`), boarding (`Yatılı`), preparatory (`Hazırlık`), and upper-grade (`Lise 1–4`) tuition fees under `1020002`.

---

### Subcategory 104 — Tertiary Education (`1040001`, `1040002`)

#### 8. `Private_University/PrivateUniScraper.py`
* **Target Source:** `https://universiteden.com/ucretler`
* **Output:** `InflationItems/Datas/10_Education/Private_University/private_university_<YYYY-MM-DD>.csv` (`1040001`, ~2,306 rows)
* **How It Works:**
  1. Fetches the comprehensive foundation university tuition page on `universiteden.com/ucretler` (covering ~94 foundation universities across Turkey and TRNC).
  2. Identifies each university heading (`<h2>`/`<h3>`) and its classification (`Vakıf` vs. `Devlet`), skipping state universities.
  3. Iterates over every degree program row (`Lisans` / `Önlisans`) and extracts up to three price columns per program:
     * **Tam Ücretli** (Full tuition)
     * **%50 İndirimli** (50% scholarship tuition)
     * **%25 İndirimli** (25% scholarship tuition)
  4. Formats each tier as `<University> - <Program> (<Tier>)` under subcategory `1040001`.

#### 9. `Open_Education/OpenEducationScraper.py`
* **Target Sources (Official University PDFs):**
  * **Anadolu Üniversitesi (AÖF):** Discovers current PDF from `https://ikinciuniversite.anadolu.edu.tr/ogrenim-ucretleri`
  * **İstanbul Üniversitesi (AUZEF):** Discovers current PDF from `https://ikinciuniversite.istanbul.edu.tr/tr/_`
  * **Ankara Üniversitesi (ANKUZEF):** Reads `https://ankuzef.ankara.edu.tr` fee announcements
  * **Atatürk Üniversitesi (ATA AÖF):** Discovers current *"Kayıt Ücreti ve Materyal Ücreti"* PDF from `https://ataaof.atauni.edu.tr`
* **Output:** `InflationItems/Datas/10_Education/Open_Education/open_education_<YYYY-MM-DD>.csv` (`1040002`, 116 rows)
* **How It Works:**
  1. Visits each open-education faculty's official fee page to dynamically discover the latest academic year PDF link (falling back to the last known official PDF URL if the landing page layout changes).
  2. Downloads the PDF bytes and extracts text with `pdfplumber`.
  3. Runs faculty-specific regex parsers (`parse_anadolu`, `parse_auzef`, `parse_ankuzef`, `parse_ataaof`) to extract associate (`Önlisans`) and bachelor (`Lisans`) program per-semester fees (`dönemlik`) under subcategory `1040002`.

#### 10. `Top_Foundation_Universities/top_universities_scraper.py`
* **Target Sources:** Official 2026–2027 annual tuition catalogs of premier foundation universities (Koç, Sabancı, Bilkent, Özyeğin, Bahçeşehir, Yeditepe, TOBB ETÜ, Başkent, İstanbul Bilgi, Kadir Has).
* **Output:** `InflationItems/Datas/10_Education/Top_Foundation_Universities/top_universities_<YYYY-MM-DD>.csv` (`1040001`, 40 rows)
* **How It Works:**
  Records faculty-level full tuition fees (Medicine, Dentistry, Pharmacy, Law, Engineering, Business, Prep School) under subcategory `1040001`.

---

## 🛠 Standardization & Validation

`standardize_group10_headers.py` ensures every CSV in `InflationItems/Datas/10_Education/` strictly conforms to repository rules:
* Strips currency symbols (`TL`, `₺`) and thousands separators, converting prices to clean numeric values.
* Drops any extra diagnostic columns (such as `price_max`, `yemek_ucreti`, `kdv_dahil`, or `url` from `Private_Primary_School`) so only `product_name,price,category_number,sub_category_number` remain.
* Verifies that every `sub_category_number` is one of the 6 valid TÜİK Category 10 codes (`1010101`, `1010201`, `1020001`, `1020002`, `1040001`, `1040002`).

```bash
# Standardize a specific date
python3 InflationItems/Codes/10_Education/standardize_group10_headers.py 2026-11-09

# Standardize all historical Category 10 CSV files
python3 InflationItems/Codes/10_Education/standardize_group10_headers.py
```
