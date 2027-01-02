# InflationResearchStudy

> 🤖 **If you are a coding agent (Claude, Codex, Cursor, or any LLM-based agent): read `AGENTS.md` first** — it contains the rules set by the repo admins. If you don't abide its rules your files will be deleted automatically.

A web-based price index for Türkiye. Every day the project collects prices from Turkish online retailers and rental listings, stores them as dated CSV files, and turns them into inflation figures weighted by TÜİK's consumer price basket. The aim is an independent, high-frequency view of inflation and the cost of living that can be compared with the official numbers.

The research project started in February 2026 and is ongoing, with prices collected daily. Its methodology and findings are published in the IEEE conference paper:
- 📄 **Paper:** [*A CPI-Weighted Web-Based Price Index for Monitoring Inflation and Cost of Living in Türkiye*](asyu2026/cpi_weighted_inflation.pdf) (ASYU 2026)
- 📊 **Presentation:** [Conference Presentation Slides](asyu2026/A_CPI_Weighted_Web_Based_Price_Index_Presentation.pdf)
- 💹 **Live Daily Inflation & Audit Dashboard:** [**View Daily (1d), Weekly (7d) & Monthly (30d) Inflation + Scraping Audit →**](InflationItems/Logs/Audit/README.md) ([`daily_inflation_summary.csv`](InflationItems/Logs/Audit/daily_inflation_summary.csv))

<!-- MONTHLY_INFLATION_START -->
## Monthly Inflation (TÜİK-Weighted CPI — Normal vs. Chained)

