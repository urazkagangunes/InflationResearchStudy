# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-07` | **Updated At:** `2026-12-07 04:45:31` | **Overall Success:** `0/328` (**0.0%**) | **Total Items Collected:** `0`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-07) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-07`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.00%** today (`1d`), **+0.01%** this week (`7d`), **+0.34%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.42` (base `2026-11-24=100`) | **Cumulative:** `+0.42%` | **Month-to-Date (`2026-12`):** `+0.35%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-06` | Weekly (7d)<br>`vs 2026-11-30` | Monthly (30d)<br>`vs 2026-11-07` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.00%** | **+0.01%** | **+0.34%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.00% | +0.01% | +0.34% |
| **Simple Average** *(Carli — equal product weight)* | +0.00% | +0.00% | +0.15% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.00% | -0.00% | +0.35% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.00%** | **+0.35%** | N/A |
| **Matched Products** *(same item on both dates)* | 23,230 | 23,225 | 23,045 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 2.8% | 2.8% | 2.8% |
| **Subcategory Coverage** *(COICOP subcategories)* | 19/428 (4.4%) | 19/428 (4.4%) | 19/428 (4.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 0.0% Up · 🔻 0.0% Down · ➖ 100.0% Same | 🔺 0.1% Up · 🔻 0.7% Down · ➖ 99.1% Same | 🔺 2.0% Up · 🔻 0.7% Down · ➖ 97.3% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 0/24 | N/A<br><sub>0.0% wt · 0/130 subcats</sub> | N/A<br><sub>0.0% wt · 0/130 subcats</sub> | N/A<br><sub>0.0% wt · 0/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 0/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 0/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.34%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 0/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/30 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 0/9 | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 0 / 32 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 0 / 20 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 0 / 36 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 30 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 0 / 31 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 0 / 9 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details><summary><b>📂 01_Food — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,612) | ✅ (8,611) | ✅ (8,642) | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) | ❌ MISSING |
| `Arden` | ✅ (3,353) | ✅ (3,356) | ✅ (3,356) | ✅ (3,359) | ✅ (3,364) | ✅ (3,564) | ❌ MISSING |
| `Basdas` | ✅ (2,771) | ✅ (2,779) | ✅ (2,781) | ✅ (2,764) | ✅ (2,764) | ✅ (2,764) | ❌ MISSING |
| `Baskent` | ✅ (93) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ❌ MISSING |
| `BizimMarket` | ✅ (1,484) | ✅ (1,477) | ✅ (1,485) | ✅ (1,541) | ✅ (1,539) | ✅ (1,582) | ❌ MISSING |
| `Cagri` | ✅ (7,010) | ✅ (7,004) | ✅ (6,996) | ✅ (7,022) | ✅ (7,033) | ✅ (7,028) | ❌ MISSING |
| `CarrefourSA` | ✅ (4,502) | ✅ (4,597) | ✅ (4,558) | ✅ (4,689) | ✅ (4,779) | ✅ (4,805) | ❌ MISSING |
| `Getir` | ✅ (6,160) | ✅ (6,175) | ✅ (6,199) | ✅ (6,203) | ✅ (6,280) | ❌ MISSING | ❌ MISSING |
| `Gurmar` | ❌ MISSING | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ❌ MISSING |
| `Hakmar` | ✅ (1,140) | ✅ (1,140) | ✅ (1,142) | ✅ (1,142) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (5,156) | ✅ (5,063) | ✅ (4,995) | ✅ (4,917) | ✅ (4,876) | ✅ (4,850) | ❌ MISSING |
| `HappyCenter` | ✅ (5,924) | ✅ (5,945) | ✅ (5,945) | ✅ (5,945) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,440) | ✅ (2,700) | ✅ (2,699) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kale` | ✅ (3,000) | ✅ (3,046) | ✅ (3,037) | ✅ (3,036) | ✅ (3,308) | ✅ (3,295) | ❌ MISSING |
| `Kim` | ✅ (2,220) | ✅ (2,174) | ✅ (2,185) | ✅ (2,194) | ✅ (2,193) | ✅ (2,169) | ❌ MISSING |
| `Macrocenter` | ✅ (7,978) | ✅ (7,897) | ✅ (7,637) | ✅ (7,437) | ✅ (7,823) | ✅ (8,287) | ❌ MISSING |
| `Marketzade` | ✅ (2,735) | ✅ (2,733) | ✅ (2,765) | ✅ (2,765) | ✅ (2,785) | ✅ (2,785) | ❌ MISSING |
| `Migros` | ✅ (7,653) | ✅ (7,653) | ✅ (7,666) | ✅ (7,624) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,496) | ✅ (5,527) | ✅ (5,461) | ✅ (5,481) | ✅ (5,515) | ✅ (5,540) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (10,860) | ✅ (11,371) | ✅ (11,379) | ✅ (11,169) | ❌ MISSING | ❌ MISSING |
| `Sariyer` | ✅ (6,259) | ✅ (6,290) | ✅ (6,369) | ✅ (6,352) | ✅ (6,286) | ✅ (6,271) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (87) | ✅ (87) | ✅ (87) | ❌ MISSING |
| `sehzade` | ✅ (9,276) | ✅ (9,189) | ✅ (9,178) | ✅ (9,164) | ✅ (9,146) | ✅ (7,999) | ❌ MISSING |
| `sok_market` | ✅ (1,701) | ✅ (1,692) | ✅ (1,691) | ✅ (1,690) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ✅ (505) | ✅ (504) | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (576) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ✅ (79) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TekelList` | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,250) | ✅ (3,292) | ✅ (3,334) | ✅ (3,359) | ✅ (3,383) | ❌ MISSING | ❌ MISSING |
| `Avva` | ✅ (1,573) | ✅ (1,600) | ✅ (1,604) | ✅ (1,592) | ✅ (1,575) | ❌ MISSING | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,355) | ✅ (5,412) | ✅ (5,434) | ✅ (4,824) | ✅ (5,603) | ❌ MISSING | ❌ MISSING |
| `Civil` | ✅ (10,357) | ✅ (10,341) | ✅ (10,370) | ✅ (10,413) | ✅ (10,387) | ❌ MISSING | ❌ MISSING |
| `Colins` | ✅ (5,586) | ✅ (5,586) | ✅ (5,586) | ✅ (5,563) | ✅ (5,754) | ❌ MISSING | ❌ MISSING |
| `Defacto` | ✅ (7,745) | ✅ (8,592) | ✅ (8,111) | ✅ (8,116) | ✅ (8,390) | ❌ MISSING | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `H&M` | ✅ (17,953) | ✅ (18,101) | ✅ (18,311) | ✅ (18,420) | ✅ (18,534) | ❌ MISSING | ❌ MISSING |
| `Koton` | ✅ (24,199) | ✅ (26,761) | ✅ (27,166) | ✅ (27,406) | ✅ (27,610) | ❌ MISSING | ❌ MISSING |
| `LCWaikiki` | ✅ (18,250) | ✅ (18,370) | ✅ (18,413) | ✅ (18,375) | ✅ (18,394) | ❌ MISSING | ❌ MISSING |
| `Loft` | ✅ (4,832) | ✅ (4,834) | ✅ (4,834) | ✅ (4,831) | ✅ (4,827) | ❌ MISSING | ❌ MISSING |
| `Lufian` | ✅ (2,688) | ✅ (2,723) | ✅ (2,725) | ✅ (2,731) | ✅ (2,772) | ❌ MISSING | ❌ MISSING |
| `Mudo` | ✅ (1,988) | ✅ (1,745) | ✅ (2,045) | ✅ (1,750) | ✅ (2,038) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (6,446) | ✅ (6,537) | ✅ (6,554) | ✅ (6,586) | ❌ MISSING | ❌ MISSING |
| `PullandBear` | ✅ (2,233) | ✅ (2,288) | ✅ (2,355) | ✅ (2,368) | ✅ (2,575) | ❌ MISSING | ❌ MISSING |
| `Stradivarius` | ✅ (4,127) | ✅ (3,782) | ✅ (4,122) | ✅ (3,440) | ✅ (3,852) | ❌ MISSING | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Vakko` | ✅ (7,137) | ✅ (7,132) | ✅ (7,109) | ✅ (7,262) | ✅ (7,294) | ❌ MISSING | ❌ MISSING |
| `Zara` | ✅ (7,084) | ✅ (6,986) | ✅ (7,159) | ✅ (7,141) | ✅ (7,203) | ❌ MISSING | ❌ MISSING |
| `adL` | ✅ (2,670) | ✅ (2,679) | ✅ (2,724) | ✅ (2,796) | ✅ (2,799) | ❌ MISSING | ❌ MISSING |
| `addax` | ✅ (1,637) | ✅ (1,635) | ✅ (1,666) | ✅ (1,682) | ✅ (1,636) | ❌ MISSING | ❌ MISSING |
| `beymenclub` | ✅ (1,863) | ✅ (1,867) | ✅ (1,868) | ✅ (1,873) | ✅ (1,876) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EPDK` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ✅ (51,129) | ✅ (50,552) | ✅ (51,107) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ISKI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IZSU` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunal` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tetik` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (0/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,539) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,387) | ✅ (31,759) | ✅ (31,285) | ❌ MISSING | ✅ (31,398) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,342) | ✅ (1,333) | ✅ (1,332) | ✅ (1,332) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,070) | ✅ (1,074) | ✅ (1,073) | ✅ (1,074) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (243) | ✅ (243) | ✅ (248) | ✅ (245) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (5,701) | ✅ (5,728) | ✅ (5,760) | ❌ MISSING | ✅ (3,409) | ✅ (6,227) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,346) | ✅ (2,348) | ✅ (2,309) | ✅ (2,311) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,068) | ✅ (19,069) | ✅ (19,068) | ✅ (19,054) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,170) | ✅ (5,171) | ✅ (5,171) | ✅ (5,170) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,670) | ✅ (1,677) | ✅ (1,677) | ✅ (1,683) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (676) | ✅ (674) | ✅ (674) | ✅ (673) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,352) | ✅ (8,350) | ✅ (8,353) | ✅ (8,343) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (893) | ✅ (900) | ✅ (900) | ✅ (900) | ✅ (903) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,446) | ✅ (1,434) | ✅ (1,445) | ✅ (1,450) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (1,078) | ✅ (1,093) | ✅ (1,093) | ✅ (1,121) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,374) | ✅ (4,649) | ✅ (4,906) | ✅ (4,755) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (19,872) | ✅ (19,853) | ✅ (19,853) | ✅ (19,854) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (19,754) | ✅ (19,687) | ✅ (19,695) | ✅ (19,968) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,806) | ✅ (2,019) | ✅ (2,092) | ✅ (2,070) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,321) | ✅ (3,525) | ✅ (3,984) | ✅ (3,903) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (489) | ✅ (482) | ✅ (486) | ✅ (493) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (500) | ✅ (529) | ✅ (525) | ✅ (520) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (306) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (28,497) | ✅ (28,780) | ✅ (29,684) | ✅ (27,073) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,428) | ✅ (3,423) | ✅ (3,434) | ✅ (3,429) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (36,093) | ✅ (37,110) | ✅ (37,119) | ✅ (36,522) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 06_Health — 7-Day CSV Matrix (0/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ✅ (565) | ✅ (566) | ✅ (568) | ✅ (568) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (136) | ✅ (136) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ✅ (661) | ✅ (661) | ✅ (662) | ✅ (662) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (155) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 07_Transport — 7-Day CSV Matrix (0/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,925) | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ✅ (246) | ✅ (246) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (22,949) | ✅ (22,698) | ✅ (22,697) | ✅ (23,133) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (42) | ✅ (57) | ✅ (50) | ❌ MISSING | ✅ (49) | ✅ (55) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (11) | ✅ (12) | ✅ (6) | ❌ MISSING | ✅ (5) | ✅ (14) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (32) | ✅ (64) | ✅ (64) | ❌ MISSING | ✅ (64) | ✅ (64) | ❌ MISSING |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (50) | ✅ (50) | ❌ MISSING | ✅ (50) | ✅ (47) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (90) | ✅ (95) | ❌ MISSING | ✅ (94) | ✅ (94) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ✅ (24) | ✅ (24) | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Apple` | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Beymen` | ✅ (11,788) | ✅ (11,707) | ✅ (11,822) | ✅ (11,944) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (1,553) | ✅ (1,592) | ✅ (1,584) | ✅ (1,638) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GAIN` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ✅ (15) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ✅ (4,470) | ✅ (4,470) | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Huawei` | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (580) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MUBI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milleni` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Netflix` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (8,633) | ✅ (7,990) | ✅ (8,007) | ✅ (8,293) | ❌ MISSING | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,277) | ✅ (1,291) | ✅ (1,291) | ✅ (1,293) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Samsung` | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Spotify` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Superonline` | ✅ (140) | ✅ (140) | ✅ (140) | ✅ (141) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tabii` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ✅ (428) | ✅ (428) | ✅ (428) | ✅ (421) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (228) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (109) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ✅ (551) | ✅ (547) | ✅ (547) | ✅ (548) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Avansas` | ✅ (498) | ✅ (504) | ✅ (504) | ✅ (504) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ✅ (2,212) | ✅ (2,200) | ✅ (2,248) | ✅ (1,792) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (115,835) | ✅ (95,383) | ✅ (114,368) | ✅ (115,804) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ✅ (3,036) | ✅ (3,013) | ✅ (3,018) | ✅ (3,028) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ✅ (1,689) | ✅ (1,724) | ✅ (1,686) | ✅ (1,692) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ✅ (269) | ✅ (253) | ✅ (263) | ✅ (265) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ❌ MISSING | ❌ MISSING |
| `Grupanya` | ✅ (57) | ✅ (58) | ✅ (60) | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ✅ (977) | ✅ (984) | ✅ (965) | ✅ (942) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IVHO` | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jolly` | ✅ (574) | ✅ (542) | ✅ (536) | ✅ (542) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KidZania` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MACFit` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ✅ (59) | ✅ (58) | ✅ (58) | ✅ (58) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Nezih` | ✅ (12,094) | ✅ (12,087) | ✅ (12,064) | ✅ (48) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (29,272) | ✅ (27,786) | ✅ (27,805) | ✅ (28,230) | ❌ MISSING | ❌ MISSING |
| `Petchef` | ✅ (349) | ✅ (349) | ✅ (349) | ✅ (350) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ✅ (8,893) | ✅ (8,845) | ✅ (8,850) | ✅ (8,856) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ✅ (2,921) | ✅ (2,886) | ✅ (2,955) | ✅ (2,942) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SPX` | ✅ (1,379) | ✅ (1,383) | ✅ (1,489) | ✅ (1,500) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Sportive` | ✅ (1,354) | ✅ (1,204) | ✅ (1,227) | ✅ (1,228) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ✅ (222) | ✅ (222) | ✅ (222) | ✅ (222) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ✅ (10,076) | ✅ (10,056) | ✅ (10,056) | ✅ (10,060) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VetArt` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,681) | ✅ (4,681) | ✅ (4,681) | ✅ (4,681) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ❌ MISSING | ❌ MISSING |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ❌ MISSING | ❌ MISSING |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `Primary_Education` | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING | ❌ MISSING |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ❌ MISSING | ❌ MISSING |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ❌ MISSING | ❌ MISSING |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (191) | ✅ (161) | ✅ (155) | ❌ MISSING | ✅ (154) | ✅ (153) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (476) | ✅ (473) | ✅ (475) | ❌ MISSING | ✅ (480) | ✅ (482) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (140) | ✅ (130) | ✅ (121) | ❌ MISSING | ✅ (137) | ✅ (133) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (30) | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (23) | ✅ (22) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (15) | ✅ (14) | ✅ (13) | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (72) | ✅ (53) | ✅ (53) | ❌ MISSING | ✅ (54) | ✅ (55) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (492) | ✅ (489) | ✅ (492) | ❌ MISSING | ✅ (494) | ✅ (491) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (439) | ✅ (411) | ✅ (429) | ❌ MISSING | ✅ (436) | ✅ (436) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (45) | ✅ (38) | ✅ (36) | ❌ MISSING | ✅ (37) | ✅ (37) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (134) | ✅ (123) | ✅ (118) | ❌ MISSING | ✅ (118) | ✅ (117) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (100) | ✅ (101) | ✅ (101) | ❌ MISSING | ✅ (101) | ✅ (101) | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (58) | ✅ (59) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (52) | ✅ (52) | ❌ MISSING | ✅ (49) | ✅ (51) | ❌ MISSING |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (108) | ✅ (105) | ❌ MISSING | ✅ (101) | ✅ (100) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (89) | ✅ (89) | ❌ MISSING | ✅ (89) | ✅ (89) | ❌ MISSING |


