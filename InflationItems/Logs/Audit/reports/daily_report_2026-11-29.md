# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-11-29` | **Updated At:** `2026-11-30 04:51:20` | **Overall Success:** `314/324` (**96.9%**) | **Total Items Collected:** `800,085`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-11-29) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-11-29`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.01%** today (`1d`), **-0.21%** this week (`7d`), **+0.15%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-11-28` | Weekly (7d)<br>`vs 2026-11-22` | Monthly (30d)<br>`vs 2026-10-30` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.01%** | **-0.21%** | **+0.15%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.03% | -0.24% | +0.14% |
| **Simple Average** *(Carli — equal product weight)* | +0.04% | -0.29% | -0.09% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.01% | -0.64% | -1.25% |
| **Rent Only** *(Housing `0411`)* | +0.18% | +0.50% | +4.17% |
| **Matched Products** *(same item on both dates)* | 575,186 | 578,750 | 490,077 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 71.2% | 95.5% | 87.6% |
| **Subcategory Coverage** *(COICOP subcategories)* | 366/428 (85.5%) | 414/428 (96.7%) | 379/428 (88.6%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 0.9% Up · 🔻 0.6% Down · ➖ 98.5% Same | 🔺 4.3% Up · 🔻 6.0% Down · ➖ 89.7% Same | 🔺 13.6% Up · 🔻 14.3% Down · ➖ 72.1% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **-0.10%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.42%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.07%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.47%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.54%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 23/24 | **+0.06%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.36%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-4.44%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 21/21 | **+0.11%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+0.30%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+4.12%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 31/31 | **+0.04%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-2.43%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-2.95%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/21 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.35%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 34/35 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | **-0.38%**<br><sub>94.3% wt · 29/34 subcats</sub> | **+0.07%**<br><sub>73.9% wt · 21/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 29/29 | **-0.18%**<br><sub>100.0% wt · 11/11 subcats</sub> | **-0.48%**<br><sub>100.0% wt · 11/11 subcats</sub> | **-1.58%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 30/30 | **+0.00%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.38%**<br><sub>33.7% wt · 17/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>61.0% wt · 3/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | **+0.00%**<br><sub>76.7% wt · 19/20 subcats</sub> | **+0.03%**<br><sub>76.7% wt · 14/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 9/9 | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 39/39 | **+0.00%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.46%**<br><sub>100.0% wt · 35/35 subcats</sub> | **-0.14%**<br><sub>91.0% wt · 33/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 80,450 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,082 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 23 / 24 | 95.8% | 132,494 rows | 🟡 **Partial Success** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 21 / 21 | 100.0% | 69,172 rows | 🟢 **Complete (100%)** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 31 / 31 | 100.0% | 181,991 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 21 | 95.2% | 23,904 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 34 / 35 | 97.1% | 21,622 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 29 / 29 | 100.0% | 22,249 rows | 🟢 **Complete (100%)** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 30 / 30 | 100.0% | 155,568 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,075 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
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

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `AydinHavadisleri` | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ❌ MISSING | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (566) | ✅ (566) |
| `Butikicki` | ❌ MISSING | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) |
| `EnUcuzFiyatlari` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (489) |
| `KarekodMetro` | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) |
| `KarekodSigara` | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) |
| `MilliGazete` | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `PiyasaDetay` | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ❌ MISSING | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (848) |
| `WOWTURKEY` | ❌ MISSING | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |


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

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (21/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `EPDK` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ✅ (51,425) | ✅ (51,613) | ❌ MISSING | ❌ MISSING | ✅ (51,457) |
| `Hepsiemlak` | ✅ (17,223) | ✅ (17,218) | ✅ (17,228) | ✅ (17,221) | ✅ (17,563) | ✅ (17,218) | ✅ (17,139) |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `ISKI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `IZSU` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) |
| `Odunal` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) |
| `TKI` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) |
| `Tetik` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ✅ (12,543) | ✅ (12,541) | ✅ (12,541) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ✅ (31,352) | ✅ (30,941) | ✅ (31,363) | ❌ MISSING | ✅ (31,019) | ✅ (31,140) |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ✅ (1,348) | ✅ (1,368) | ✅ (1,351) | ✅ (1,347) | ✅ (1,348) | ✅ (1,347) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ✅ (1,060) | ✅ (1,061) | ✅ (1,061) | ✅ (1,062) | ✅ (1,063) | ✅ (1,068) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ✅ (247) | ✅ (243) | ✅ (249) | ✅ (247) | ✅ (245) | ✅ (246) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,193) | ✅ (6,562) | ✅ (6,309) | ✅ (6,125) | ✅ (6,456) | ✅ (6,508) | ✅ (6,481) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ✅ (1,608) | ✅ (1,608) | ✅ (1,609) | ✅ (1,609) | ✅ (1,610) | ✅ (1,610) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ✅ (2,333) | ✅ (2,342) | ✅ (2,347) | ✅ (2,345) | ✅ (2,344) | ✅ (2,346) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ✅ (19,053) | ✅ (19,059) | ✅ (19,061) | ✅ (19,063) | ✅ (19,065) | ✅ (19,065) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ✅ (5,160) | ✅ (5,161) | ✅ (5,161) | ✅ (5,164) | ✅ (5,167) | ✅ (5,170) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ✅ (1,623) | ✅ (1,631) | ✅ (1,631) | ✅ (1,631) | ✅ (1,654) | ✅ (1,654) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ✅ (666) | ✅ (667) | ✅ (668) | ✅ (677) | ✅ (677) | ✅ (678) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ✅ (8,347) | ✅ (8,360) | ✅ (8,370) | ✅ (8,370) | ✅ (8,366) | ✅ (8,365) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (885) | ✅ (897) |
| `HomeGoods/Armut` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) |
| `HomeGoods/Chakra` | ❌ MISSING | ✅ (1,178) | ✅ (1,188) | ✅ (1,182) | ✅ (1,172) | ✅ (1,148) | ✅ (1,141) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ✅ (4,471) | ✅ (4,452) | ✅ (4,484) | ✅ (4,406) | ✅ (4,362) | ✅ (4,552) |
| `HomeGoods/Ikea` | ❌ MISSING | ✅ (19,923) | ✅ (19,888) | ✅ (19,864) | ✅ (19,875) | ✅ (19,874) | ✅ (19,874) |
| `HomeGoods/Istikbal` | ❌ MISSING | ✅ (1,306) | ✅ (1,306) | ✅ (1,306) | ✅ (1,300) | ✅ (1,303) | ✅ (1,303) |
| `HomeGoods/Karaca` | ❌ MISSING | ✅ (20,207) | ✅ (20,205) | ✅ (20,157) | ✅ (20,354) | ✅ (20,511) | ✅ (20,124) |
| `HomeGoods/LCW Home` | ❌ MISSING | ✅ (1,795) | ✅ (1,861) | ✅ (1,787) | ✅ (1,880) | ✅ (1,930) | ✅ (1,903) |
| `HomeGoods/MadameCoco` | ❌ MISSING | ✅ (3,624) | ✅ (3,634) | ✅ (3,702) | ✅ (3,660) | ✅ (3,605) | ✅ (3,610) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ✅ (492) | ✅ (497) | ✅ (500) | ✅ (501) | ✅ (499) | ✅ (494) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ✅ (584) | ✅ (559) | ✅ (534) | ✅ (522) | ✅ (513) | ✅ (518) |
| `HomeGoods/Vestel` | ❌ MISSING | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) |
| `HomeGoods/Vivense` | ❌ MISSING | ✅ (25,641) | ✅ (25,924) | ✅ (25,851) | ✅ (28,500) | ✅ (28,769) | ✅ (28,763) |
| `HomeGoods/jysk` | ❌ MISSING | ✅ (3,468) | ✅ (3,464) | ✅ (3,463) | ✅ (3,450) | ✅ (3,439) | ✅ (3,442) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/21 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ✅ (563) | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (565) |
| `Diagnostic&Surgical Services` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) |
| `GozumOptik` | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) |
| `LensMarket` | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ❌ MISSING | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) |
| `LensOptikal` | ❌ MISSING | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) |
| `Lensci` | ❌ MISSING | ✅ (61) | ✅ (62) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ✅ (658) | ✅ (664) | ✅ (664) | ✅ (664) | ✅ (663) | ✅ (663) |
| `Poylin` | ❌ MISSING | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) |
| `Selcukecza` | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (34/35 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ❌ MISSING | ✅ (1,879) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ❌ MISSING | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ✅ (246) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (46) | ✅ (40) | ✅ (44) | ✅ (39) | ✅ (32) | ❌ MISSING | ✅ (41) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (3) | ✅ (8) | ✅ (10) | ✅ (16) | ✅ (13) | ❌ MISSING | ✅ (4) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ❌ MISSING | ✅ (64) |
| `VehiclePrices/Arabam` | ✅ (50) | ✅ (50) | ✅ (49) | ✅ (48) | ✅ (50) | ❌ MISSING | ✅ (50) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (86) | ✅ (86) | ✅ (87) | ✅ (85) | ❌ MISSING | ✅ (91) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) |
| `VehiclePrices/Mondial` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (29/29 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Apple` | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Beymen` | ❌ MISSING | ❌ MISSING | ✅ (11,705) | ✅ (11,818) | ❌ MISSING | ❌ MISSING | ✅ (11,897) |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (1,581) | ✅ (1,569) | ❌ MISSING | ❌ MISSING | ✅ (1,599) |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `GAIN` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ✅ (4,469) | ✅ (4,469) | ❌ MISSING | ❌ MISSING | ✅ (4,470) |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `Huawei` | ❌ MISSING | ❌ MISSING | ✅ (586) | ✅ (584) | ❌ MISSING | ❌ MISSING | ✅ (584) |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `MUBI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Milleni` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) |
| `Netflix` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ✅ (1,291) | ✅ (1,283) | ❌ MISSING | ❌ MISSING | ✅ (1,278) |
| `Samsung` | ❌ MISSING | ❌ MISSING | ✅ (349) | ✅ (363) | ❌ MISSING | ❌ MISSING | ✅ (307) |
| `Spotify` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Superonline` | ❌ MISSING | ❌ MISSING | ✅ (140) | ✅ (140) | ❌ MISSING | ❌ MISSING | ✅ (140) |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Tabii` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ✅ (427) | ✅ (428) | ❌ MISSING | ❌ MISSING | ✅ (428) |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ✅ (228) | ✅ (228) | ❌ MISSING | ❌ MISSING | ✅ (228) |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) | ❌ MISSING | ❌ MISSING | ✅ (111) |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ✅ (553) | ✅ (553) | ❌ MISSING | ❌ MISSING | ✅ (551) |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (30/30 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Avansas` | ❌ MISSING | ❌ MISSING | ✅ (496) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ✅ (985) | ✅ (1,093) | ❌ MISSING | ❌ MISSING | ✅ (1,935) |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (97,431) | ✅ (97,844) | ❌ MISSING | ❌ MISSING | ✅ (103,018) |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ✅ (3,019) | ✅ (3,041) | ❌ MISSING | ❌ MISSING | ✅ (3,053) |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (28) |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ✅ (1,692) | ✅ (1,685) | ❌ MISSING | ❌ MISSING | ✅ (1,730) |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ✅ (253) | ✅ (254) | ❌ MISSING | ❌ MISSING | ✅ (267) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ✅ (1,049) | ✅ (992) | ❌ MISSING | ❌ MISSING | ✅ (991) |
| `IVHO` | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) |
| `Jolly` | ❌ MISSING | ❌ MISSING | ✅ (646) | ✅ (619) | ❌ MISSING | ❌ MISSING | ✅ (590) |
| `KidZania` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) |
| `MACFit` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (58) | ❌ MISSING | ❌ MISSING | ✅ (59) |
| `Nezih` | ❌ MISSING | ❌ MISSING | ✅ (12,237) | ✅ (12,273) | ❌ MISSING | ❌ MISSING | ✅ (12,230) |
| `Petchef` | ❌ MISSING | ❌ MISSING | ✅ (345) | ✅ (344) | ❌ MISSING | ❌ MISSING | ✅ (350) |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ✅ (8,898) | ✅ (8,917) | ❌ MISSING | ❌ MISSING | ✅ (8,925) |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ✅ (3,075) | ✅ (3,068) | ❌ MISSING | ❌ MISSING | ✅ (3,001) |
| `SPX` | ❌ MISSING | ❌ MISSING | ✅ (1,244) | ✅ (1,252) | ❌ MISSING | ❌ MISSING | ✅ (1,373) |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) |
| `Sportive` | ❌ MISSING | ❌ MISSING | ✅ (1,345) | ✅ (1,349) | ❌ MISSING | ❌ MISSING | ✅ (1,340) |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ✅ (220) | ✅ (223) | ❌ MISSING | ❌ MISSING | ✅ (222) |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ✅ (10,081) | ✅ (10,078) | ❌ MISSING | ❌ MISSING | ✅ (10,078) |
| `VetArt` | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ✅ (4,682) | ✅ (4,682) | ❌ MISSING | ❌ MISSING | ✅ (4,682) |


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

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-23` | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (206) | ✅ (200) | ✅ (201) | ✅ (198) | ✅ (199) | ❌ MISSING | ✅ (198) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (486) | ✅ (478) | ✅ (483) | ✅ (497) | ✅ (472) | ❌ MISSING | ✅ (471) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (167) | ✅ (168) | ✅ (169) | ✅ (166) | ✅ (175) | ❌ MISSING | ✅ (167) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (31) | ✅ (29) | ✅ (32) | ✅ (30) | ✅ (32) | ❌ MISSING | ✅ (30) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (22) | ✅ (22) | ✅ (21) | ✅ (24) | ✅ (18) | ❌ MISSING | ✅ (18) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (75) | ✅ (75) | ✅ (74) | ✅ (73) | ✅ (69) | ❌ MISSING | ✅ (70) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (490) | ✅ (490) | ✅ (491) | ✅ (497) | ✅ (492) | ❌ MISSING | ✅ (487) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (487) | ✅ (487) | ✅ (487) | ✅ (493) | ✅ (488) | ❌ MISSING | ✅ (488) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (49) | ✅ (48) | ❌ MISSING | ✅ (48) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (143) | ✅ (143) | ✅ (141) | ✅ (145) | ✅ (143) | ❌ MISSING | ✅ (144) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) |
| `Restaurants/Burger King` | ✅ (98) | ✅ (96) | ✅ (97) | ✅ (96) | ✅ (92) | ❌ MISSING | ✅ (109) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (58) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ✅ (18) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (33) | ✅ (33) | ✅ (33) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (52) | ✅ (74) | ✅ (50) | ✅ (51) | ✅ (45) | ❌ MISSING | ✅ (48) |
| `Restaurants/Starbucks` | ✅ (99) | ✅ (107) | ✅ (101) | ✅ (108) | ✅ (101) | ❌ MISSING | ✅ (103) |
| `Restaurants/Tavuk Dünyası` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (87) | ✅ (86) | ✅ (89) | ✅ (87) | ❌ MISSING | ✅ (88) |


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
| `03_Clothing` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Diagnostic&Surgical Services` | ❌ MISSING |
| `07_Transport` | `Services/EnuygunWindyCar` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |

</details>


---

### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `2026-11-28`.
