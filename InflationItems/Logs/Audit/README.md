# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-01` | **Updated At:** `2026-12-01 12:18:39` | **Overall Success:** `25/323` (**7.7%**) | **Total Items Collected:** `73,060`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-01) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-01`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.37%** today (`1d`), **+0.31%** this week (`7d`), **+1.55%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-11-30` | Weekly (7d)<br>`vs 2026-11-24` | Monthly (30d)<br>`vs 2026-11-01` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.37%** | **+0.31%** | **+1.55%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.37% | +0.31% | +1.55% |
| **Simple Average** *(Carli — equal product weight)* | +0.55% | +0.72% | +2.53% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.49% | +0.60% | +1.30% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Matched Products** *(same item on both dates)* | 65,977 | 61,972 | 60,226 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 24.9% | 24.5% | 24.4% |
| **Subcategory Coverage** *(COICOP subcategories)* | 134/428 (31.3%) | 133/428 (31.1%) | 130/428 (30.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 3.1% Up · 🔻 1.3% Down · ➖ 95.6% Same | 🔺 6.1% Up · 🔻 3.7% Down · ➖ 90.3% Same | 🔺 19.3% Up · 🔻 5.9% Down · ➖ 74.8% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 16/24 | **+0.39%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.33%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.55%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/20 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 0/31 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 0/21 | N/A<br><sub>0.0% wt · 0/19 subcats</sub> | N/A<br><sub>0.0% wt · 0/19 subcats</sub> | N/A<br><sub>0.0% wt · 0/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 0/35 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/29 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/30 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 9/9 | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.00%**<br><sub>6.9% wt · 3/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/39 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 16 / 24 | 66.7% | 72,385 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 20 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 0 / 31 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 0 / 35 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 29 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 0 / 30 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 9 / 9 | 100.0% | 675 rows | 🟢 **Complete (100%)** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 39 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (16/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,636) | ✅ (8,610) | ❌ MISSING | ✅ (8,597) | ✅ (8,597) | ✅ (8,596) | ✅ (8,612) |
| `Arden` | ✅ (3,346) | ✅ (3,346) | ❌ MISSING | ✅ (3,348) | ✅ (3,353) | ✅ (3,353) | ✅ (3,353) |
| `Basdas` | ✅ (2,772) | ✅ (2,771) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) | ✅ (2,771) |
| `Baskent` | ✅ (99) | ✅ (94) | ❌ MISSING | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (93) |
| `BizimMarket` | ✅ (1,608) | ✅ (1,631) | ❌ MISSING | ✅ (1,501) | ✅ (1,482) | ✅ (1,457) | ✅ (1,484) |
| `Cagri` | ✅ (6,990) | ✅ (6,989) | ❌ MISSING | ✅ (7,026) | ✅ (7,123) | ✅ (7,024) | ✅ (7,010) |
| `CarrefourSA` | ✅ (4,862) | ✅ (5,012) | ✅ (4,811) | ✅ (4,944) | ✅ (4,825) | ✅ (4,761) | ✅ (4,502) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,265) | ✅ (6,385) | ✅ (6,375) | ❌ MISSING |
| `Gurmar` | ✅ (3,294) | ✅ (3,301) | ✅ (3,225) | ✅ (3,266) | ✅ (3,249) | ✅ (3,301) | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ✅ (1,164) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (5,064) | ✅ (5,157) | ❌ MISSING | ✅ (5,181) | ✅ (5,184) | ✅ (5,146) | ✅ (5,156) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ✅ (5,894) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,707) | ✅ (2,723) | ❌ MISSING | ✅ (2,563) | ✅ (2,722) | ✅ (2,713) | ✅ (2,440) |
| `Kale` | ✅ (2,892) | ✅ (2,974) | ✅ (3,275) | ✅ (2,955) | ✅ (2,907) | ✅ (2,953) | ✅ (3,000) |
| `Kim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,210) | ✅ (2,220) |
| `Macrocenter` | ✅ (7,598) | ✅ (7,999) | ❌ MISSING | ✅ (7,780) | ✅ (7,710) | ✅ (7,445) | ✅ (7,978) |
| `Marketzade` | ✅ (2,738) | ✅ (2,738) | ❌ MISSING | ✅ (2,747) | ✅ (2,747) | ✅ (2,747) | ✅ (2,735) |
| `Migros` | ❌ MISSING | ❌ MISSING | ✅ (7,931) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,511) | ✅ (5,438) | ❌ MISSING | ✅ (5,439) | ✅ (5,484) | ✅ (5,491) | ✅ (5,496) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Sariyer` | ✅ (6,333) | ✅ (6,380) | ❌ MISSING | ✅ (6,358) | ✅ (6,309) | ✅ (6,239) | ✅ (6,259) |
| `Tarım Kredi Kooperatif` | ✅ (186) | ✅ (186) | ❌ MISSING | ✅ (186) | ✅ (196) | ✅ (196) | ❌ MISSING |
| `sehzade` | ✅ (9,290) | ✅ (9,318) | ❌ MISSING | ✅ (9,334) | ✅ (9,313) | ✅ (9,275) | ✅ (9,276) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ✅ (1,689) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING |
| `BirGun` | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ✅ (87) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (489) | ✅ (488) | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ❌ MISSING |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `TekelList` | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (848) | ✅ (848) | ❌ MISSING |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,280) | ✅ (3,299) | ✅ (3,357) | ✅ (3,309) | ✅ (3,286) | ✅ (3,265) | ❌ MISSING |
| `Avva` | ✅ (1,552) | ✅ (1,557) | ✅ (1,582) | ✅ (1,572) | ✅ (1,552) | ✅ (1,543) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,446) | ✅ (5,493) | ✅ (5,120) | ✅ (5,388) | ✅ (5,434) | ✅ (5,427) | ❌ MISSING |
| `Civil` | ✅ (9,399) | ✅ (9,505) | ✅ (8,946) | ✅ (8,863) | ✅ (8,683) | ✅ (8,643) | ❌ MISSING |
| `Colins` | ✅ (5,898) | ✅ (5,957) | ✅ (5,847) | ✅ (5,755) | ✅ (5,718) | ✅ (5,601) | ❌ MISSING |
| `Defacto` | ✅ (7,908) | ✅ (6,590) | ✅ (6,523) | ✅ (7,882) | ✅ (8,024) | ✅ (7,891) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (18,979) | ✅ (18,982) | ✅ (18,552) | ✅ (18,290) | ✅ (18,181) | ✅ (17,937) | ❌ MISSING |
| `Koton` | ✅ (29,785) | ✅ (29,532) | ✅ (28,627) | ✅ (28,077) | ✅ (25,319) | ✅ (24,587) | ❌ MISSING |
| `LCWaikiki` | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ❌ MISSING |
| `Loft` | ✅ (4,851) | ✅ (4,848) | ✅ (4,831) | ✅ (4,854) | ✅ (4,840) | ✅ (4,805) | ❌ MISSING |
| `Lufian` | ✅ (2,580) | ✅ (2,644) | ✅ (2,636) | ✅ (2,630) | ✅ (2,672) | ✅ (2,636) | ❌ MISSING |
| `Mudo` | ✅ (2,030) | ✅ (1,765) | ✅ (1,964) | ✅ (1,771) | ✅ (2,015) | ✅ (1,708) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (66) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PullandBear` | ✅ (2,381) | ✅ (2,276) | ✅ (2,266) | ✅ (2,054) | ✅ (2,321) | ✅ (2,004) | ❌ MISSING |
| `Stradivarius` | ✅ (4,199) | ✅ (4,193) | ✅ (3,881) | ✅ (4,007) | ✅ (4,009) | ✅ (4,107) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,169) | ✅ (7,144) | ✅ (7,148) | ✅ (7,130) | ✅ (7,130) | ✅ (7,103) | ❌ MISSING |
| `Zara` | ✅ (6,953) | ✅ (6,955) | ✅ (6,679) | ✅ (6,983) | ✅ (6,985) | ✅ (6,976) | ❌ MISSING |
| `adL` | ✅ (2,620) | ✅ (2,688) | ✅ (2,704) | ✅ (2,734) | ✅ (2,748) | ✅ (2,755) | ❌ MISSING |
| `addax` | ✅ (1,629) | ✅ (1,673) | ✅ (1,671) | ✅ (1,653) | ✅ (1,653) | ✅ (1,653) | ❌ MISSING |
| `beymenclub` | ✅ (1,859) | ✅ (1,856) | ✅ (1,859) | ✅ (1,858) | ✅ (1,850) | ✅ (1,861) | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/20 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `EPDK` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ✅ (51,425) | ✅ (51,613) | ❌ MISSING | ❌ MISSING | ✅ (51,457) | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,228) | ✅ (17,221) | ✅ (17,563) | ✅ (17,218) | ✅ (17,139) | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `ISKI` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `IZSU` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ❌ MISSING | ❌ MISSING |
| `Odunal` | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `Tetik` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,541) | ✅ (12,541) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (30,941) | ✅ (31,363) | ❌ MISSING | ✅ (31,019) | ✅ (31,140) | ✅ (31,121) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,368) | ✅ (1,351) | ✅ (1,347) | ✅ (1,348) | ✅ (1,347) | ✅ (1,344) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,061) | ✅ (1,061) | ✅ (1,062) | ✅ (1,063) | ✅ (1,068) | ✅ (1,068) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (243) | ✅ (249) | ✅ (247) | ✅ (245) | ✅ (246) | ✅ (250) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,309) | ✅ (6,125) | ✅ (6,456) | ✅ (6,508) | ✅ (6,481) | ✅ (6,687) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,608) | ✅ (1,609) | ✅ (1,609) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,342) | ✅ (2,347) | ✅ (2,345) | ✅ (2,344) | ✅ (2,346) | ✅ (2,346) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,059) | ✅ (19,061) | ✅ (19,063) | ✅ (19,065) | ✅ (19,065) | ✅ (19,065) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,161) | ✅ (5,161) | ✅ (5,164) | ✅ (5,167) | ✅ (5,170) | ✅ (5,170) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,631) | ✅ (1,631) | ✅ (1,631) | ✅ (1,654) | ✅ (1,654) | ✅ (1,654) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (667) | ✅ (668) | ✅ (677) | ✅ (677) | ✅ (678) | ✅ (678) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,360) | ✅ (8,370) | ✅ (8,370) | ✅ (8,366) | ✅ (8,365) | ✅ (8,358) | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (885) | ✅ (897) | ✅ (897) | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,451) | ✅ (1,451) | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) | ✅ (1,451) | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (1,188) | ✅ (1,182) | ✅ (1,172) | ✅ (1,148) | ✅ (1,141) | ✅ (1,097) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,452) | ✅ (4,484) | ✅ (4,406) | ✅ (4,362) | ✅ (4,552) | ✅ (4,512) | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (19,888) | ✅ (19,864) | ✅ (19,875) | ✅ (19,874) | ✅ (19,874) | ✅ (19,874) | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,306) | ✅ (1,306) | ✅ (1,300) | ✅ (1,303) | ✅ (1,303) | ✅ (1,303) | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (20,205) | ✅ (20,157) | ✅ (20,354) | ✅ (20,511) | ✅ (20,124) | ✅ (19,939) | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,861) | ✅ (1,787) | ✅ (1,880) | ✅ (1,930) | ✅ (1,903) | ✅ (1,871) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,634) | ✅ (3,702) | ✅ (3,660) | ✅ (3,605) | ✅ (3,610) | ✅ (3,440) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (497) | ✅ (500) | ✅ (501) | ✅ (499) | ✅ (494) | ✅ (488) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (559) | ✅ (534) | ✅ (522) | ✅ (513) | ✅ (518) | ✅ (507) | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (25,924) | ✅ (25,851) | ✅ (28,500) | ✅ (28,769) | ✅ (28,763) | ✅ (28,761) | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,464) | ✅ (3,463) | ✅ (3,450) | ✅ (3,439) | ✅ (3,442) | ✅ (3,435) | ❌ MISSING |


</details>

<details><summary><b>📂 06_Health — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (565) | ✅ (565) | ❌ MISSING |
| `Diagnostic&Surgical Services` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (32) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ❌ MISSING |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ❌ MISSING |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING |
| `Lensci` | ✅ (62) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ✅ (664) | ✅ (664) | ✅ (664) | ✅ (663) | ✅ (663) | ✅ (663) | ❌ MISSING |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING |


</details>

<details><summary><b>📂 07_Transport — 7-Day CSV Matrix (0/35 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ❌ MISSING | ✅ (1,879) | ✅ (1,879) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ❌ MISSING | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ✅ (246) | ✅ (246) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (44) | ✅ (39) | ✅ (32) | ❌ MISSING | ✅ (41) | ✅ (38) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (10) | ✅ (16) | ✅ (13) | ❌ MISSING | ✅ (4) | ✅ (7) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ❌ MISSING | ✅ (64) | ✅ (64) | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (49) | ✅ (48) | ✅ (50) | ❌ MISSING | ✅ (50) | ✅ (50) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (86) | ✅ (87) | ✅ (85) | ❌ MISSING | ✅ (91) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (33) | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/29 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Apple` | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Beymen` | ✅ (11,705) | ✅ (11,818) | ❌ MISSING | ❌ MISSING | ✅ (11,897) | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (1,581) | ✅ (1,569) | ❌ MISSING | ❌ MISSING | ✅ (1,599) | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `GAIN` | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ✅ (4,469) | ✅ (4,469) | ❌ MISSING | ❌ MISSING | ✅ (4,470) | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Huawei` | ✅ (586) | ✅ (584) | ❌ MISSING | ❌ MISSING | ✅ (584) | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `MUBI` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Milleni` | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Netflix` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,291) | ✅ (1,283) | ❌ MISSING | ❌ MISSING | ✅ (1,278) | ❌ MISSING | ❌ MISSING |
| `Samsung` | ✅ (349) | ✅ (363) | ❌ MISSING | ❌ MISSING | ✅ (307) | ❌ MISSING | ❌ MISSING |
| `Spotify` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Superonline` | ✅ (140) | ✅ (140) | ❌ MISSING | ❌ MISSING | ✅ (140) | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Tabii` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ✅ (427) | ✅ (428) | ❌ MISSING | ❌ MISSING | ✅ (428) | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ✅ (228) | ✅ (228) | ❌ MISSING | ❌ MISSING | ✅ (228) | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ✅ (111) | ✅ (111) | ❌ MISSING | ❌ MISSING | ✅ (111) | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ✅ (553) | ✅ (553) | ❌ MISSING | ❌ MISSING | ✅ (551) | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/30 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `Avansas` | ✅ (496) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ✅ (985) | ✅ (1,093) | ❌ MISSING | ❌ MISSING | ✅ (1,935) | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (97,431) | ✅ (97,844) | ❌ MISSING | ❌ MISSING | ✅ (103,018) | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ✅ (3,019) | ✅ (3,041) | ❌ MISSING | ❌ MISSING | ✅ (3,053) | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (28) | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ✅ (1,692) | ✅ (1,685) | ❌ MISSING | ❌ MISSING | ✅ (1,730) | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ✅ (253) | ✅ (254) | ❌ MISSING | ❌ MISSING | ✅ (267) | ❌ MISSING | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) | ✅ (111) | ❌ MISSING |
| `Grupanya` | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ✅ (1,049) | ✅ (992) | ❌ MISSING | ❌ MISSING | ✅ (991) | ❌ MISSING | ❌ MISSING |
| `IVHO` | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ❌ MISSING | ❌ MISSING |
| `Jolly` | ✅ (646) | ✅ (619) | ❌ MISSING | ❌ MISSING | ✅ (590) | ❌ MISSING | ❌ MISSING |
| `KidZania` | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `MACFit` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ✅ (59) | ✅ (58) | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `Nezih` | ✅ (12,237) | ✅ (12,273) | ❌ MISSING | ❌ MISSING | ✅ (12,230) | ❌ MISSING | ❌ MISSING |
| `Petchef` | ✅ (345) | ✅ (344) | ❌ MISSING | ❌ MISSING | ✅ (350) | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ✅ (8,898) | ✅ (8,917) | ❌ MISSING | ❌ MISSING | ✅ (8,925) | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ✅ (3,075) | ✅ (3,068) | ❌ MISSING | ❌ MISSING | ✅ (3,001) | ❌ MISSING | ❌ MISSING |
| `SPX` | ✅ (1,244) | ✅ (1,252) | ❌ MISSING | ❌ MISSING | ✅ (1,373) | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `Sportive` | ✅ (1,345) | ✅ (1,349) | ❌ MISSING | ❌ MISSING | ✅ (1,340) | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ✅ (220) | ✅ (223) | ❌ MISSING | ❌ MISSING | ✅ (222) | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ✅ (10,081) | ✅ (10,078) | ❌ MISSING | ❌ MISSING | ✅ (10,078) | ❌ MISSING | ❌ MISSING |
| `VetArt` | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,682) | ✅ (4,682) | ❌ MISSING | ❌ MISSING | ✅ (4,682) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ❌ MISSING |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ❌ MISSING |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ❌ MISSING |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Primary_Education` | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ❌ MISSING |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ❌ MISSING |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |


</details>

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (201) | ✅ (198) | ✅ (199) | ❌ MISSING | ✅ (198) | ✅ (199) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (483) | ✅ (497) | ✅ (472) | ❌ MISSING | ✅ (471) | ✅ (475) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (169) | ✅ (166) | ✅ (175) | ❌ MISSING | ✅ (167) | ✅ (164) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (32) | ✅ (30) | ✅ (32) | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (21) | ✅ (24) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (19) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (74) | ✅ (73) | ✅ (69) | ❌ MISSING | ✅ (70) | ✅ (72) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (491) | ✅ (497) | ✅ (492) | ❌ MISSING | ✅ (487) | ✅ (490) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (487) | ✅ (493) | ✅ (488) | ❌ MISSING | ✅ (488) | ✅ (486) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (49) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (141) | ✅ (145) | ✅ (143) | ❌ MISSING | ✅ (144) | ✅ (148) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (97) | ✅ (96) | ✅ (92) | ❌ MISSING | ✅ (109) | ✅ (97) | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (58) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (33) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (50) | ✅ (51) | ✅ (45) | ❌ MISSING | ✅ (48) | ✅ (52) | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (101) | ✅ (108) | ✅ (101) | ❌ MISSING | ✅ (103) | ✅ (108) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (86) | ✅ (89) | ✅ (87) | ❌ MISSING | ✅ (88) | ✅ (88) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (9/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ❌ MISSING | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/39 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (494) | ✅ (495) | ✅ (492) | ✅ (497) | ✅ (486) | ✅ (498) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,506) | ✅ (19,552) | ✅ (19,560) | ✅ (19,499) | ✅ (19,369) | ✅ (19,151) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,262) | ✅ (11,266) | ✅ (11,273) | ✅ (11,276) | ✅ (11,275) | ✅ (11,276) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,720) | ✅ (12,699) | ✅ (12,676) | ✅ (12,666) | ✅ (12,642) | ✅ (12,486) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,248) | ✅ (8,263) | ✅ (8,270) | ✅ (8,282) | ✅ (8,282) | ✅ (8,283) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,941) | ✅ (1,941) | ✅ (1,941) | ✅ (1,940) | ✅ (1,940) | ✅ (1,940) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (13,254) | ✅ (12,326) | ✅ (13,347) | ✅ (13,362) | ✅ (13,361) | ✅ (13,361) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (7,827) | ✅ (7,785) | ✅ (7,905) | ✅ (7,933) | ✅ (7,933) | ✅ (7,933) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (442) | ✅ (442) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (82) | ✅ (93) | ✅ (88) | ✅ (86) | ✅ (84) | ✅ (80) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (450) | ✅ (453) | ✅ (451) | ✅ (456) | ✅ (452) | ✅ (447) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,074) | ✅ (9,080) | ✅ (9,101) | ✅ (9,294) | ✅ (9,302) | ✅ (9,281) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,269) | ✅ (1,269) | ✅ (1,272) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (67) | ✅ (69) | ✅ (67) | ✅ (67) | ✅ (66) | ✅ (66) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (169) | ✅ (168) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (198) | ✅ (200) | ✅ (183) | ✅ (179) | ✅ (176) | ✅ (176) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (521) | ✅ (519) | ✅ (519) | ✅ (506) | ✅ (505) | ✅ (500) | ❌ MISSING |
| `Services/AutoExpertise` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Services/DiyanetHac` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Services/Dynobil` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Services/IstanbulBarosu` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Services/Legal` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Services/Mediation` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Services/Notary` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Services/NotaryRealEstate` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Services/NotaryVehicle` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING |
| `Services/Tuvturk` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Services/ValuablePapers` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |


</details>


---

<details><summary><b>⚠️ 4. Sources Missing Data Today (Click to expand)</b></summary>


| Category | Scraper / Store | Status |
| :--- | :--- | :---: |
| `01_Food` | `Getir` | ❌ MISSING |
| `01_Food` | `Gurmar` | ❌ MISSING |
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `Pazarama` | ❌ MISSING |
| `01_Food` | `Tarım Kredi Kooperatif` | ❌ MISSING |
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
| `06_Health` | `AduHastanesi` | ❌ MISSING |
| `06_Health` | `AntalyaDisKlinik` | ❌ MISSING |
| `06_Health` | `Armut` | ❌ MISSING |
| `06_Health` | `Baymedikal` | ❌ MISSING |
| `06_Health` | `Diagnostic&Surgical Services` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-11-30)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Ideal` | 2,713 | 2,440 | -273 | **-10.1%** | ⚠️ Partial Loss |

</details>