</details>

<details><summary><b>📂 12_Insurance — 7-Day CSV Matrix (0/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (485) | ✅ (496) | ✅ (493) | ✅ (491) | ✅ (488) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,137) | ✅ (19,179) | ✅ (19,213) | ✅ (19,331) | ✅ (19,404) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,272) | ✅ (11,262) | ✅ (11,261) | ✅ (11,294) | ✅ (11,282) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,561) | ✅ (12,544) | ✅ (12,555) | ✅ (12,582) | ✅ (12,681) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,283) | ✅ (8,293) | ✅ (8,321) | ✅ (8,322) | ✅ (8,333) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (357) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,936) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (13,565) | ✅ (13,580) | ✅ (13,749) | ✅ (13,653) | ✅ (13,681) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,278) | ✅ (8,318) | ✅ (8,304) | ✅ (8,338) | ✅ (8,341) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (442) | ✅ (444) | ✅ (448) | ✅ (448) | ✅ (448) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (83) | ✅ (84) | ✅ (82) | ✅ (83) | ✅ (83) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (448) | ✅ (447) | ✅ (446) | ✅ (446) | ✅ (442) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,211) | ✅ (9,213) | ✅ (9,262) | ✅ (9,268) | ✅ (9,262) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ❌ MISSING | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (71) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (15,002) | ✅ (15,285) | ✅ (15,272) | ✅ (15,254) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (168) | ✅ (168) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (218) | ✅ (216) | ✅ (218) | ✅ (218) | ✅ (217) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (501) | ✅ (514) | ✅ (535) | ✅ (532) | ✅ (530) | ❌ MISSING | ❌ MISSING |
| `Services/AutoExpertise` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Services/DiyanetHac` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Services/Dynobil` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING |
| `Services/IstanbulBarosu` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Services/Legal` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Services/Mediation` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Services/Notary` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |
| `Services/NotaryRealEstate` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Services/NotaryVehicle` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING |
| `Services/Tuvturk` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Services/ValuablePapers` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |


</details>


---

<details><summary><b>⚠️ 4. Sources Missing Data Today (Click to expand)</b></summary>


| Category | Scraper / Store | Status |
| :--- | :--- | :---: |
| `01_Food` | `A101` | ❌ MISSING |
| `01_Food` | `Arden` | ❌ MISSING |
| `01_Food` | `Basdas` | ❌ MISSING |
| `01_Food` | `Baskent` | ❌ MISSING |
| `01_Food` | `BizimMarket` | ❌ MISSING |
| `01_Food` | `Cagri` | ❌ MISSING |
| `01_Food` | `CarrefourSA` | ❌ MISSING |
| `01_Food` | `Getir` | ❌ MISSING |
| `01_Food` | `Gurmar` | ❌ MISSING |
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `Hapeloglu` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Ideal` | ❌ MISSING |
| `01_Food` | `Kale` | ❌ MISSING |
| `01_Food` | `Kim` | ❌ MISSING |
| `01_Food` | `Macrocenter` | ❌ MISSING |
| `01_Food` | `Marketzade` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `Mopas` | ❌ MISSING |
| `01_Food` | `Pazarama` | ❌ MISSING |
| `01_Food` | `Sariyer` | ❌ MISSING |
| `01_Food` | `Tarım Kredi Kooperatif` | ❌ MISSING |
| `01_Food` | `sehzade` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `BirGun` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `Butikicki` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `IyiSarap` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `KarekodMetro` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `KarekodMigros` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `KarekodSigara` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `MilliGazete` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `RizeTakip` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `TekelList` | ❌ MISSING |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | ❌ MISSING |
| `03_Clothing` | `Altınyıldız` | ❌ MISSING |
| `03_Clothing` | `Avva` | ❌ MISSING |
| `03_Clothing` | `Bershka/ProductData` | ❌ MISSING |
| `03_Clothing` | `Civil` | ❌ MISSING |
| `03_Clothing` | `Colins` | ❌ MISSING |
| `03_Clothing` | `Defacto` | ❌ MISSING |
| `03_Clothing` | `DryCenter` | ❌ MISSING |
| `03_Clothing` | `DryCleanExpress` | ❌ MISSING |
| `03_Clothing` | `H&M` | ❌ MISSING |
| `03_Clothing` | `Koton` | ❌ MISSING |
| `03_Clothing` | `LCWaikiki` | ❌ MISSING |
| `03_Clothing` | `Loft` | ❌ MISSING |
| `03_Clothing` | `Lufian` | ❌ MISSING |
| `03_Clothing` | `Mudo` | ❌ MISSING |
| `03_Clothing` | `Pazarama` | ❌ MISSING |
| `03_Clothing` | `PullandBear` | ❌ MISSING |
| `03_Clothing` | `Stradivarius` | ❌ MISSING |
| `03_Clothing` | `Temiz` | ❌ MISSING |
| `03_Clothing` | `TerzilerOdasi` | ❌ MISSING |
| `03_Clothing` | `Vakko` | ❌ MISSING |
| `03_Clothing` | `Zara` | ❌ MISSING |
| `03_Clothing` | `adL` | ❌ MISSING |
| `03_Clothing` | `addax` | ❌ MISSING |
| `03_Clothing` | `beymenclub` | ❌ MISSING |
| `04_Housing` | `ASKI` | ❌ MISSING |
| `04_Housing` | `Armut` | ❌ MISSING |
| `04_Housing` | `Aygaz` | ❌ MISSING |
| `04_Housing` | `Baskentgaz` | ❌ MISSING |
| `04_Housing` | `EPDK` | ❌ MISSING |
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Hepsiemlak` | ❌ MISSING |
| `04_Housing` | `IGDAS` | ❌ MISSING |
| `04_Housing` | `ISKI` | ❌ MISSING |
| `04_Housing` | `IZSU` | ❌ MISSING |
| `04_Housing` | `Ipragaz` | ❌ MISSING |
| `04_Housing` | `Izmirgaz` | ❌ MISSING |
| `04_Housing` | `Komurdeposu` | ❌ MISSING |
| `04_Housing` | `Milangaz` | ❌ MISSING |
| `04_Housing` | `Mogaz` | ❌ MISSING |
| `04_Housing` | `Odunal` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `TKI` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `04_Housing` | `Ulusoy` | ❌ MISSING |
| `04_Housing` | `Yakgelsin` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Armut` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Bellona` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Chakra` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/EnglishHome` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Ikea` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Istikbal` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Karaca` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/LCW Home` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/MadameCoco` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/MediaMarkt` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/OnlineKombi` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Tchibo` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Vestel` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/Vivense` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/jysk` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `AduHastanesi` | ❌ MISSING |
| `06_Health` | `AntalyaDisKlinik` | ❌ MISSING |
| `06_Health` | `Armut` | ❌ MISSING |
| `06_Health` | `Baymedikal` | ❌ MISSING |
| `06_Health` | `Fizyoterapistimiz` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `06_Health` | `GozumOptik` | ❌ MISSING |
| `06_Health` | `IstanbulLaboratuvarlari` | ❌ MISSING |
| `06_Health` | `KSHFT` | ❌ MISSING |
| `06_Health` | `KasTipMerkezi` | ❌ MISSING |
| `06_Health` | `Kav_Ttb` | ❌ MISSING |
| `06_Health` | `LensMarket` | ❌ MISSING |
| `06_Health` | `LensOptik` | ❌ MISSING |
| `06_Health` | `LensOptikal` | ❌ MISSING |
| `06_Health` | `Lensci` | ❌ MISSING |
| `06_Health` | `Medikalcim` | ❌ MISSING |
| `06_Health` | `Poylin` | ❌ MISSING |
| `06_Health` | `Selcukecza` | ❌ MISSING |
| `06_Health` | `SgkKatilimPayi` | ❌ MISSING |
| `06_Health` | `ido_org` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/EGO` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/ESHOT` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/IETT` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/KGM` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/Opet` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/TUHIM` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/Trugo` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/ZES` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Boat` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Ferry` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Minibus` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Taxi` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Train` | ❌ MISSING |
| `07_Transport` | `Services/EnuygunWindyCar` | ❌ MISSING |
| `07_Transport` | `Services/EtasNakliyat` | ❌ MISSING |
| `07_Transport` | `Services/IKEA` | ❌ MISSING |
| `07_Transport` | `Services/IsikSurucu` | ❌ MISSING |
| `07_Transport` | `Services/TUVTURK` | ❌ MISSING |
| `07_Transport` | `Services/YurticiKargo` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Akakce` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Arabam` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Decathlon` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Euromaster` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Honda` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Hyundai` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Lastikcim` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Mondial` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Renault` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Toyota` | ❌ MISSING |
| `08_Communication` | `AmazonPrime` | ❌ MISSING |
| `08_Communication` | `Apple` | ❌ MISSING |
| `08_Communication` | `AppleTVPlus` | ❌ MISSING |
| `08_Communication` | `Beymen` | ❌ MISSING |
| `08_Communication` | `DR` | ❌ MISSING |
| `08_Communication` | `DisneyPlus` | ❌ MISSING |
| `08_Communication` | `GAIN` | ❌ MISSING |
| `08_Communication` | `GIBIRNet` | ❌ MISSING |
| `08_Communication` | `GSMIletisim` | ❌ MISSING |
| `08_Communication` | `HBOMax` | ❌ MISSING |
| `08_Communication` | `Huawei` | ❌ MISSING |
| `08_Communication` | `Kablonet` | ❌ MISSING |
| `08_Communication` | `MUBI` | ❌ MISSING |
| `08_Communication` | `Milleni` | ❌ MISSING |
| `08_Communication` | `NetGSM` | ❌ MISSING |
| `08_Communication` | `Netflix` | ❌ MISSING |
| `08_Communication` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `PozitifTeknoloji` | ❌ MISSING |
| `08_Communication` | `Samsung` | ❌ MISSING |
| `08_Communication` | `Spotify` | ❌ MISSING |
| `08_Communication` | `Superonline` | ❌ MISSING |
| `08_Communication` | `TVPlus` | ❌ MISSING |
| `08_Communication` | `Tabii` | ❌ MISSING |
| `08_Communication` | `Tivibu` | ❌ MISSING |
| `08_Communication` | `TurkNet` | ❌ MISSING |
| `08_Communication` | `TurkTelekom` | ❌ MISSING |
| `08_Communication` | `Turkcell` | ❌ MISSING |
| `08_Communication` | `Vodafone` | ❌ MISSING |
| `08_Communication` | `Xiaomi` | ❌ MISSING |
| `08_Communication` | `YouTubePremium` | ❌ MISSING |
| `09_Recreation` | `AnkaraVHO` | ❌ MISSING |
| `09_Recreation` | `ArnavutkoyBelediyesi` | ❌ MISSING |
| `09_Recreation` | `Avansas` | ❌ MISSING |
| `09_Recreation` | `Biletinial` | ❌ MISSING |
| `09_Recreation` | `DR` | ❌ MISSING |
| `09_Recreation` | `Decathlon` | ❌ MISSING |
| `09_Recreation` | `Diyanet` | ❌ MISSING |
| `09_Recreation` | `DugunBuketi` | ❌ MISSING |
| `09_Recreation` | `DugunCom` | ❌ MISSING |
| `09_Recreation` | `Getir` | ❌ MISSING |
| `09_Recreation` | `Grupanya` | ❌ MISSING |
| `09_Recreation` | `HisarTurizm` | ❌ MISSING |
| `09_Recreation` | `IVHO` | ❌ MISSING |
| `09_Recreation` | `IstanbulAkvaryum` | ❌ MISSING |
| `09_Recreation` | `Jolly` | ❌ MISSING |
| `09_Recreation` | `KidZania` | ❌ MISSING |
| `09_Recreation` | `Korayspor` | ❌ MISSING |
| `09_Recreation` | `MACFit` | ❌ MISSING |
| `09_Recreation` | `Milli_Piyango` | ❌ MISSING |
| `09_Recreation` | `Nezih` | ❌ MISSING |
| `09_Recreation` | `Pazarama` | ❌ MISSING |
| `09_Recreation` | `Petchef` | ❌ MISSING |
| `09_Recreation` | `Petlebi` | ❌ MISSING |
| `09_Recreation` | `Petzzshop` | ❌ MISSING |
| `09_Recreation` | `SPX` | ❌ MISSING |
| `09_Recreation` | `SporIstanbul` | ❌ MISSING |
| `09_Recreation` | `Sportive` | ❌ MISSING |
| `09_Recreation` | `TemizMama` | ❌ MISSING |
| `09_Recreation` | `ToyzzShop` | ❌ MISSING |
| `09_Recreation` | `VetArt` | ❌ MISSING |
| `09_Recreation` | `Zuhal_Muzik` | ❌ MISSING |
| `10_Education` | `Kolejo` | ❌ MISSING |
| `10_Education` | `MajorChains_Primary` | ❌ MISSING |
| `10_Education` | `OkulComTr_Lise` | ❌ MISSING |
| `10_Education` | `OkulComTr_Ortaokul` | ❌ MISSING |
| `10_Education` | `OkulComTr_Preschool` | ❌ MISSING |
| `10_Education` | `Open_Education` | ❌ MISSING |
| `10_Education` | `Preschool_Education` | ❌ MISSING |
| `10_Education` | `Prestigious_HighSchools` | ❌ MISSING |
| `10_Education` | `Primary_Education` | ❌ MISSING |
| `10_Education` | `Private_Primary_School` | ❌ MISSING |
| `10_Education` | `Private_University` | ❌ MISSING |
| `10_Education` | `Top_Foundation_Universities` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING |
| `11_Restaurants` | `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING |
| `11_Restaurants` | `Canteens/AkdenizUniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Canteens/BingolUniversitesi` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Anzelha` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Burger King` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Domino's` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Komagene` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Köfteci Yusuf` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/McDonald's` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Publin` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Simit Sarayı` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Starbucks` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Terra Pizza` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `EarthquakeInsurance/DASK` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TurkiyeFinans` | ❌ MISSING |
| `12_Insurance` | `HomeInsurance/TurkiyeFinans` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Avon` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/BeymenBeauty` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Dermoeczanem` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Dermomarket` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Eveshop` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Flormar` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/GoldenRose` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Gratis` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Kozmela` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/LOccitane` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/M&S` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Pazarium` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Rossmann` | ❌ MISSING |
| `13_Personal_Care` | `Cosmetics/Watsons` | ❌ MISSING |
| `13_Personal_Care` | `Daycare/ChildcareServices` | ❌ MISSING |
| `13_Personal_Care` | `Daycare/Daycare` | ❌ MISSING |
| `13_Personal_Care` | `Daycare/KreslerCom` | ❌ MISSING |
| `13_Personal_Care` | `Getir` | ❌ MISSING |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | ❌ MISSING |
| `13_Personal_Care` | `Hairdresser/KolayRandevu` | ❌ MISSING |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | ❌ MISSING |
| `13_Personal_Care` | `Jewelry/Altinbas` | ❌ MISSING |
| `13_Personal_Care` | `Jewelry/Gold` | ❌ MISSING |
| `13_Personal_Care` | `Jewelry/SaatVeSaat` | ❌ MISSING |
| `13_Personal_Care` | `Pazarama` | ❌ MISSING |
| `13_Personal_Care` | `PersonalEffects/AtasunOptik` | ❌ MISSING |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | ❌ MISSING |
| `13_Personal_Care` | `PersonalEffects/CivilBaby` | ❌ MISSING |
| `13_Personal_Care` | `PersonalEffects/Derimod` | ❌ MISSING |
| `13_Personal_Care` | `Services/AutoExpertise` | ❌ MISSING |
| `13_Personal_Care` | `Services/DiyanetHac` | ❌ MISSING |
| `13_Personal_Care` | `Services/Dynobil` | ❌ MISSING |
| `13_Personal_Care` | `Services/IstanbulBarosu` | ❌ MISSING |
| `13_Personal_Care` | `Services/Legal` | ❌ MISSING |
| `13_Personal_Care` | `Services/Mediation` | ❌ MISSING |
| `13_Personal_Care` | `Services/Notary` | ❌ MISSING |
| `13_Personal_Care` | `Services/NotaryRealEstate` | ❌ MISSING |
| `13_Personal_Care` | `Services/NotaryVehicle` | ❌ MISSING |
| `13_Personal_Care` | `Services/Tuvturk` | ❌ MISSING |
| `13_Personal_Care` | `Services/ValuablePapers` | ❌ MISSING |

</details>


---

### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `2026-12-06`.
