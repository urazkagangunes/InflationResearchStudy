# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-07` | **Updated At:** `2026-12-08 09:41:49` | **Overall Success:** `238/328` (**72.6%**) | **Total Items Collected:** `648,224`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-07) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-07`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.13%** today (`1d`), **+0.64%** this week (`7d`), **+0.08%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.75` (base `2026-11-24=100`) | **Cumulative:** `+0.75%` | **Month-to-Date (`2026-12`):** `+0.68%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-06` | Weekly (7d)<br>`vs 2026-11-30` | Monthly (30d)<br>`vs 2026-11-07` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.13%** | **+0.64%** | **+0.08%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.06% | +0.76% | +0.50% |
| **Simple Average** *(Carli — equal product weight)* | +0.07% | +1.37% | +1.51% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.00% | +0.32% | -0.25% |
| **Rent Only** *(Housing `0411`)* | +1.03% | -0.23% | -2.94% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.13%** | **+0.68%** | N/A |
| **Matched Products** *(same item on both dates)* | 484,168 | 407,766 | 372,909 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 93.0% | 85.5% | 82.9% |
| **Subcategory Coverage** *(COICOP subcategories)* | 392/428 (91.6%) | 368/428 (86.0%) | 354/428 (82.7%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 0.8% Up · 🔻 0.5% Down · ➖ 98.7% Same | 🔺 12.6% Up · 🔻 4.9% Down · ➖ 82.5% Same | 🔺 16.6% Up · 🔻 8.9% Down · ➖ 74.5% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **+0.36%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.97%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.11%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.58%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **+0.09%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.16%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.46%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **+0.76%**<br><sub>80.0% wt · 3/14 subcats</sub> | **-0.23%**<br><sub>59.3% wt · 1/14 subcats</sub> | **-2.94%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 31/32 | **+0.03%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+2.99%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.70%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.12%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.45%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **+0.01%**<br><sub>98.3% wt · 33/34 subcats</sub> | **+0.88%**<br><sub>89.5% wt · 31/34 subcats</sub> | **-0.49%**<br><sub>73.9% wt · 22/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/30 | **-0.02%**<br><sub>42.9% wt · 5/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | **+0.11%**<br><sub>52.9% wt · 15/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **-0.54%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.50%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.16%**<br><sub>100.0% wt · 15/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 6/9 | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.90%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+1.73%**<br><sub>39.9% wt · 4/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.05%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.12%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.92%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 86,327 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,981 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 144,582 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 31 / 32 | 96.9% | 184,296 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 23,921 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,775 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 30 | 3.3% | 8,311 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 28,362 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 2,923 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 6 / 9 | 66.7% | 67 rows | 🟡 **Partial Success** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 116,970 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,612) | ✅ (8,611) | ✅ (8,642) | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) |
| `Arden` | ✅ (3,353) | ✅ (3,356) | ✅ (3,356) | ✅ (3,359) | ✅ (3,364) | ✅ (3,564) | ✅ (3,564) |
| `Basdas` | ✅ (2,771) | ✅ (2,779) | ✅ (2,781) | ✅ (2,764) | ✅ (2,764) | ✅ (2,764) | ✅ (2,667) |
| `Baskent` | ✅ (93) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,484) | ✅ (1,477) | ✅ (1,485) | ✅ (1,541) | ✅ (1,539) | ✅ (1,582) | ✅ (1,566) |
| `Cagri` | ✅ (7,010) | ✅ (7,004) | ✅ (6,996) | ✅ (7,022) | ✅ (7,033) | ✅ (7,028) | ✅ (7,026) |
| `CarrefourSA` | ✅ (4,502) | ✅ (4,597) | ✅ (4,558) | ✅ (4,689) | ✅ (4,779) | ✅ (4,805) | ✅ (4,449) |
| `Getir` | ✅ (6,160) | ✅ (6,175) | ✅ (6,199) | ✅ (6,203) | ✅ (6,280) | ✅ (6,274) | ✅ (6,290) |
| `Gurmar` | ❌ MISSING | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY |
| `Hakmar` | ✅ (1,140) | ✅ (1,140) | ✅ (1,142) | ✅ (1,142) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (5,156) | ✅ (5,063) | ✅ (4,995) | ✅ (4,917) | ✅ (4,876) | ✅ (4,850) | ✅ (4,795) |
| `HappyCenter` | ✅ (5,924) | ✅ (5,945) | ✅ (5,945) | ✅ (5,945) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,440) | ✅ (2,700) | ✅ (2,699) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kale` | ✅ (3,000) | ✅ (3,046) | ✅ (3,037) | ✅ (3,036) | ✅ (3,308) | ✅ (3,295) | ✅ (3,301) |
| `Kim` | ✅ (2,220) | ✅ (2,174) | ✅ (2,185) | ✅ (2,194) | ✅ (2,193) | ✅ (2,169) | ✅ (2,134) |
| `Macrocenter` | ✅ (7,978) | ✅ (7,897) | ✅ (7,637) | ✅ (7,437) | ✅ (7,823) | ✅ (8,287) | ✅ (8,208) |
| `Marketzade` | ✅ (2,735) | ✅ (2,733) | ✅ (2,765) | ✅ (2,765) | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) |
| `Migros` | ✅ (7,653) | ✅ (7,653) | ✅ (7,666) | ✅ (7,624) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,496) | ✅ (5,527) | ✅ (5,461) | ✅ (5,481) | ✅ (5,515) | ✅ (5,540) | ✅ (5,466) |
| `Pazarama` | ❌ MISSING | ✅ (10,860) | ✅ (11,371) | ✅ (11,379) | ✅ (11,169) | ✅ (11,173) | ✅ (11,174) |
| `Sariyer` | ✅ (6,259) | ✅ (6,290) | ✅ (6,369) | ✅ (6,352) | ✅ (6,286) | ✅ (6,271) | ✅ (6,208) |
| `Tarım Kredi Kooperatif` | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (87) | ✅ (87) | ✅ (87) | ✅ (87) |
| `sehzade` | ✅ (9,276) | ✅ (9,189) | ✅ (9,178) | ✅ (9,164) | ✅ (9,146) | ✅ (7,999) | ✅ (7,922) |
| `sok_market` | ✅ (1,701) | ✅ (1,692) | ✅ (1,691) | ✅ (1,690) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ✅ (566) |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ❌ MISSING | ❌ MISSING | ✅ (96) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) |
| `IyiSarap` | ✅ (505) | ✅ (504) | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (576) | ❌ MISSING | ❌ MISSING | ✅ (590) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING | ❌ MISSING | ✅ (142) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ✅ (79) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) |
| `TekelList` | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ✅ (848) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,250) | ✅ (3,292) | ✅ (3,334) | ✅ (3,359) | ✅ (3,383) | ✅ (3,397) | ✅ (3,379) |
| `Avva` | ✅ (1,573) | ✅ (1,600) | ✅ (1,604) | ✅ (1,592) | ✅ (1,575) | ✅ (1,564) | ✅ (1,555) |
| `Bershka/ProductData` | ✅ (5,355) | ✅ (5,412) | ✅ (5,434) | ✅ (4,824) | ✅ (5,603) | ✅ (5,619) | ✅ (5,583) |
| `Civil` | ✅ (10,357) | ✅ (10,341) | ✅ (10,370) | ✅ (10,413) | ✅ (10,387) | ✅ (10,326) | ✅ (10,220) |
| `Colins` | ✅ (5,586) | ✅ (5,586) | ✅ (5,586) | ✅ (5,563) | ✅ (5,754) | ✅ (5,734) | ✅ (5,734) |
| `Defacto` | ✅ (7,745) | ✅ (8,592) | ✅ (8,111) | ✅ (8,116) | ✅ (8,390) | ✅ (8,610) | ✅ (10,653) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (17,953) | ✅ (18,101) | ✅ (18,311) | ✅ (18,420) | ✅ (18,534) | ✅ (18,546) | ✅ (18,686) |
| `Koton` | ✅ (24,199) | ✅ (26,761) | ✅ (27,166) | ✅ (27,406) | ✅ (27,610) | ✅ (28,104) | ✅ (27,418) |
| `LCWaikiki` | ✅ (18,250) | ✅ (18,370) | ✅ (18,413) | ✅ (18,375) | ✅ (18,394) | ✅ (18,316) | ✅ (18,245) |
| `Loft` | ✅ (4,832) | ✅ (4,834) | ✅ (4,834) | ✅ (4,831) | ✅ (4,827) | ✅ (4,820) | ✅ (4,820) |
| `Lufian` | ✅ (2,688) | ✅ (2,723) | ✅ (2,725) | ✅ (2,731) | ✅ (2,772) | ✅ (2,772) | ✅ (2,747) |
| `Mudo` | ✅ (1,988) | ✅ (1,745) | ✅ (2,045) | ✅ (1,750) | ✅ (2,038) | ✅ (1,898) | ✅ (1,957) |
| `Pazarama` | ❌ MISSING | ✅ (6,446) | ✅ (6,537) | ✅ (6,554) | ✅ (6,586) | ✅ (6,606) | ✅ (6,585) |
| `PullandBear` | ✅ (2,233) | ✅ (2,288) | ✅ (2,355) | ✅ (2,368) | ✅ (2,575) | ✅ (2,566) | ✅ (2,412) |
| `Stradivarius` | ✅ (4,127) | ✅ (3,782) | ✅ (4,122) | ✅ (3,440) | ✅ (3,852) | ✅ (3,771) | ✅ (3,740) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,137) | ✅ (7,132) | ✅ (7,109) | ✅ (7,262) | ✅ (7,294) | ✅ (7,314) | ✅ (7,287) |
| `Zara` | ✅ (7,084) | ✅ (6,986) | ✅ (7,159) | ✅ (7,141) | ✅ (7,203) | ✅ (7,246) | ✅ (7,262) |
| `adL` | ✅ (2,670) | ✅ (2,679) | ✅ (2,724) | ✅ (2,796) | ✅ (2,799) | ✅ (2,747) | ✅ (2,717) |
| `addax` | ✅ (1,637) | ✅ (1,635) | ✅ (1,666) | ✅ (1,682) | ✅ (1,636) | ✅ (1,639) | ✅ (1,639) |
| `beymenclub` | ✅ (1,863) | ✅ (1,867) | ✅ (1,868) | ✅ (1,873) | ✅ (1,876) | ✅ (1,874) | ✅ (1,869) |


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

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (31/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,539) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ❌ MISSING | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,387) | ✅ (31,759) | ✅ (31,285) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,342) | ✅ (1,333) | ✅ (1,332) | ✅ (1,332) | ❌ MISSING | ❌ MISSING | ✅ (1,343) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING | ❌ MISSING | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,070) | ✅ (1,074) | ✅ (1,073) | ✅ (1,074) | ❌ MISSING | ❌ MISSING | ✅ (1,078) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (243) | ✅ (243) | ✅ (248) | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (243) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (5,701) | ✅ (5,728) | ✅ (5,760) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,295) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ❌ MISSING | ❌ MISSING | ✅ (1,615) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,346) | ✅ (2,348) | ✅ (2,309) | ✅ (2,311) | ❌ MISSING | ❌ MISSING | ✅ (2,313) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,068) | ✅ (19,069) | ✅ (19,068) | ✅ (19,054) | ❌ MISSING | ❌ MISSING | ✅ (19,052) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,170) | ✅ (5,171) | ✅ (5,171) | ✅ (5,170) | ❌ MISSING | ❌ MISSING | ✅ (5,174) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,670) | ✅ (1,677) | ✅ (1,677) | ✅ (1,683) | ❌ MISSING | ❌ MISSING | ✅ (1,706) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (676) | ✅ (674) | ✅ (674) | ✅ (673) | ❌ MISSING | ❌ MISSING | ✅ (673) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,352) | ✅ (8,350) | ✅ (8,353) | ✅ (8,343) | ❌ MISSING | ❌ MISSING | ✅ (8,316) |
| `Getir` | ✅ (893) | ✅ (900) | ✅ (900) | ✅ (900) | ✅ (903) | ✅ (903) | ✅ (900) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,446) | ✅ (1,434) | ✅ (1,445) | ✅ (1,450) | ❌ MISSING | ❌ MISSING | ✅ (1,450) |
| `HomeGoods/Chakra` | ✅ (1,078) | ✅ (1,093) | ✅ (1,093) | ✅ (1,121) | ❌ MISSING | ❌ MISSING | ✅ (1,092) |
| `HomeGoods/EnglishHome` | ✅ (4,374) | ✅ (4,649) | ✅ (4,906) | ✅ (4,755) | ❌ MISSING | ❌ MISSING | ✅ (4,741) |
| `HomeGoods/Ikea` | ✅ (19,872) | ✅ (19,853) | ✅ (19,853) | ✅ (19,854) | ❌ MISSING | ❌ MISSING | ✅ (19,855) |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ❌ MISSING | ❌ MISSING | ✅ (1,302) |
| `HomeGoods/Karaca` | ✅ (19,754) | ✅ (19,687) | ✅ (19,695) | ✅ (19,968) | ❌ MISSING | ❌ MISSING | ✅ (19,765) |
| `HomeGoods/LCW Home` | ✅ (1,806) | ✅ (2,019) | ✅ (2,092) | ✅ (2,070) | ❌ MISSING | ❌ MISSING | ✅ (1,944) |
| `HomeGoods/MadameCoco` | ✅ (3,321) | ✅ (3,525) | ✅ (3,984) | ✅ (3,903) | ❌ MISSING | ❌ MISSING | ✅ (3,731) |
| `HomeGoods/MediaMarkt` | ✅ (489) | ✅ (482) | ✅ (486) | ✅ (493) | ❌ MISSING | ❌ MISSING | ✅ (478) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (500) | ✅ (529) | ✅ (525) | ✅ (520) | ❌ MISSING | ❌ MISSING | ✅ (548) |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (306) | ❌ MISSING | ❌ MISSING | ✅ (306) |
| `HomeGoods/Vivense` | ✅ (28,497) | ✅ (28,780) | ✅ (29,684) | ✅ (27,073) | ❌ MISSING | ❌ MISSING | ✅ (25,864) |
| `HomeGoods/jysk` | ✅ (3,428) | ✅ (3,423) | ✅ (3,434) | ✅ (3,429) | ❌ MISSING | ❌ MISSING | ✅ (3,463) |
| `Pazarama` | ❌ MISSING | ✅ (36,093) | ✅ (37,110) | ✅ (37,119) | ✅ (36,522) | ✅ (36,553) | ✅ (36,608) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Baymedikal` | ✅ (565) | ✅ (566) | ✅ (568) | ✅ (568) | ❌ MISSING | ❌ MISSING | ✅ (560) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Getir` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (30) | ❌ MISSING | ❌ MISSING | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ❌ MISSING | ✅ (7,762) |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (136) | ✅ (136) | ❌ MISSING | ❌ MISSING | ✅ (136) |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ❌ MISSING | ❌ MISSING | ✅ (176) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ✅ (103) |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) |
| `Medikalcim` | ✅ (661) | ✅ (661) | ✅ (662) | ✅ (662) | ❌ MISSING | ❌ MISSING | ✅ (683) |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,925) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (246) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Pazarama` | ❌ MISSING | ✅ (22,949) | ✅ (22,698) | ✅ (22,697) | ✅ (23,133) | ✅ (23,137) | ✅ (23,141) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (42) | ✅ (57) | ✅ (50) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (42) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (11) | ✅ (12) | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) |
| `VehiclePrices/Akakce` | ✅ (32) | ✅ (64) | ✅ (64) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (64) |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (50) | ✅ (50) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (50) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (90) | ✅ (95) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (94) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30) |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) |
| `VehiclePrices/Renault` | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (24) |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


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
| `Pazarama` | ❌ MISSING | ✅ (8,633) | ✅ (7,990) | ✅ (8,007) | ✅ (8,293) | ✅ (8,285) | ✅ (8,311) |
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

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (2/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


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
| `Getir` | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) |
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
| `Pazarama` | ❌ MISSING | ✅ (29,272) | ✅ (27,786) | ✅ (27,805) | ✅ (28,230) | ✅ (28,234) | ✅ (28,252) |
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

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Primary_Education` | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (191) | ✅ (161) | ✅ (155) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (156) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (476) | ✅ (473) | ✅ (475) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (480) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (140) | ✅ (130) | ✅ (121) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (139) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (30) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (21) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (15) | ✅ (14) | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (17) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (72) | ✅ (53) | ✅ (53) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (55) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (492) | ✅ (489) | ✅ (492) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (492) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (439) | ✅ (411) | ✅ (429) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (445) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (45) | ✅ (38) | ✅ (36) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (40) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (134) | ✅ (123) | ✅ (118) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (126) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) |
| `Restaurants/Burger King` | ✅ (100) | ✅ (101) | ✅ (101) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (101) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (73) |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (53) |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (108) | ✅ (105) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (89) | ✅ (89) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (88) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (6/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` | `2026-12-05` | `2026-12-06` | `2026-12-07` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (485) | ✅ (496) | ✅ (493) | ✅ (491) | ✅ (488) | ✅ (491) | ✅ (493) |
| `Cosmetics/BeymenBeauty` | ✅ (19,137) | ✅ (19,179) | ✅ (19,213) | ✅ (19,331) | ✅ (19,404) | ✅ (19,389) | ✅ (19,323) |
| `Cosmetics/Dermoeczanem` | ✅ (11,272) | ✅ (11,262) | ✅ (11,261) | ✅ (11,294) | ✅ (11,282) | ✅ (11,283) | ✅ (11,283) |
| `Cosmetics/Dermomarket` | ✅ (12,561) | ✅ (12,544) | ✅ (12,555) | ✅ (12,582) | ✅ (12,681) | ✅ (12,685) | ✅ (12,545) |
| `Cosmetics/Eveshop` | ✅ (8,283) | ✅ (8,293) | ✅ (8,321) | ✅ (8,322) | ✅ (8,333) | ✅ (8,329) | ✅ (8,329) |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (357) | ✅ (357) | ✅ (357) |
| `Cosmetics/GoldenRose` | ✅ (1,936) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) |
| `Cosmetics/Gratis` | ✅ (13,565) | ✅ (13,580) | ✅ (13,749) | ✅ (13,653) | ✅ (13,681) | ✅ (13,689) | ✅ (13,691) |
| `Cosmetics/Kozmela` | ✅ (8,278) | ✅ (8,318) | ✅ (8,304) | ✅ (8,338) | ✅ (8,341) | ✅ (8,341) | ✅ (8,341) |
| `Cosmetics/LOccitane` | ✅ (442) | ✅ (444) | ✅ (448) | ✅ (448) | ✅ (448) | ✅ (448) | ✅ (449) |
| `Cosmetics/M&S` | ✅ (83) | ✅ (84) | ✅ (82) | ✅ (83) | ✅ (83) | ✅ (79) | ✅ (78) |
| `Cosmetics/Pazarium` | ✅ (448) | ✅ (447) | ✅ (446) | ✅ (446) | ✅ (442) | ✅ (446) | ✅ (437) |
| `Cosmetics/Rossmann` | ✅ (9,211) | ✅ (9,213) | ✅ (9,262) | ✅ (9,268) | ✅ (9,262) | ✅ (9,252) | ✅ (9,244) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ✅ (1,262) | ✅ (1,260) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (71) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (73) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ❌ MISSING | ✅ (15,002) | ✅ (15,285) | ✅ (15,272) | ✅ (15,254) | ✅ (15,241) | ✅ (15,236) |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (218) | ✅ (216) | ✅ (218) | ✅ (218) | ✅ (217) | ✅ (214) | ✅ (212) |
| `PersonalEffects/Derimod` | ✅ (501) | ✅ (514) | ✅ (535) | ✅ (532) | ✅ (530) | ✅ (532) | ✅ (530) |
| `Services/AutoExpertise` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Services/DiyanetHac` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Services/Dynobil` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Services/IstanbulBarosu` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Services/Legal` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Services/Mediation` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Services/Notary` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Services/NotaryRealEstate` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Services/NotaryVehicle` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `Services/Tuvturk` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Services/ValuablePapers` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |


</details>


---

<details><summary><b>⚠️ 4. Sources Missing Data Today (Click to expand)</b></summary>


| Category | Scraper / Store | Status |
| :--- | :--- | :---: |
| `01_Food` | `Gurmar` | ❌ EMPTY |
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Ideal` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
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
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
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
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `2026-12-06`.
