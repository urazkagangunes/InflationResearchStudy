# CPI Category 11 Price Scraping Project

## Purpose

Collect online prices for the terminal categories under **11 — Restaurants and accommodation services**. Use two separate scraper implementations: one for restaurant and food-service products, and one for accommodation services. Save the collected results as CSV files.

This README specifies the project requirements. The scrapers are to be implemented separately.

## Category structure

`CPI_category_11.csv` defines the project's category hierarchy. Its columns are:

| Column | Meaning |
| --- | --- |
| `product_names` | Category or product-class name from the source classification. |
| `category_number` | `11` for every row. |
| `sub_category_number` | Original classification code for a terminal category. Empty for categories that have subclasses. |
| `parent-class` | Immediate parent classification code. Empty only for class `11` itself. |

Only rows with a nonempty `sub_category_number` are scraping targets. Rows with an empty value organize the folder hierarchy and must not produce separate scraped datasets. The current structure has **20 scraping targets: 17 restaurant/food-service categories and 3 accommodation categories**.

Preserve the original codes and category names. Do not merge similar categories, including full-service and limited-service restaurants, or university and school canteens.

### Intermediate classification codes

The structure CSV deliberately leaves `sub_category_number` empty for intermediate categories. Consequently, it does not store each intermediate row's own code explicitly. Use the following mapping, taken from the source PDF, to resolve those rows and their parent relationships. Do not infer an intermediate code from its name alone: `Accommodation services` appears at two levels.

| Class code | Class name | Parent code |
| --- | --- | --- |
| 11 | Restaurants and accommodation services | |
| 111 | Food and beverage serving services | 11 |
| 1111 | Restaurants, cafés and the like | 111 |
| 11111 | Restaurants, cafés and the like – with full service | 1111 |
| 11112 | Restaurants, cafés and the like – with limited service | 1111 |
| 1112 | Canteens, cafeterias and refectories | 111 |
| 11121 | Canteens and cafeterias of universities, schools and kindergartens | 1112 |
| 112 | Accommodation services | 11 |
| 1120 | Accommodation services | 112 |
| 11201 | Hotels, motels, inns and similar accommodation services | 1120 |
| 11203 | Accommodation services of boarding schools, universities and other educational establishments | 1120 |

## Scrapers and coverage

The restaurant scraper handles all terminal categories under `111`. The accommodation scraper handles all terminal categories under `112`.

| Subcategory code | Subcategory name | Scraper |
| --- | --- | --- |
| 1111130 | Soups (full-service restaurants) | Restaurant |
| 1111131 | Hot meals (full-service restaurants) | Restaurant |
| 1111132 | Kebabs (full-service restaurants) | Restaurant |
| 1111133 | Pide (full-service restaurants) | Restaurant |
| 1111135 | Sandwiches (full-service restaurants) | Restaurant |
| 1111144 | Desserts (full-service restaurants) | Restaurant |
| 1111148 | Breakfast (full-service restaurants) | Restaurant |
| 1111152 | Hot beverages (full-service restaurants) | Restaurant |
| 1111153 | Cold beverages (full-service restaurants) | Restaurant |
| 1111155 | Ayran (full-service restaurants) | Restaurant |
| 1111156 | Alcoholic beverages (full-service restaurants) | Restaurant |
| 1111207 | Çiğ köfte (limited-service restaurants) | Restaurant |
| 1111231 | Pizza (limited-service restaurants) | Restaurant |
| 1111237 | Hamburger (limited-service restaurants) | Restaurant |
| 1112108 | Toast (canteens) | Restaurant |
| 1112113 | Simit (canteens) | Restaurant |
| 1112120 | Tea (canteens) | Restaurant |
| 1120101 | Hotel accommodation fee | Accommodation |
| 1120301 | Private dormitory fee (university) | Accommodation |
| 1120398 | Public dormitory fee (university) | Accommodation |

## Folder organization

Keep the category structure CSV and this README at the project root. Place all scraping code, configuration, dependencies, shared utilities, and the run-all entry point inside **`Code`**. Place final result CSVs inside **`Data`**.

Both roots must contain the same category-folder hierarchy, with one folder per level through the terminal category. **Every category folder uses a short, readable name for its category, not its numeric classification code.** The official names in `product_names` and the mapping above are long, so each class has a short folder name instead: for example, `Food and beverage` for *Food and beverage serving services*, and `Hamburger` for *Hamburger (limited-service restaurants)*. A terminal folder does not repeat the service setting, because its parent folder already shows it. Code directories contain the category-specific scraping modules or adapters; the corresponding Data directories contain only final result CSVs.

| Class code | Folder name | Class code | Folder name |
| --- | --- | --- | --- |
| 11 | Restaurants and accommodation | 1111231 | Pizza |
| 111 | Food and beverage | 1111237 | Hamburger |
| 1111 | Restaurants and cafés | 1112 | Canteens |
| 11111 | Full service | 11121 | School canteens |
| 1111130 | Soups | 1112108 | Toast |
| 1111131 | Hot meals | 1112113 | Simit |
| 1111132 | Kebabs | 1112120 | Tea |
| 1111133 | Pide | 112 | Accommodation |
| 1111135 | Sandwiches | 1120 | Accommodation |
| 1111144 | Desserts | 11201 | Hotels |
| 1111148 | Breakfast | 1120101 | Hotel |
| 1111152 | Hot beverages | 11203 | Dormitories |
| 1111153 | Cold beverages | 1120301 | Private dormitory |
| 1111155 | Ayran | 1120398 | Public dormitory |
| 1111156 | Alcoholic beverages | | |
| 11112 | Limited service | | |
| 1111207 | Çiğ köfte | | |

