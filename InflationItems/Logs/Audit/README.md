# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-11-29` | **Updated At:** `2026-11-29 14:32:57` | **Overall Success:** `104/324` (**32.1%**) | **Total Items Collected:** `319,478`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-11-29) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-11-29`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.06%** today (`1d`), **+0.03%** this week (`7d`), **-0.22%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-11-28` | Weekly (7d)<br>`vs 2026-11-22` | Monthly (30d)<br>`vs 2026-10-30` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.06%** | **+0.03%** | **-0.22%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.06% | +0.03% | -0.22% |
| **Simple Average** *(Carli — equal product weight)* | +0.02% | +0.35% | +0.48% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.05% | -0.13% | -0.56% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Matched Products** *(same item on both dates)* | 279,845 | 255,078 | 229,141 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 42.1% | 42.1% | 40.5% |
| **Subcategory Coverage** *(COICOP subcategories)* | 256/428 (59.8%) | 256/428 (59.8%) | 247/428 (57.7%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.0% Up · 🔻 1.0% Down · ➖ 98.0% Same | 🔺 5.2% Up · 🔻 4.6% Down · ➖ 90.2% Same | 🔺 12.9% Up · 🔻 11.7% Down · ➖ 75.5% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **-0.10%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.42%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.07%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 23/24 | **+0.08%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.32%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-4.43%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 1/31 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/21 | **-0.33%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.32%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 0/35 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/29 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 1/30 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>61.0% wt · 3/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 9/9 | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 39/39 | **+0.00%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.47%**<br><sub>100.0% wt · 35/35 subcats</sub> | **-0.13%**<br><sub>91.0% wt · 33/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 80,450 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 23 / 24 | 95.8% | 132,494 rows | 🟡 **Partial Success** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 1 / 31 | 3.2% | 897 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 21 | 4.8% | 48 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 0 / 35 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 29 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 1 / 30 | 3.3% | 111 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 9 / 9 | 100.0% | 675 rows | 🟢 **Complete (100%)** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 39 / 39 | 100.0% | 101,094 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,603) | ✅ (8,610) | ✅ (8,636) | ✅ (8,610) | ❌ MISSING | ✅ (8,597) | ✅ (8,597) |
| `Arden` | ✅ (3,346) | ✅ (3,346) | ✅ (3,346) | ✅ (3,346) | ❌ MISSING | ✅ (3,348) | ✅ (3,353) |
| `Basdas` | ✅ (2,753) | ✅ (2,761) | ✅ (2,772) | ✅ (2,771) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) |
| `Baskent` | ✅ (100) | ✅ (100) | ✅ (99) | ✅ (94) | ❌ MISSING | ✅ (94) | ✅ (94) |
| `BizimMarket` | ✅ (1,628) | ✅ (1,622) | ✅ (1,608) | ✅ (1,631) | ❌ MISSING | ✅ (1,501) | ✅ (1,482) |
| `Cagri` | ✅ (6,991) | ✅ (6,971) | ✅ (6,990) | ✅ (6,989) | ❌ MISSING | ✅ (7,026) | ✅ (7,123) |
| `CarrefourSA` | ✅ (5,040) | ✅ (4,091) | ✅ (4,862) | ✅ (5,012) | ✅ (4,811) | ✅ (4,944) | ✅ (4,825) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,265) | ✅ (6,385) |
| `Gurmar` | ✅ (3,353) | ✅ (3,352) | ✅ (3,294) | ✅ (3,301) | ✅ (3,225) | ✅ (3,266) | ✅ (3,249) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,164) | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,989) | ✅ (5,050) | ✅ (5,064) | ✅ (5,157) | ❌ MISSING | ✅ (5,181) | ✅ (5,184) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,894) | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,710) | ✅ (2,711) | ✅ (2,707) | ✅ (2,723) | ❌ MISSING | ✅ (2,563) | ✅ (2,722) |
| `Kale` | ✅ (2,974) | ✅ (3,030) | ✅ (2,892) | ✅ (2,974) | ✅ (3,275) | ✅ (2,955) | ✅ (2,907) |
| `Kim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Macrocenter` | ✅ (7,939) | ✅ (7,863) | ✅ (7,598) | ✅ (7,999) | ❌ MISSING | ✅ (7,780) | ✅ (7,710) |
| `Marketzade` | ✅ (2,757) | ✅ (2,757) | ✅ (2,738) | ✅ (2,738) | ❌ MISSING | ✅ (2,747) | ✅ (2,747) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,931) | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,484) | ✅ (5,482) | ✅ (5,511) | ✅ (5,438) | ❌ MISSING | ✅ (5,439) | ✅ (5,484) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING |
| `Sariyer` | ✅ (6,279) | ✅ (6,348) | ✅ (6,333) | ✅ (6,380) | ❌ MISSING | ✅ (6,358) | ✅ (6,309) |
| `Tarım Kredi Kooperatif` | ✅ (199) | ❌ MISSING | ✅ (186) | ✅ (186) | ❌ MISSING | ✅ (186) | ✅ (196) |
| `sehzade` | ✅ (9,198) | ✅ (9,272) | ✅ (9,290) | ✅ (9,318) | ❌ MISSING | ✅ (9,334) | ✅ (9,313) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,689) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING |
| `BirGun` | ❌ MISSING | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (566) | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `TekelList` | ❌ MISSING | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (23/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,286) | ✅ (3,304) | ✅ (3,280) | ✅ (3,299) | ✅ (3,357) | ✅ (3,309) | ✅ (3,286) |
| `Avva` | ✅ (1,546) | ✅ (1,564) | ✅ (1,552) | ✅ (1,557) | ✅ (1,582) | ✅ (1,572) | ✅ (1,552) |
| `Bershka/ProductData` | ✅ (5,201) | ✅ (5,898) | ✅ (5,446) | ✅ (5,493) | ✅ (5,120) | ✅ (5,388) | ✅ (5,434) |
| `Civil` | ✅ (10,341) | ✅ (10,326) | ✅ (9,399) | ✅ (9,505) | ✅ (8,946) | ✅ (8,863) | ✅ (8,683) |
| `Colins` | ✅ (5,888) | ✅ (5,878) | ✅ (5,898) | ✅ (5,957) | ✅ (5,847) | ✅ (5,755) | ✅ (5,718) |
| `Defacto` | ✅ (9,631) | ✅ (9,383) | ✅ (7,908) | ✅ (6,590) | ✅ (6,523) | ✅ (7,882) | ✅ (8,024) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,772) | ✅ (18,956) | ✅ (18,979) | ✅ (18,982) | ✅ (18,552) | ✅ (18,290) | ✅ (18,181) |
| `Koton` | ✅ (31,365) | ✅ (30,891) | ✅ (29,785) | ✅ (29,532) | ✅ (28,627) | ✅ (28,077) | ✅ (25,319) |
| `LCWaikiki` | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) |
| `Loft` | ✅ (4,804) | ✅ (4,865) | ✅ (4,851) | ✅ (4,848) | ✅ (4,831) | ✅ (4,854) | ✅ (4,840) |
| `Lufian` | ✅ (2,439) | ✅ (2,491) | ✅ (2,580) | ✅ (2,644) | ✅ (2,636) | ✅ (2,630) | ✅ (2,672) |
| `Mudo` | ✅ (2,065) | ✅ (1,989) | ✅ (2,030) | ✅ (1,765) | ✅ (1,964) | ✅ (1,771) | ✅ (2,015) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (66) | ❌ MISSING |
| `PullandBear` | ✅ (2,299) | ✅ (2,255) | ✅ (2,381) | ✅ (2,276) | ✅ (2,266) | ✅ (2,054) | ✅ (2,321) |
| `Stradivarius` | ✅ (4,143) | ✅ (4,178) | ✅ (4,199) | ✅ (4,193) | ✅ (3,881) | ✅ (4,007) | ✅ (4,009) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,144) | ✅ (7,148) | ✅ (7,169) | ✅ (7,144) | ✅ (7,148) | ✅ (7,130) | ✅ (7,130) |
| `Zara` | ✅ (6,932) | ✅ (6,955) | ✅ (6,953) | ✅ (6,955) | ✅ (6,679) | ✅ (6,983) | ✅ (6,985) |
| `adL` | ✅ (2,593) | ✅ (2,621) | ✅ (2,620) | ✅ (2,688) | ✅ (2,704) | ✅ (2,734) | ✅ (2,748) |
| `addax` | ✅ (1,635) | ✅ (1,597) | ✅ (1,629) | ✅ (1,673) | ✅ (1,671) | ✅ (1,653) | ✅ (1,653) |
| `beymenclub` | ✅ (1,853) | ✅ (1,854) | ✅ (1,859) | ✅ (1,856) | ✅ (1,859) | ✅ (1,858) | ✅ (1,850) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EPDK` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ✅ (51,425) | ✅ (51,613) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,223) | ✅ (17,218) | ✅ (17,228) | ✅ (17,221) | ✅ (17,563) | ✅ (17,218) | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ISKI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IZSU` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunal` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (1/31 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ✅ (12,543) | ✅ (12,541) | ✅ (12,541) | ✅ (12,540) | ✅ (12,540) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ✅ (31,352) | ✅ (30,941) | ✅ (31,363) | ❌ MISSING | ✅ (31,019) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ✅ (1,348) | ✅ (1,368) | ✅ (1,351) | ✅ (1,347) | ✅ (1,348) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ✅ (1,060) | ✅ (1,061) | ✅ (1,061) | ✅ (1,062) | ✅ (1,063) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ✅ (247) | ✅ (243) | ✅ (249) | ✅ (247) | ✅ (245) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,193) | ✅ (6,562) | ✅ (6,309) | ✅ (6,125) | ✅ (6,456) | ✅ (6,508) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ✅ (1,608) | ✅ (1,608) | ✅ (1,609) | ✅ (1,609) | ✅ (1,610) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ✅ (2,333) | ✅ (2,342) | ✅ (2,347) | ✅ (2,345) | ✅ (2,344) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ✅ (19,053) | ✅ (19,059) | ✅ (19,061) | ✅ (19,063) | ✅ (19,065) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ✅ (5,160) | ✅ (5,161) | ✅ (5,161) | ✅ (5,164) | ✅ (5,167) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ✅ (1,623) | ✅ (1,631) | ✅ (1,631) | ✅ (1,631) | ✅ (1,654) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ✅ (666) | ✅ (667) | ✅ (668) | ✅ (677) | ✅ (677) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ✅ (8,347) | ✅ (8,360) | ✅ (8,370) | ✅ (8,370) | ✅ (8,366) | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (885) | ✅ (897) |
| `HomeGoods/Armut` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) | ✅ (1,450) | ✅ (1,451) | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ✅ (1,178) | ✅ (1,188) | ✅ (1,182) | ✅ (1,172) | ✅ (1,148) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ✅ (4,471) | ✅ (4,452) | ✅ (4,484) | ✅ (4,406) | ✅ (4,362) | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ✅ (19,923) | ✅ (19,888) | ✅ (19,864) | ✅ (19,875) | ✅ (19,874) | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ✅ (1,306) | ✅ (1,306) | ✅ (1,306) | ✅ (1,300) | ✅ (1,303) | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ✅ (20,207) | ✅ (20,205) | ✅ (20,157) | ✅ (20,354) | ✅ (20,511) | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ✅ (1,795) | ✅ (1,861) | ✅ (1,787) | ✅ (1,880) | ✅ (1,930) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ✅ (3,624) | ✅ (3,634) | ✅ (3,702) | ✅ (3,660) | ✅ (3,605) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ✅ (492) | ✅ (497) | ✅ (500) | ✅ (501) | ✅ (499) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ✅ (584) | ✅ (559) | ✅ (534) | ✅ (522) | ✅ (513) | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ✅ (25,641) | ✅ (25,924) | ✅ (25,851) | ✅ (28,500) | ✅ (28,769) | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ✅ (3,468) | ✅ (3,464) | ✅ (3,463) | ✅ (3,450) | ✅ (3,439) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/21 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Armut` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ✅ (563) | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (564) | ❌ MISSING |
| `Diagnostic&Surgical Services` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) |
| `GozumOptik` | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING |
| `Lensci` | ❌ MISSING | ✅ (61) | ✅ (62) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ✅ (658) | ✅ (664) | ✅ (664) | ✅ (664) | ✅ (663) | ❌ MISSING |
| `Poylin` | ❌ MISSING | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `ido_org` | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING |


</details>

<details><summary><b>📂 07_Transport — 7-Day CSV Matrix (0/35 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (46) | ✅ (40) | ✅ (44) | ✅ (39) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (3) | ✅ (8) | ✅ (10) | ✅ (16) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (50) | ✅ (50) | ✅ (49) | ✅ (48) | ✅ (50) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (86) | ✅ (86) | ✅ (87) | ✅ (85) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (30) | ✅ (30) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/29 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Apple` | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Beymen` | ❌ MISSING | ❌ MISSING | ✅ (11,705) | ✅ (11,818) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (1,581) | ✅ (1,569) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GAIN` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ✅ (4,469) | ✅ (4,469) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Huawei` | ❌ MISSING | ❌ MISSING | ✅ (586) | ✅ (584) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MUBI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milleni` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Netflix` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ✅ (1,291) | ✅ (1,283) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Samsung` | ❌ MISSING | ❌ MISSING | ✅ (349) | ✅ (363) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Spotify` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Superonline` | ❌ MISSING | ❌ MISSING | ✅ (140) | ✅ (140) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tabii` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ✅ (427) | ✅ (428) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ✅ (228) | ✅ (228) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ✅ (553) | ✅ (553) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Avansas` | ❌ MISSING | ❌ MISSING | ✅ (496) | ✅ (498) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ✅ (985) | ✅ (1,093) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (97,431) | ✅ (97,844) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ✅ (3,019) | ✅ (3,041) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ✅ (1,692) | ✅ (1,685) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ✅ (253) | ✅ (254) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ✅ (1,049) | ✅ (992) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IVHO` | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jolly` | ❌ MISSING | ❌ MISSING | ✅ (646) | ✅ (619) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KidZania` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MACFit` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (58) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Nezih` | ❌ MISSING | ❌ MISSING | ✅ (12,237) | ✅ (12,273) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petchef` | ❌ MISSING | ❌ MISSING | ✅ (345) | ✅ (344) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ✅ (8,898) | ✅ (8,917) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ✅ (3,075) | ✅ (3,068) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SPX` | ❌ MISSING | ❌ MISSING | ✅ (1,244) | ✅ (1,252) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Sportive` | ❌ MISSING | ❌ MISSING | ✅ (1,345) | ✅ (1,349) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ✅ (220) | ✅ (223) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ✅ (10,081) | ✅ (10,078) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VetArt` | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ✅ (4,682) | ✅ (4,682) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (610) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Primary_Education` | ✅ (44) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |


</details>

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (206) | ✅ (200) | ✅ (201) | ✅ (198) | ✅ (199) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (486) | ✅ (478) | ✅ (483) | ✅ (497) | ✅ (472) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (167) | ✅ (168) | ✅ (169) | ✅ (166) | ✅ (175) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (31) | ✅ (29) | ✅ (32) | ✅ (30) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (22) | ✅ (22) | ✅ (21) | ✅ (24) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (75) | ✅ (75) | ✅ (74) | ✅ (73) | ✅ (69) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (490) | ✅ (490) | ✅ (491) | ✅ (497) | ✅ (492) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (487) | ✅ (487) | ✅ (487) | ✅ (493) | ✅ (488) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (49) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (143) | ✅ (143) | ✅ (141) | ✅ (145) | ✅ (143) | ❌ MISSING | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (98) | ✅ (96) | ✅ (97) | ✅ (96) | ✅ (92) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (58) | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (18) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (52) | ✅ (74) | ✅ (50) | ✅ (51) | ✅ (45) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (99) | ✅ (107) | ✅ (101) | ✅ (108) | ✅ (101) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (87) | ✅ (86) | ✅ (89) | ✅ (87) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (9/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (39/39 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (494) | ✅ (486) | ✅ (494) | ✅ (495) | ✅ (492) | ✅ (497) | ✅ (486) |
| `Cosmetics/BeymenBeauty` | ✅ (19,382) | ✅ (19,514) | ✅ (19,506) | ✅ (19,552) | ✅ (19,560) | ✅ (19,499) | ✅ (19,369) |
| `Cosmetics/Dermoeczanem` | ✅ (11,221) | ✅ (11,252) | ✅ (11,262) | ✅ (11,266) | ✅ (11,273) | ✅ (11,276) | ✅ (11,275) |
| `Cosmetics/Dermomarket` | ✅ (12,644) | ✅ (12,751) | ✅ (12,720) | ✅ (12,699) | ✅ (12,676) | ✅ (12,666) | ✅ (12,642) |
| `Cosmetics/Eveshop` | ✅ (8,226) | ✅ (8,226) | ✅ (8,248) | ✅ (8,263) | ✅ (8,270) | ✅ (8,282) | ✅ (8,282) |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) |
| `Cosmetics/GoldenRose` | ✅ (1,942) | ✅ (1,942) | ✅ (1,941) | ✅ (1,941) | ✅ (1,941) | ✅ (1,940) | ✅ (1,940) |
| `Cosmetics/Gratis` | ✅ (13,202) | ✅ (13,358) | ✅ (13,254) | ✅ (12,326) | ✅ (13,347) | ✅ (13,362) | ✅ (13,361) |
| `Cosmetics/Kozmela` | ✅ (7,819) | ✅ (7,841) | ✅ (7,827) | ✅ (7,785) | ✅ (7,905) | ✅ (7,933) | ✅ (7,933) |
| `Cosmetics/LOccitane` | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (442) |
| `Cosmetics/M&S` | ✅ (81) | ✅ (80) | ✅ (82) | ✅ (93) | ✅ (88) | ✅ (86) | ✅ (84) |
| `Cosmetics/Pazarium` | ✅ (457) | ✅ (455) | ✅ (450) | ✅ (453) | ✅ (451) | ✅ (456) | ✅ (452) |
| `Cosmetics/Rossmann` | ✅ (9,095) | ✅ (9,109) | ✅ (9,074) | ✅ (9,080) | ✅ (9,101) | ✅ (9,294) | ✅ (9,302) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,269) | ✅ (1,269) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (61) | ✅ (67) | ✅ (67) | ✅ (69) | ✅ (67) | ✅ (67) | ✅ (66) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `PersonalEffects/AtasunOptik` | ✅ (171) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (227) | ✅ (218) | ✅ (198) | ✅ (200) | ✅ (183) | ✅ (179) | ✅ (176) |
| `PersonalEffects/Derimod` | ✅ (488) | ✅ (525) | ✅ (521) | ✅ (519) | ✅ (519) | ✅ (506) | ✅ (505) |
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
| `01_Food` | `Pazarama` | ❌ MISSING |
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
| `03_Clothing` | `Pazarama` | ❌ MISSING |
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
| `06_Health` | `AduHastanesi` | ❌ MISSING |
| `06_Health` | `AntalyaDisKlinik` | ❌ MISSING |
| `06_Health` | `Armut` | ❌ MISSING |
| `06_Health` | `Baymedikal` | ❌ MISSING |
| `06_Health` | `Diagnostic&Surgical Services` | ❌ MISSING |
| `06_Health` | `Fizyoterapistimiz` | ❌ MISSING |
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

</details>


---

### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `2026-11-28`.