> Updated automatically on the 1st of every month via [`.github/workflows/monthly_inflation.yml`](.github/workflows/monthly_inflation.yml) | CSV: [`turkey_cpi_monthly.csv`](Inflations/Datas/Final_Reports/turkey_cpi_monthly.csv) | Methodology: [Normal vs. Chained Monthly Inflation](#normal-monthly-average-vs-chained-monthly-inflation)

| Month | Status | Normal MoM % | Chained MoM % | Normal Ex-Rent % | Chained Ex-Rent % | Normal Index (`2026-02=100`) | Chained Index (`2026-02=100`) | Coverage % | Matched Products | Days |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `2027-01` | provisional | **+1.39%** | **+0.93%** | +1.36% | +1.24% | 109.48 | 146.07 | 93.8% | 771,189 | 2 |
| `2026-12` | provisional | **+0.72%** | **+1.49%** | +0.75% | +1.19% | 107.98 | 144.73 | 100.0% | 712,795 | 31 |
| `2026-11` | final | **+0.96%** | **+3.14%** | +0.50% | +0.31% | 107.21 | 142.61 | 94.6% | 678,820 | 30 |
| `2026-10` | final | **+1.22%** | **+15.93%** | +1.33% | +1.43% | 106.19 | 138.27 | 60.2% | 239,475 | 31 |
| `2026-09` | final | **+0.25%** | **+4.05%** | +0.19% | +4.49% | 104.91 | 119.26 | 59.2% | 191,923 | 30 |
| `2026-08` | final | **-0.34%** | **+2.85%** | -0.34% | +2.85% | 104.65 | 114.62 | 41.2% | 40,363 | 31 |
| `2026-07` | final | **-0.66%** | **-2.88%** | -0.66% | -2.88% | 105.01 | 111.44 | 41.6% | 43,455 | 31 |
| `2026-06` | final | **+1.42%** | **+0.49%** | +1.58% | +0.69% | 105.71 | 114.75 | 59.1% | 102,506 | 30 |
| `2026-05` | final | **+0.80%** | **+4.17%** | +0.93% | +0.82% | 104.23 | 114.18 | 55.2% | 296,956 | 31 |
| `2026-04` | final | **+1.97%** | **+4.80%** | +2.33% | +2.60% | 103.40 | 109.61 | 54.9% | 188,246 | 30 |
| `2026-03` | final | **+1.41%** | **+4.59%** | +1.41% | +1.95% | 101.41 | 104.59 | 35.5% | 65,792 | 31 |
| `2026-02` | final | **–** | **–** | – | – | 100.00 | 100.00 | –% | – | 28 |

### Category Breakdown (`2026-12`) — Normal vs. Chained Inflation

> Full COICOP subclass breakdown CSV: [`turkey_cpi_monthly_2026-12.csv`](Inflations/Datas/Final_Reports/turkey_cpi_monthly_2026-12.csv)

| Code | Category | Weight | Normal MoM % | Chained MoM % |
| :---: | :--- | :---: | :---: | :---: |
| `01` | Food and non-alcoholic beverages | `24.44%` | **+2.21%** | **+2.47%** |
| `02` | Alcoholic beverages, tobacco | `2.75%` | **+1.35%** | **+2.83%** |
| `03` | Clothing and footwear | `7.90%` | **-1.72%** | **-3.46%** |
| `04` | Housing, water, electricity, gas and other fuels | `11.40%` | **-0.36%** | **+3.96%** |
| `05` | Furnishings, household equipment and routine household maintenance | `7.92%` | **+0.88%** | **+2.47%** |
| `06` | Health | `2.79%` | **+0.37%** | **+0.26%** |
| `07` | Transport | `16.62%` | **+0.44%** | **+1.69%** |
| `08` | Information and communication | `3.10%` | **+1.14%** | **+2.59%** |
| `09` | Recreation, sport and culture | `4.34%` | **+0.25%** | **+0.42%** |
| `10` | Education services | `2.02%` | **+0.00%** | **+0.00%** |
| `11` | Restaurants and accommodation services | `11.13%` | **+0.74%** | **+0.12%** |
| `12` | Insurance and financial services | `1.07%` | **+0.51%** | **+0.36%** |
| `13` | Personal care, social protection and miscellaneous goods and services | `4.49%` | **+0.71%** | **+0.49%** |
| **Total** | **Monthly Headline Inflation (Full CPI, incl. Rent)** | **`100.00%`** | **+0.72%** | **+1.49%** |
| **Ex-Rent** | **Monthly Inflation (Products Only, excl. Rent)** | — | **+0.75%** | **+1.19%** |
<!-- MONTHLY_INFLATION_END -->

## What is collected

Scrapers cover about 110 retailers and service providers in 13 categories, plus rental listings for 46 city groups. Each category maps to a TÜİK COICOP 2026 group, which decides its weight in the index.

| Category folder | What it covers | COICOP group | In the index |
|---|---|---|---|
| `01_Food` | Supermarkets (food and groceries) | 01 Food and non-alcoholic beverages | Yes |
| `02_Alcohol_Tobacco` | Alcohol and tobacco products | 02 Alcoholic beverages and tobacco | Yes |
| `03_Clothing` | Clothing and footwear chains | 03 Clothing and footwear | Yes |
| `04_Housing` | Rental listings by city & household utilities/fuels | 04 Housing, water, electricity, gas and other fuels | Yes |
| `05_Furnishings` | Furniture, home textiles, hardware and appliances | 05 Furnishings and household equipment | Yes |
| `06_Health` | Doctor, dentist, diagnostics, physical therapy, medicine and glasses | 06 Health | Yes, monthly |
| `07_Transport` | Taxi, minibus, train, ferry, boat fares, fuel & vehicle prices | 07 Transport | Yes |
| `08_Communication` | Electronics, telecom tariffs and technology retailers | 08 Information and communication | Yes |
| `09_Recreation` | Books, stationery, sports, events and recreation | 09 Recreation, sport and culture | Yes |
| `10_Education` | Private schools and educational services | 10 Education services | Yes |
| `11_Restaurants` | Hotels, dormitories, canteens and restaurant dining | 11 Restaurants and accommodation | Yes |
| `12_Insurance` | Insurance and financial services | 12 Insurance and financial services | Yes |
| `13_Personal_Care` | Cosmetics, salons, jewelry, watches, daycare, legal, notary, inspection | 13 Personal care, social protection, misc | Yes |

Groups are structured according to the official TÜİK COICOP-13 standard. Weighted figures are re-normalised over the groups present on each run.

## Repository layout

```
asyu2026/
  A_CPI_Weighted_Web_Based_Price_Index_Paper.pdf        conference paper (ASYU 2026)
  A_CPI_Weighted_Web_Based_Price_Index_Presentation.pdf presentation slides
InflationItems/
  Codes/<Category>/<Store>/    scraper code, one folder per store
  Datas/<Category>/<Store>/    daily price files, one CSV per store and day
Inflations/
  Codes/turkey_inflation.py    the country-wide index (see below)
  Codes/turkey_inflation_methodology.md
  Codes/tuik_config.py         TÜİK basket weights and category mapping
  Codes/<Category>/<Store>/    store-level inflation scripts
  Codes/Hungerthresholds/      hunger threshold (food basket cost) module
  Codes/product-to-ctagory/    product to TÜİK category mapping
  Datas/<Category>/<Store>/    store-level inflation outputs
  Datas/Final_Reports/         country-wide reports
```

Some categories also keep a daily server script at the repository root, for example `run_cosmetics.sh`.

## How the index is calculated

`Inflations/Codes/turkey_inflation.py` reads the raw CSV files of every category directly. For a target date it loads each store's file for that day and for the comparison dates (15 and 30 days earlier by default), matches products within each store by their normalised name, and computes:

| Metric | Meaning |
|---|---|
| Basic inflation | Change in the summed basket price (Dutot) |
| Average inflation | Mean of product-level changes (Carli) |
| Median inflation | Median product change; usually 0% because most prices do not change in a month |
| Median inflation (nonzero) | Median change among products whose price changed |
| Increased / decreased / unchanged | Share of matched products in each group |
| TÜİK weighted (products) | Category changes weighted by the COICOP 2026 basket |
| TÜİK weighted (full) | The same with rent (group 04) added from the housing data |
| TÜİK CPI (`tuik_cpi*`) | TÜİK's own method on the full 2026 weight tree: Jevons per 7-digit item, then the 174 subclass weights up to the headline |

### Normal (Monthly-Average) vs. Chained Monthly Inflation

`python turkey_inflation.py --monthly` computes and publishes two complementary TÜİK-weighted monthly CPI series side by side in [`turkey_cpi_monthly.csv`](Inflations/Datas/Final_Reports/turkey_cpi_monthly.csv) and in the tables above (updated automatically on the 1st of every month via [`.github/workflows/monthly_inflation.yml`](.github/workflows/monthly_inflation.yml), using weights from TÜİK's *CPI methodological notes*, Appendix 1):

1. **Normal Monthly CPI (`Normal MoM %` — TÜİK Monthly-Average Method):**
   For every `(store, product)` pair (and city-level rental series), daily prices are first averaged across all scraped days of month $M$ and month $M-1$. Matched products between the two monthly averages are aggregated with `_tuik_cpi` (Jevons geometric mean within 7-digit COICOP items, then Laspeyres-weighted across the 174 published 5-digit subclasses up to the 13 main divisions and headline). Monthly percentage changes are linked into **`Normal Index`** (`2026-02 = 100`), from which YoY and YTD rates are derived. Averaging across every day of the month smooths out single-day scraping noise, weekend discounts, and temporary listing spikes, matching official statistical agency practice (TÜİK and Eurostat HICP).

2. **Chained Monthly CPI (`Chained MoM %` — Daily-Chained Method):**
   Instead of averaging prices across the month first, products are matched between consecutive scraped days $(t-1, t)$. Starting from the last available day of month $M-1$ as base ($100.0$), each day's TÜİK-weighted CPI percentage change $r_t$ is compounded multiplicatively day by day through the end of month $M$:
   $$\text{Chained MoM \%} = \left[\prod_{t=1}^{D} \left(1 + \frac{r_t}{100}\right) - 1\right] \times 100$$
   Monthly chained changes are likewise linked across months into **`Chained Index`** (`2026-02 = 100`). Daily and rolling (`1d`, `7d`, `30d`, and month-to-date) chained series are also tracked live in [`InflationItems/Logs/Audit/README.md`](InflationItems/Logs/Audit/README.md).

3. **Why Both Are Reported Side by Side:**
   - **Assortment turnover:** Chained inflation only requires an item to appear on two consecutive days rather than across two separate calendar months, immediately capturing newly introduced products, seasonal clothing/produce, and fast-moving online catalogues.
   - **End-of-month vs. monthly-average timing:** `Normal MoM %` compares the *average price level* of month $M$ against month $M-1$, whereas `Chained MoM %` measures cumulative day-to-day movement from the *final day* of month $M-1$ to the *final day* of month $M$. As a result, chained inflation reacts immediately to late-month price adjustments, but is more sensitive to single-day end-of-month outliers, listing composition shifts (e.g., daily rental listings in group `04`), and promotional bounce effects (*chain drift*). Comparing `Ex-Rent` alongside `Full CPI` isolates product-level dynamics from housing listing volatility.

Price changes larger than 80% within one interval are treated as scraping errors and left out. The same product seen in several stores or categories is averaged so it counts once. Results go to `Inflations/Datas/Final_Reports/`. The full method, with the deduplication steps and known limitations, is in `Inflations/Codes/turkey_inflation_methodology.md`.

```bash
cd Inflations/Codes
python turkey_inflation.py                                       # today, 15- and 30-day intervals
python turkey_inflation.py --date 2026-05-01                     # a specific date
python turkey_inflation.py --date 2026-05-01 --compare 2026-04-01
```

The hunger threshold module in `Inflations/Codes/Hungerthresholds/` prices a fixed monthly food basket of 16 items across 13 online supermarkets; its method is in `hunger_threshold_methodology.md`.

## Running a scraper

```bash
pip install -r requirements.txt
python "InflationItems/Codes/<Category>/<Store>/<scraper>.py"
```

Most scrapers use plain HTTP (`requests`, `aiohttp`, `curl_cffi`); some still need a browser through Selenium or Playwright, so Chrome (and `playwright install` for Playwright) must be available. A scraper writes its CSV into the matching `InflationItems/Datas/<Category>/<Store>/` folder. Several categories are scraped every night on team servers and pushed here; check with the category owner before running a whole category yourself.

## Data rules

Everyone works with everyone else's data, so every file has to look the same:

1. Save prices as CSV, comma separated, one file per store and day inside `InflationItems/Datas/<Category>/<Store>/`.
2. Put the date in the file name as `YYYY-MM-DD`, for example `karaca_2026-10-06.csv`. The index script finds files by this pattern and skips other date formats such as `2026_10_06` or `06.10.2026`.
3. The header must contain a `product_name` and a `price` column (`Product Name`, `isim`, `Product Cost` and `fiyat` are also accepted). Files without them are not read.
4. Pull regularly, and always before you push, so you build on your teammates' latest code and data.

## Team

Each category has a responsible member, who maintains its scrapers and data, and a controller, who checks the data. The full history of contributions is in the commit log.

## Citation

If you use this dataset, methodology, or code in your research, please cite our ASYU 2026 conference paper:

```bibtex
@inproceedings{gunes2026cpi,
  title={A CPI-Weighted Web-Based Price Index for Monitoring Inflation and Cost of Living in T{\"u}rkiye},
  author={G{\"u}ne{\c{s}}, Uraz Ka{\u{g}}an and Demirta{\c{s}}, Onur Kaan and Y{\i}ld{\i}r{\i}m, Efe and {\c{C}}ilda{\c{s}}, Ata Hakan and Masak, Batu Koray and {\"O}nl{\"u}k{\"u}{\c{s}}, Batu and Er, Arhan and G{\"u}len, Doruk and {\c{C}}etin, Can Kenan and G{\"u}ng{\"o}r, Eren and Pehlivan, Batuhan Burak and Tural, Elif Sude and Kolmogorova, Aleksandra and {\"O}renli, Sinem and U{\u{g}}ra{\c{s}}kan, Dilara and Y{\i}ld{\i}z, Olcay Taner},
  booktitle={2026 Innovations in Intelligent Systems and Applications Conference (ASYU)},
  year={2026},
  publisher={IEEE}
}
```