The scraper configuration (`Code/scraper_common/hierarchy.py`, `FOLDER_NAMES`) holds this table. Keep classification codes and the official names in the category mapping and scraper configuration for reliable identification and reporting; do not include codes in folder names. Replace filesystem-invalid characters only when necessary, using the same rule under both roots. If the same category name appears at consecutive hierarchy levels, retain both folders: they represent distinct classes.

For example, the matching directories for soups are:

| Purpose | Path |
| --- | --- |
| Scraping code | `Code/Restaurants and accommodation/Food and beverage/Restaurants and cafés/Full service/Soups/` |
| Result CSVs | `Data/Restaurants and accommodation/Food and beverage/Restaurants and cafés/Full service/Soups/` |

The matching directories for hotel accommodation are:

| Purpose | Path |
| --- | --- |
| Scraping code | `Code/Restaurants and accommodation/Accommodation/Accommodation/Hotels/Hotel/` |
| Result CSVs | `Data/Restaurants and accommodation/Accommodation/Accommodation/Hotels/Hotel/` |

Apply the same rule to every target. Shared code and runner files may live directly inside `Code`; they do not need empty counterparts in `Data`. The two scraper implementations may share utilities while retaining separate restaurant and accommodation collection logic.

## Result CSV format

Every result CSV must contain **exactly these four headers, in this order**, with no additional columns:

```csv
product_name,price,category_number,sub_category_number
```

| Column | Required value |
| --- | --- |
| `product_name` | Specific product or accommodation offer being priced. Include provider and relevant distinguishing details when needed to identify the offer. |
| `price` | Collected price as a numeric value, using a decimal point and no currency symbols or thousands separators. |
| `category_number` | The general category number, taken from the `category_number` column of `CPI_category_11.csv`: `11`. |
| `sub_category_number` | The terminal category's `sub_category_number` from `CPI_category_11.csv`. |

For example, soup records use `11` as `category_number` and `1111130` as `sub_category_number`.

Correct classification is essential. Assign category fields from the target's classification mapping, rather than relying only on product-name keywords. A product must fit both its product type and its service setting. Do not silently assign an ambiguous record to a category.

Use comma-delimited UTF-8 CSVs. Quote fields containing commas, quotes, or line breaks using standard CSV escaping. Preserve accents and Turkish characters.

Because the output has no currency or unit columns, each dataset must use a documented, consistent currency and pricing basis. Source selection must establish those conventions before collection. For accommodation, distinguish nightly and monthly fees, occupancy, and relevant stay dates in the offer description and scraper configuration; do not mix incompatible prices without an explicit normalization rule.

## Result filenames

Use this exact pattern for each terminal category's result file:

```text
<class-name>-<date>.csv
```

- `class-name` is the terminal category's short folder name (see *Folder organization*).
- `date` is the date of the scraping run in **`%y-%m-%d`** format, with dashes between year, month and day.
- Determine the date using the **Europe/Istanbul** timezone. Capture one run date at the start so all files from the same run use the same date.
- Replace filesystem-invalid characters only if necessary, using one consistent rule.

For a run on **16 October 2026**, examples are:

```text
Data/Restaurants and accommodation/Food and beverage/Restaurants and cafés/Full service/Soups/Soups-26-10-16.csv
Data/Restaurants and accommodation/Accommodation/Accommodation/Hotels/Hotel/Hotel-26-10-16.csv
```

Do not hard-code `26-10-16`; calculate the date for each run.

## Run-all behavior

Provide one public **`run_all()`** entry point inside `Code` that is sufficient to run the entire project. It must:

1. Load and validate the category hierarchy and resolve all terminal categories.
2. Capture the run date and create the matching output directories.
3. Run the restaurant scraper for all 17 restaurant/food-service targets.
4. Run the accommodation scraper for all 3 accommodation targets.
5. Validate the four-column output schema and category assignments.
6. Save one result CSV per successfully processed terminal category using the required directory and filename rules.
7. Report successes, empty results, and failures by category code and name.

If one category fails, continue processing the remaining categories and report the failure clearly. Do not fabricate prices or treat a failed scrape as a successful empty result. A category whose sources were not all read completely (a source stopped, a city search or fee page failed) also counts as failed: a partial sample is not saved. A successful scrape with no matching products may produce a header-only CSV and must be reported as empty.

For repeated runs on the same date, the proposed default is to replace that date's file only after a successful, validated scrape. Preserve existing results when the replacement scrape fails. Files from earlier dates remain available.

## Decisions to settle before scraper implementation

The project structure and output contract are defined above. The following collection details are still unspecified:

- Target websites and the geographic scope of collection.
- Currency and price basis, including portions, taxes, service charges, and discounts where relevant.
- Accommodation search dates, occupancy, room or dormitory type, and nightly versus monthly pricing.
- Implementation language and runtime.

Document these choices with the scraper configuration inside `Code`. They must not add columns to the result CSVs.

## Acceptance criteria

- Both scrapers are runnable through one `run_all()` entry point.
- All 20 terminal categories are attempted, with explicit reporting for failures or empty results.
- `Code` and `Data` mirror the complete category-folder hierarchy, using short category names rather than numeric codes for every category folder.
- Only terminal categories produce result CSVs.
- Every output has exactly `product_name,price,category_number,sub_category_number` in that order.
- Every row has category number `11` and the correct terminal subcategory number.
- Every result filename follows `<class-name>-<yy-mm-dd>.csv` using the run date.

Classification source: `CPI methodological notes.pdf`, printed page 52 (PDF page 13), category 11.
