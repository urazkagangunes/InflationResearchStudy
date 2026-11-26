# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-11-26` | **Updated At:** `2026-11-26 22:39:33` | **Overall Success:** `307/317` (**96.8%**) | **Total Items Collected:** `755,334`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-11-26) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-11-26`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.15%** today (`1d`), **-0.24%** this week (`7d`), **+0.84%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-11-25` | Weekly (7d)<br>`vs 2026-11-19` | Monthly (30d)<br>`vs 2026-10-27` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.15%** | **-0.24%** | **+0.84%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.13% | -0.37% | -0.10% |
| **Simple Average** *(Carli — equal product weight)* | -0.07% | -0.46% | -0.42% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.09% | -0.61% | -1.23% |
| **Rent Only** *(Housing `0411`)* | -0.22% | +1.88% | +15.84% |
| **Matched Products** *(same item on both dates)* | 566,392 | 542,872 | 407,036 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 94.0% | 91.1% | 78.3% |
| **Subcategory Coverage** *(COICOP subcategories)* | 416/428 (97.2%) | 407/428 (95.1%) | 374/428 (87.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.2% Up · 🔻 1.7% Down · ➖ 97.1% Same | 🔺 3.9% Up · 🔻 6.4% Down · ➖ 89.7% Same | 🔺 15.1% Up · 🔻 14.5% Down · ➖ 70.3% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories**._


| Code | Category | Weight | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | **-0.03%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.13%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.18%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | **-0.51%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.84%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-5.43%**<br><sub>98.8% wt · 60/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | **-0.14%**<br><sub>100.0% wt · 14/14 subcats</sub> | **+1.10%**<br><sub>100.0% wt · 14/14 subcats</sub> | **+10.21%**<br><sub>96.1% wt · 13/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | **-0.44%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-2.48%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-2.64%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | **-0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.28%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.35%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | **-0.40%**<br><sub>85.6% wt · 27/34 subcats</sub> | **-0.04%**<br><sub>65.7% wt · 20/34 subcats</sub> | **+0.09%**<br><sub>65.1% wt · 19/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | **-0.02%**<br><sub>100.0% wt · 11/11 subcats</sub> | **-0.21%**<br><sub>100.0% wt · 11/11 subcats</sub> | **-1.05%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | **+0.35%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.06%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+1.60%**<br><sub>51.6% wt · 23/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>61.0% wt · 3/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | **+0.00%**<br><sub>76.7% wt · 19/20 subcats</sub> | **+0.00%**<br><sub>76.7% wt · 16/20 subcats</sub> | **+0.00%**<br><sub>1.0% wt · 2/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | **+0.00%**<br><sub>6.9% wt · 3/7 subcats</sub> | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | **+0.08%**<br><sub>100.0% wt · 35/35 subcats</sub> | **-0.36%**<br><sub>100.0% wt · 35/35 subcats</sub> | **-0.81%**<br><sub>91.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 17 / 22 | 77.3% | 74,667 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,153 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 23 / 23 | 100.0% | 137,031 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 21 / 21 | 100.0% | 69,662 rows | 🟢 **Complete (100%)** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 29 / 30 | 96.7% | 146,664 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 23,856 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 33 / 35 | 94.3% | 21,496 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 29 / 29 | 100.0% | 22,202 rows | 🟢 **Complete (100%)** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 29 / 29 | 100.0% | 149,411 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,122 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 9 / 9 | 100.0% | 675 rows | 🟢 **Complete (100%)** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 38 / 38 | 100.0% | 98,686 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (17/22 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,586) | ✅ (8,603) | ✅ (8,603) | ✅ (8,603) | ✅ (8,610) | ✅ (8,636) | ✅ (8,610) |
| `Arden` | ✅ (6,627) | ✅ (6,623) | ✅ (3,346) | ✅ (3,346) | ✅ (3,346) | ✅ (3,346) | ✅ (3,346) |
| `Basdas` | ✅ (2,747) | ✅ (2,753) | ✅ (2,753) | ✅ (2,753) | ✅ (2,761) | ✅ (2,772) | ✅ (2,771) |
| `Baskent` | ✅ (100) | ✅ (100) | ✅ (100) | ✅ (100) | ✅ (100) | ✅ (99) | ✅ (94) |
| `BizimMarket` | ✅ (1,628) | ✅ (1,619) | ✅ (1,651) | ✅ (1,628) | ✅ (1,622) | ✅ (1,608) | ✅ (1,631) |
| `Cagri` | ✅ (6,962) | ✅ (6,994) | ✅ (6,995) | ✅ (6,991) | ✅ (6,971) | ✅ (6,990) | ✅ (6,989) |
| `CarrefourSA` | ✅ (5,168) | ✅ (5,120) | ✅ (5,005) | ✅ (5,040) | ✅ (4,091) | ✅ (4,862) | ✅ (5,012) |
| `Gurmar` | ✅ (3,276) | ✅ (3,354) | ✅ (3,373) | ✅ (3,353) | ✅ (3,352) | ✅ (3,294) | ✅ (3,301) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (5,033) | ✅ (5,038) | ✅ (5,044) | ✅ (4,989) | ✅ (5,050) | ✅ (5,064) | ✅ (5,157) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,725) | ✅ (2,731) | ✅ (2,723) | ✅ (2,710) | ✅ (2,711) | ✅ (2,707) | ✅ (2,723) |
| `Kale` | ✅ (3,001) | ✅ (3,004) | ✅ (3,037) | ✅ (2,974) | ✅ (3,030) | ✅ (2,892) | ✅ (2,974) |
| `Kim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Macrocenter` | ✅ (8,147) | ✅ (7,948) | ✅ (8,331) | ✅ (7,939) | ✅ (7,863) | ✅ (7,598) | ✅ (7,999) |
| `Marketzade` | ✅ (2,742) | ✅ (2,757) | ✅ (2,757) | ✅ (2,757) | ✅ (2,757) | ✅ (2,738) | ✅ (2,738) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,418) | ✅ (5,480) | ❌ MISSING | ✅ (5,484) | ✅ (5,482) | ✅ (5,511) | ✅ (5,438) |
| `Sariyer` | ✅ (6,348) | ✅ (6,334) | ✅ (6,350) | ✅ (6,279) | ✅ (6,348) | ✅ (6,333) | ✅ (6,380) |
| `Tarım Kredi Kooperatif` | ✅ (190) | ✅ (190) | ✅ (199) | ✅ (199) | ❌ MISSING | ✅ (186) | ✅ (186) |
| `sehzade` | ✅ (9,338) | ✅ (9,311) | ✅ (9,268) | ✅ (9,198) | ✅ (9,272) | ✅ (9,290) | ✅ (9,318) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (624) | ✅ (624) | ✅ (624) | ❌ MISSING | ✅ (624) | ✅ (624) | ✅ (624) |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ❌ MISSING | ✅ (97) | ✅ (97) | ✅ (97) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (87) | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (90) |
| `IyiSarap` | ✅ (482) | ✅ (482) | ✅ (486) | ❌ MISSING | ✅ (486) | ✅ (486) | ✅ (486) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ❌ MISSING | ✅ (708) | ✅ (708) | ✅ (708) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (142) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (864) | ✅ (864) | ✅ (864) | ❌ MISSING | ✅ (864) | ✅ (864) | ✅ (864) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ✅ (52) | ✅ (52) | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (23/23 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,367) | ✅ (3,395) | ✅ (3,397) | ✅ (3,286) | ✅ (3,304) | ✅ (3,280) | ✅ (3,299) |
| `Avva` | ✅ (1,573) | ✅ (1,583) | ✅ (1,573) | ✅ (1,546) | ✅ (1,564) | ✅ (1,552) | ✅ (1,557) |
| `Bershka/ProductData` | ✅ (5,329) | ✅ (5,326) | ✅ (5,221) | ✅ (5,201) | ✅ (5,898) | ✅ (5,446) | ✅ (5,493) |
| `Civil` | ✅ (10,578) | ✅ (10,554) | ✅ (10,472) | ✅ (10,341) | ✅ (10,326) | ✅ (9,399) | ✅ (9,505) |
| `Colins` | ✅ (5,797) | ✅ (5,950) | ✅ (5,924) | ✅ (5,888) | ✅ (5,878) | ✅ (5,898) | ✅ (5,957) |
| `Defacto` | ✅ (8,822) | ✅ (9,131) | ✅ (10,106) | ✅ (9,631) | ✅ (9,383) | ✅ (7,908) | ✅ (6,590) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,431) | ✅ (18,876) | ✅ (18,872) | ✅ (18,772) | ✅ (18,956) | ✅ (18,979) | ✅ (18,982) |
| `Koton` | ✅ (32,235) | ✅ (31,537) | ✅ (32,438) | ✅ (31,365) | ✅ (30,891) | ✅ (29,785) | ✅ (29,532) |
| `LCWaikiki` | ✅ (18,103) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) |
| `Loft` | ✅ (4,850) | ✅ (4,825) | ✅ (4,816) | ✅ (4,804) | ✅ (4,865) | ✅ (4,851) | ✅ (4,848) |
| `Lufian` | ✅ (2,367) | ✅ (2,412) | ✅ (2,455) | ✅ (2,439) | ✅ (2,491) | ✅ (2,580) | ✅ (2,644) |
| `Mudo` | ✅ (2,036) | ✅ (2,209) | ✅ (1,979) | ✅ (2,065) | ✅ (1,989) | ✅ (2,030) | ✅ (1,765) |
| `PullandBear` | ✅ (2,250) | ✅ (2,260) | ✅ (2,260) | ✅ (2,299) | ✅ (2,255) | ✅ (2,381) | ✅ (2,276) |
| `Stradivarius` | ✅ (4,173) | ✅ (4,174) | ✅ (4,153) | ✅ (4,143) | ✅ (4,178) | ✅ (4,199) | ✅ (4,193) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,101) | ✅ (7,171) | ✅ (7,161) | ✅ (7,144) | ✅ (7,148) | ✅ (7,169) | ✅ (7,144) |
| `Zara` | ✅ (6,990) | ✅ (6,999) | ✅ (6,960) | ✅ (6,932) | ✅ (6,955) | ✅ (6,953) | ✅ (6,955) |
| `adL` | ✅ (2,664) | ✅ (2,646) | ✅ (2,624) | ✅ (2,593) | ✅ (2,621) | ✅ (2,620) | ✅ (2,688) |
| `addax` | ✅ (1,648) | ✅ (1,639) | ✅ (1,633) | ✅ (1,635) | ✅ (1,597) | ✅ (1,629) | ✅ (1,673) |
| `beymenclub` | ✅ (1,853) | ✅ (1,852) | ✅ (1,854) | ✅ (1,853) | ✅ (1,854) | ✅ (1,859) | ✅ (1,856) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (21/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `EPDK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (51,425) | ✅ (51,613) |
| `Hepsiemlak` | ✅ (17,203) | ✅ (17,389) | ✅ (17,441) | ✅ (17,223) | ✅ (17,218) | ✅ (17,228) | ✅ (17,473) |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `ISKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `IZSU` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) |
| `Odunal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) |
| `TKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (29/30 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,543) | ✅ (12,543) | ✅ (12,543) | ❌ MISSING | ✅ (12,543) | ✅ (12,541) | ✅ (12,541) |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,292) | ✅ (31,074) | ✅ (31,130) | ❌ MISSING | ✅ (31,352) | ✅ (30,941) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,329) | ✅ (1,330) | ✅ (1,343) | ❌ MISSING | ✅ (1,348) | ✅ (1,368) | ✅ (1,351) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING | ✅ (299) | ✅ (299) | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,057) | ✅ (1,058) | ✅ (1,058) | ❌ MISSING | ✅ (1,060) | ✅ (1,061) | ✅ (1,061) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (252) | ✅ (250) | ✅ (253) | ❌ MISSING | ✅ (247) | ✅ (243) | ✅ (249) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (5,984) | ✅ (6,263) | ✅ (5,785) | ✅ (6,193) | ✅ (6,562) | ✅ (6,309) | ✅ (6,125) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,608) | ✅ (1,608) | ✅ (1,608) | ❌ MISSING | ✅ (1,608) | ✅ (1,608) | ✅ (1,609) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,325) | ✅ (2,328) | ✅ (2,334) | ❌ MISSING | ✅ (2,333) | ✅ (2,342) | ✅ (2,347) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,035) | ✅ (19,032) | ✅ (19,054) | ❌ MISSING | ✅ (19,053) | ✅ (19,059) | ✅ (19,061) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,159) | ✅ (5,159) | ✅ (5,159) | ❌ MISSING | ✅ (5,160) | ✅ (5,161) | ✅ (5,161) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,583) | ✅ (1,592) | ✅ (1,607) | ❌ MISSING | ✅ (1,623) | ✅ (1,631) | ✅ (1,631) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (665) | ✅ (667) | ✅ (666) | ❌ MISSING | ✅ (666) | ✅ (667) | ✅ (668) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,289) | ✅ (8,299) | ✅ (8,307) | ❌ MISSING | ✅ (8,347) | ✅ (8,360) | ✅ (8,370) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,440) | ✅ (1,440) | ✅ (1,440) | ❌ MISSING | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) |
| `HomeGoods/Chakra` | ✅ (1,219) | ✅ (1,271) | ✅ (1,240) | ❌ MISSING | ✅ (1,178) | ✅ (1,188) | ✅ (1,182) |
| `HomeGoods/EnglishHome` | ✅ (4,689) | ✅ (4,641) | ✅ (4,580) | ❌ MISSING | ✅ (4,471) | ✅ (4,452) | ✅ (4,484) |
| `HomeGoods/Ikea` | ✅ (19,927) | ✅ (19,924) | ✅ (19,924) | ❌ MISSING | ✅ (19,923) | ✅ (19,888) | ✅ (19,864) |
| `HomeGoods/Istikbal` | ✅ (1,299) | ✅ (1,296) | ✅ (1,296) | ❌ MISSING | ✅ (1,306) | ✅ (1,306) | ✅ (1,306) |
| `HomeGoods/Karaca` | ✅ (20,117) | ✅ (20,684) | ✅ (20,171) | ❌ MISSING | ✅ (20,207) | ✅ (20,205) | ✅ (20,157) |
| `HomeGoods/LCW Home` | ✅ (2,053) | ✅ (1,896) | ✅ (1,845) | ❌ MISSING | ✅ (1,795) | ✅ (1,861) | ✅ (1,787) |
| `HomeGoods/MadameCoco` | ✅ (3,702) | ✅ (3,682) | ✅ (3,707) | ❌ MISSING | ✅ (3,624) | ✅ (3,634) | ✅ (3,702) |
| `HomeGoods/MediaMarkt` | ✅ (490) | ✅ (504) | ✅ (497) | ❌ MISSING | ✅ (492) | ✅ (497) | ✅ (500) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (481) | ✅ (486) | ✅ (695) | ❌ MISSING | ✅ (584) | ✅ (559) | ✅ (534) |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ❌ MISSING | ✅ (308) | ✅ (308) | ✅ (308) |
| `HomeGoods/Vivense` | ✅ (25,651) | ✅ (25,656) | ✅ (25,659) | ❌ MISSING | ✅ (25,641) | ✅ (25,924) | ✅ (25,851) |
| `HomeGoods/jysk` | ✅ (3,483) | ✅ (3,475) | ✅ (3,471) | ❌ MISSING | ✅ (3,468) | ✅ (3,464) | ✅ (3,463) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (560) | ✅ (560) | ✅ (563) | ❌ MISSING | ✅ (563) | ✅ (564) | ✅ (564) |
| `Diagnostic&Surgical Services` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ✅ (175) | ✅ (175) | ✅ (175) | ❌ MISSING | ✅ (176) | ✅ (176) | ✅ (176) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING | ✅ (103) | ✅ (103) | ✅ (103) |
| `Lensci` | ✅ (61) | ✅ (61) | ✅ (61) | ❌ MISSING | ✅ (61) | ✅ (62) | ✅ (63) |
| `Medikalcim` | ✅ (664) | ✅ (664) | ✅ (664) | ❌ MISSING | ✅ (658) | ✅ (664) | ✅ (664) |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ❌ MISSING | ✅ (154) | ✅ (154) | ✅ (154) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (33/35 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (54) | ✅ (42) | ✅ (49) | ✅ (46) | ✅ (40) | ✅ (44) | ✅ (39) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (5) | ✅ (12) | ✅ (10) | ✅ (3) | ✅ (8) | ✅ (10) | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Services/EnuygunWindyCar` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) |
| `VehiclePrices/Arabam` | ✅ (49) | ✅ (49) | ✅ (50) | ✅ (50) | ✅ (50) | ✅ (49) | ✅ (48) |
| `VehiclePrices/Decathlon` | ✅ (86) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (86) | ✅ (86) | ✅ (87) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (34) | ✅ (34) | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (30) |
| `VehiclePrices/Mondial` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) |
| `VehiclePrices/Renault` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (29/29 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Apple` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Beymen` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,705) | ✅ (11,818) |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,581) | ✅ (1,569) |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `GAIN` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,469) | ✅ (4,469) |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `Huawei` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (586) | ✅ (584) |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `MUBI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Milleni` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) |
| `Netflix` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,291) | ✅ (1,283) |
| `Samsung` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (349) | ✅ (363) |
| `Spotify` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Superonline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (140) | ✅ (140) |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Tabii` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (427) | ✅ (428) |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (228) | ✅ (228) |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (553) | ✅ (553) |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (29/29 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `Avansas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (496) | ✅ (498) |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (985) | ✅ (1,093) |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (97,431) | ✅ (97,844) |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,019) | ✅ (3,041) |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,692) | ✅ (1,685) |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (253) | ✅ (254) |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,049) | ✅ (992) |
| `IVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) |
| `Jolly` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (646) | ✅ (619) |
| `KidZania` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) |
| `MACFit` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (58) |
| `Nezih` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,237) | ✅ (12,273) |
| `Petchef` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (345) | ✅ (344) |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,898) | ✅ (8,917) |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,075) | ✅ (3,068) |
| `SPX` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,244) | ✅ (1,252) |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Sportive` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,345) | ✅ (1,349) |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (220) | ✅ (223) |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (10,081) | ✅ (10,078) |
| `VetArt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,682) | ✅ (4,682) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (610) | ✅ (610) | ✅ (610) | ✅ (610) | ✅ (620) | ✅ (620) | ✅ (620) |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Primary_Education` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (60) | ✅ (60) | ✅ (60) |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (202) | ✅ (198) | ✅ (199) | ✅ (206) | ✅ (200) | ✅ (201) | ✅ (198) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (479) | ✅ (477) | ✅ (487) | ✅ (486) | ✅ (478) | ✅ (483) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (172) | ✅ (167) | ✅ (165) | ✅ (167) | ✅ (168) | ✅ (169) | ✅ (166) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (31) | ✅ (30) | ✅ (30) | ✅ (31) | ✅ (29) | ✅ (32) | ✅ (30) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (19) | ✅ (23) | ✅ (23) | ✅ (22) | ✅ (22) | ✅ (21) | ✅ (24) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (70) | ✅ (76) | ✅ (75) | ✅ (75) | ✅ (75) | ✅ (74) | ✅ (73) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (491) | ✅ (492) | ✅ (489) | ✅ (490) | ✅ (490) | ✅ (491) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (490) | ✅ (487) | ✅ (487) | ✅ (487) | ✅ (487) | ✅ (487) | ✅ (493) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (47) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (49) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (145) | ✅ (146) | ✅ (145) | ✅ (143) | ✅ (143) | ✅ (141) | ✅ (145) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (52) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Restaurants/Burger King` | ✅ (101) | ✅ (102) | ✅ (98) | ✅ (98) | ✅ (96) | ✅ (97) | ✅ (96) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ✅ (57) | ✅ (57) | ✅ (57) | ✅ (59) | ✅ (59) | ✅ (58) | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (18) | ✅ (20) | ✅ (20) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (32) | ✅ (32) | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (51) | ✅ (50) | ✅ (49) | ✅ (52) | ✅ (74) | ✅ (50) | ✅ (51) |
| `Restaurants/Starbucks` | ✅ (106) | ✅ (103) | ✅ (99) | ✅ (99) | ✅ (107) | ✅ (101) | ✅ (108) |
| `Restaurants/Tavuk Dünyası` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (89) | ✅ (88) | ✅ (87) | ✅ (87) | ✅ (86) | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (9/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ❌ MISSING | ✅ (9) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (38/38 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-20` | `2026-11-21` | `2026-11-22` | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (495) | ✅ (496) | ✅ (498) | ✅ (494) | ✅ (486) | ✅ (494) | ✅ (495) |
| `Cosmetics/BeymenBeauty` | ✅ (19,528) | ✅ (19,529) | ✅ (19,477) | ✅ (19,382) | ✅ (19,514) | ✅ (19,506) | ✅ (19,552) |
| `Cosmetics/Dermoeczanem` | ✅ (11,218) | ✅ (11,223) | ✅ (11,222) | ✅ (11,221) | ✅ (11,252) | ✅ (11,262) | ✅ (11,266) |
| `Cosmetics/Dermomarket` | ✅ (12,729) | ✅ (12,764) | ✅ (12,759) | ✅ (12,644) | ✅ (12,751) | ✅ (12,720) | ✅ (12,699) |
| `Cosmetics/Eveshop` | ✅ (8,218) | ✅ (8,226) | ✅ (8,226) | ✅ (8,226) | ✅ (8,226) | ✅ (8,248) | ✅ (8,263) |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) |
| `Cosmetics/GoldenRose` | ✅ (1,942) | ✅ (1,942) | ✅ (1,942) | ✅ (1,942) | ✅ (1,942) | ✅ (1,941) | ✅ (1,941) |
| `Cosmetics/Gratis` | ✅ (13,203) | ✅ (13,209) | ✅ (13,198) | ✅ (13,202) | ✅ (13,358) | ✅ (13,254) | ✅ (12,326) |
| `Cosmetics/Kozmela` | ✅ (7,844) | ✅ (7,819) | ✅ (7,819) | ✅ (7,819) | ✅ (7,841) | ✅ (7,827) | ✅ (7,785) |
| `Cosmetics/LOccitane` | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) |
| `Cosmetics/M&S` | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (80) | ✅ (82) | ✅ (93) |
| `Cosmetics/Pazarium` | ✅ (460) | ✅ (459) | ✅ (458) | ✅ (457) | ✅ (455) | ✅ (450) | ✅ (453) |
| `Cosmetics/Rossmann` | ✅ (9,092) | ✅ (9,100) | ✅ (9,109) | ✅ (9,095) | ✅ (9,109) | ✅ (9,074) | ✅ (9,080) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (63) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (67) | ✅ (67) | ✅ (69) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `PersonalEffects/AtasunOptik` | ✅ (168) | ✅ (169) | ✅ (169) | ✅ (171) | ✅ (169) | ✅ (169) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (218) | ✅ (230) | ✅ (232) | ✅ (227) | ✅ (218) | ✅ (198) | ✅ (200) |
| `PersonalEffects/Derimod` | ✅ (483) | ✅ (501) | ✅ (497) | ✅ (488) | ✅ (525) | ✅ (521) | ✅ (519) |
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
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Kim` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `06_Health` | `Diagnostic&Surgical Services` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/IETT` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/TUHIM` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-11-25)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `03_Clothing` | `Defacto` | 7,908 | 6,590 | -1,318 | **-16.7%** | ⚠️ Partial Loss |
| `03_Clothing` | `Mudo` | 2,030 | 1,765 | -265 | **-13.1%** | ⚠️ Partial Loss |
| `07_Transport` | `PublicTransportation/Flights/EnuygunDomestic` | 44 | 39 | -5 | **-11.4%** | ⚠️ Partial Loss |

</details>
