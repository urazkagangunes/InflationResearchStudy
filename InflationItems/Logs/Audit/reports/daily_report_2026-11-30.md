# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-11-30` | **Updated At:** `2026-12-01 12:17:34` | **Overall Success:** `235/323` (**72.8%**) | **Total Items Collected:** `552,189`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-11-30) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-11-30`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.17%** today (`1d`), **-0.16%** this week (`7d`), **+1.49%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-11-29` | Weekly (7d)<br>`vs 2026-11-23` | Monthly (30d)<br>`vs 2026-10-31` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.17%** | **-0.16%** | **+1.49%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.11% | -0.01% | -0.26% |
| **Simple Average** *(Carli — equal product weight)* | +0.13% | +0.28% | +0.02% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.03% | -0.13% | -0.81% |
| **Rent Only** *(Housing `0411`)* | +0.60% | -1.25% | +13.83% |
| **Matched Products** *(same item on both dates)* | 459,618 | 404,312 | 399,666 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 82.3% | 81.9% | 78.4% |
| **Subcategory Coverage** *(COICOP subcategories)* | 363/428 (84.8%) | 362/428 (84.6%) | 344/428 (80.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.1% Up · 🔻 0.4% Down · ➖ 98.5% Same | 🔺 4.9% Up · 🔻 4.1% Down · ➖ 91.1% Same | 🔺 12.7% Up · 🔻 12.0% Down · ➖ 75.3% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 19/24 | **+0.24%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.55%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.11%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.47%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.54%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 23/24 | **+0.29%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.00%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-4.23%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/20 | **+0.60%**<br><sub>59.3% wt · 1/14 subcats</sub> | **-1.25%**<br><sub>59.3% wt · 1/14 subcats</sub> | **+13.83%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 31/31 | **+0.07%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.53%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-2.57%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/21 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.34%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 33/35 | **+0.02%**<br><sub>85.6% wt · 27/34 subcats</sub> | **-0.36%**<br><sub>85.6% wt · 27/34 subcats</sub> | **+0.10%**<br><sub>64.8% wt · 18/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/29 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 1/30 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.00%**<br><sub>76.7% wt · 19/20 subcats</sub> | **+0.00%**<br><sub>76.7% wt · 19/20 subcats</sub> | **+0.03%**<br><sub>76.7% wt · 13/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 9/9 | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.00%**<br><sub>6.9% wt · 3/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 39/39 | **+0.01%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.48%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 19 / 24 | 79.2% | 82,146 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,081 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 23 / 24 | 95.8% | 130,576 rows | 🟡 **Partial Success** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 20 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 31 / 31 | 100.0% | 181,675 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 21 | 95.2% | 23,905 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 33 / 35 | 94.3% | 21,528 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 29 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 1 / 30 | 3.3% | 111 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,082 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 9 / 9 | 100.0% | 675 rows | 🟢 **Complete (100%)** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 39 / 39 | 100.0% | 100,701 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (19/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,610) | ✅ (8,636) | ✅ (8,610) | ❌ MISSING | ✅ (8,597) | ✅ (8,597) | ✅ (8,596) |
| `Arden` | ✅ (3,346) | ✅ (3,346) | ✅ (3,346) | ❌ MISSING | ✅ (3,348) | ✅ (3,353) | ✅ (3,353) |
| `Basdas` | ✅ (2,761) | ✅ (2,772) | ✅ (2,771) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) |
| `Baskent` | ✅ (100) | ✅ (99) | ✅ (94) | ❌ MISSING | ✅ (94) | ✅ (94) | ✅ (94) |
| `BizimMarket` | ✅ (1,622) | ✅ (1,608) | ✅ (1,631) | ❌ MISSING | ✅ (1,501) | ✅ (1,482) | ✅ (1,457) |
| `Cagri` | ✅ (6,971) | ✅ (6,990) | ✅ (6,989) | ❌ MISSING | ✅ (7,026) | ✅ (7,123) | ✅ (7,024) |
| `CarrefourSA` | ✅ (4,091) | ✅ (4,862) | ✅ (5,012) | ✅ (4,811) | ✅ (4,944) | ✅ (4,825) | ✅ (4,761) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,265) | ✅ (6,385) | ✅ (6,375) |
| `Gurmar` | ✅ (3,352) | ✅ (3,294) | ✅ (3,301) | ✅ (3,225) | ✅ (3,266) | ✅ (3,249) | ✅ (3,301) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,164) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (5,050) | ✅ (5,064) | ✅ (5,157) | ❌ MISSING | ✅ (5,181) | ✅ (5,184) | ✅ (5,146) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,894) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,711) | ✅ (2,707) | ✅ (2,723) | ❌ MISSING | ✅ (2,563) | ✅ (2,722) | ✅ (2,713) |
| `Kale` | ✅ (3,030) | ✅ (2,892) | ✅ (2,974) | ✅ (3,275) | ✅ (2,955) | ✅ (2,907) | ✅ (2,953) |
| `Kim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,210) |
| `Macrocenter` | ✅ (7,863) | ✅ (7,598) | ✅ (7,999) | ❌ MISSING | ✅ (7,780) | ✅ (7,710) | ✅ (7,445) |
| `Marketzade` | ✅ (2,757) | ✅ (2,738) | ✅ (2,738) | ❌ MISSING | ✅ (2,747) | ✅ (2,747) | ✅ (2,747) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,931) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,482) | ✅ (5,511) | ✅ (5,438) | ❌ MISSING | ✅ (5,439) | ✅ (5,484) | ✅ (5,491) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `Sariyer` | ✅ (6,348) | ✅ (6,333) | ✅ (6,380) | ❌ MISSING | ✅ (6,358) | ✅ (6,309) | ✅ (6,239) |
| `Tarım Kredi Kooperatif` | ❌ MISSING | ✅ (186) | ✅ (186) | ❌ MISSING | ✅ (186) | ✅ (196) | ✅ (196) |
| `sehzade` | ✅ (9,272) | ✅ (9,290) | ✅ (9,318) | ❌ MISSING | ✅ (9,334) | ✅ (9,313) | ✅ (9,275) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,689) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (624) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (87) | ✅ (87) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (489) | ✅ (488) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (848) | ✅ (848) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (23/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,304) | ✅ (3,280) | ✅ (3,299) | ✅ (3,357) | ✅ (3,309) | ✅ (3,286) | ✅ (3,265) |
| `Avva` | ✅ (1,564) | ✅ (1,552) | ✅ (1,557) | ✅ (1,582) | ✅ (1,572) | ✅ (1,552) | ✅ (1,543) |
| `Bershka/ProductData` | ✅ (5,898) | ✅ (5,446) | ✅ (5,493) | ✅ (5,120) | ✅ (5,388) | ✅ (5,434) | ✅ (5,427) |
| `Civil` | ✅ (10,326) | ✅ (9,399) | ✅ (9,505) | ✅ (8,946) | ✅ (8,863) | ✅ (8,683) | ✅ (8,643) |
| `Colins` | ✅ (5,878) | ✅ (5,898) | ✅ (5,957) | ✅ (5,847) | ✅ (5,755) | ✅ (5,718) | ✅ (5,601) |
| `Defacto` | ✅ (9,383) | ✅ (7,908) | ✅ (6,590) | ✅ (6,523) | ✅ (7,882) | ✅ (8,024) | ✅ (7,891) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,956) | ✅ (18,979) | ✅ (18,982) | ✅ (18,552) | ✅ (18,290) | ✅ (18,181) | ✅ (17,937) |
| `Koton` | ✅ (30,891) | ✅ (29,785) | ✅ (29,532) | ✅ (28,627) | ✅ (28,077) | ✅ (25,319) | ✅ (24,587) |
| `LCWaikiki` | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) |
| `Loft` | ✅ (4,865) | ✅ (4,851) | ✅ (4,848) | ✅ (4,831) | ✅ (4,854) | ✅ (4,840) | ✅ (4,805) |
| `Lufian` | ✅ (2,491) | ✅ (2,580) | ✅ (2,644) | ✅ (2,636) | ✅ (2,630) | ✅ (2,672) | ✅ (2,636) |
| `Mudo` | ✅ (1,989) | ✅ (2,030) | ✅ (1,765) | ✅ (1,964) | ✅ (1,771) | ✅ (2,015) | ✅ (1,708) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (66) | ❌ MISSING | ❌ MISSING |
| `PullandBear` | ✅ (2,255) | ✅ (2,381) | ✅ (2,276) | ✅ (2,266) | ✅ (2,054) | ✅ (2,321) | ✅ (2,004) |
| `Stradivarius` | ✅ (4,178) | ✅ (4,199) | ✅ (4,193) | ✅ (3,881) | ✅ (4,007) | ✅ (4,009) | ✅ (4,107) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,148) | ✅ (7,169) | ✅ (7,144) | ✅ (7,148) | ✅ (7,130) | ✅ (7,130) | ✅ (7,103) |
| `Zara` | ✅ (6,955) | ✅ (6,953) | ✅ (6,955) | ✅ (6,679) | ✅ (6,983) | ✅ (6,985) | ✅ (6,976) |
| `adL` | ✅ (2,621) | ✅ (2,620) | ✅ (2,688) | ✅ (2,704) | ✅ (2,734) | ✅ (2,748) | ✅ (2,755) |
| `addax` | ✅ (1,597) | ✅ (1,629) | ✅ (1,673) | ✅ (1,671) | ✅ (1,653) | ✅ (1,653) | ✅ (1,653) |
| `beymenclub` | ✅ (1,854) | ✅ (1,859) | ✅ (1,856) | ✅ (1,859) | ✅ (1,858) | ✅ (1,850) | ✅ (1,861) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/20 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING |
| `Armut` | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `EPDK` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ✅ (51,425) | ✅ (51,613) | ❌ MISSING | ❌ MISSING | ✅ (51,457) | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,218) | ✅ (17,228) | ✅ (17,221) | ✅ (17,563) | ✅ (17,218) | ✅ (17,139) | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `ISKI` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `IZSU` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ❌ MISSING |
| `Odunal` | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,543) | ✅ (12,541) | ✅ (12,541) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,352) | ✅ (30,941) | ✅ (31,363) | ❌ MISSING | ✅ (31,019) | ✅ (31,140) | ✅ (31,121) |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,348) | ✅ (1,368) | ✅ (1,351) | ✅ (1,347) | ✅ (1,348) | ✅ (1,347) | ✅ (1,344) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,060) | ✅ (1,061) | ✅ (1,061) | ✅ (1,062) | ✅ (1,063) | ✅ (1,068) | ✅ (1,068) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (247) | ✅ (243) | ✅ (249) | ✅ (247) | ✅ (245) | ✅ (246) | ✅ (250) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,562) | ✅ (6,309) | ✅ (6,125) | ✅ (6,456) | ✅ (6,508) | ✅ (6,481) | ✅ (6,687) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,608) | ✅ (1,608) | ✅ (1,609) | ✅ (1,609) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,333) | ✅ (2,342) | ✅ (2,347) | ✅ (2,345) | ✅ (2,344) | ✅ (2,346) | ✅ (2,346) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,053) | ✅ (19,059) | ✅ (19,061) | ✅ (19,063) | ✅ (19,065) | ✅ (19,065) | ✅ (19,065) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,160) | ✅ (5,161) | ✅ (5,161) | ✅ (5,164) | ✅ (5,167) | ✅ (5,170) | ✅ (5,170) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,623) | ✅ (1,631) | ✅ (1,631) | ✅ (1,631) | ✅ (1,654) | ✅ (1,654) | ✅ (1,654) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (666) | ✅ (667) | ✅ (668) | ✅ (677) | ✅ (677) | ✅ (678) | ✅ (678) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,347) | ✅ (8,360) | ✅ (8,370) | ✅ (8,370) | ✅ (8,366) | ✅ (8,365) | ✅ (8,358) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (885) | ✅ (897) | ✅ (897) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) | ✅ (1,451) |
| `HomeGoods/Chakra` | ✅ (1,178) | ✅ (1,188) | ✅ (1,182) | ✅ (1,172) | ✅ (1,148) | ✅ (1,141) | ✅ (1,097) |
| `HomeGoods/EnglishHome` | ✅ (4,471) | ✅ (4,452) | ✅ (4,484) | ✅ (4,406) | ✅ (4,362) | ✅ (4,552) | ✅ (4,512) |
| `HomeGoods/Ikea` | ✅ (19,923) | ✅ (19,888) | ✅ (19,864) | ✅ (19,875) | ✅ (19,874) | ✅ (19,874) | ✅ (19,874) |
| `HomeGoods/Istikbal` | ✅ (1,306) | ✅ (1,306) | ✅ (1,306) | ✅ (1,300) | ✅ (1,303) | ✅ (1,303) | ✅ (1,303) |
| `HomeGoods/Karaca` | ✅ (20,207) | ✅ (20,205) | ✅ (20,157) | ✅ (20,354) | ✅ (20,511) | ✅ (20,124) | ✅ (19,939) |
| `HomeGoods/LCW Home` | ✅ (1,795) | ✅ (1,861) | ✅ (1,787) | ✅ (1,880) | ✅ (1,930) | ✅ (1,903) | ✅ (1,871) |
| `HomeGoods/MadameCoco` | ✅ (3,624) | ✅ (3,634) | ✅ (3,702) | ✅ (3,660) | ✅ (3,605) | ✅ (3,610) | ✅ (3,440) |
| `HomeGoods/MediaMarkt` | ✅ (492) | ✅ (497) | ✅ (500) | ✅ (501) | ✅ (499) | ✅ (494) | ✅ (488) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (584) | ✅ (559) | ✅ (534) | ✅ (522) | ✅ (513) | ✅ (518) | ✅ (507) |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) |
| `HomeGoods/Vivense` | ✅ (25,641) | ✅ (25,924) | ✅ (25,851) | ✅ (28,500) | ✅ (28,769) | ✅ (28,763) | ✅ (28,761) |
| `HomeGoods/jysk` | ✅ (3,468) | ✅ (3,464) | ✅ (3,463) | ✅ (3,450) | ✅ (3,439) | ✅ (3,442) | ✅ (3,435) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/21 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (563) | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (565) | ✅ (565) |
| `Diagnostic&Surgical Services` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (32) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) |
| `Lensci` | ✅ (61) | ✅ (62) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ✅ (658) | ✅ (664) | ✅ (664) | ✅ (664) | ✅ (663) | ✅ (663) | ✅ (663) |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (33/35 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ❌ MISSING | ✅ (1,879) | ✅ (1,879) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ✅ (246) | ✅ (246) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (40) | ✅ (44) | ✅ (39) | ✅ (32) | ❌ MISSING | ✅ (41) | ✅ (38) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (8) | ✅ (10) | ✅ (16) | ✅ (13) | ❌ MISSING | ✅ (4) | ✅ (7) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ❌ MISSING | ✅ (64) | ✅ (64) |
| `VehiclePrices/Arabam` | ✅ (50) | ✅ (49) | ✅ (48) | ✅ (50) | ❌ MISSING | ✅ (50) | ✅ (50) |
| `VehiclePrices/Decathlon` | ✅ (86) | ✅ (86) | ✅ (87) | ✅ (85) | ❌ MISSING | ✅ (91) | ✅ (90) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (33) | ✅ (33) | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) | ✅ (30) |
| `VehiclePrices/Mondial` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/29 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Apple` | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Beymen` | ❌ MISSING | ✅ (11,705) | ✅ (11,818) | ❌ MISSING | ❌ MISSING | ✅ (11,897) | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (1,581) | ✅ (1,569) | ❌ MISSING | ❌ MISSING | ✅ (1,599) | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `GAIN` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ✅ (4,469) | ✅ (4,469) | ❌ MISSING | ❌ MISSING | ✅ (4,470) | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Huawei` | ❌ MISSING | ✅ (586) | ✅ (584) | ❌ MISSING | ❌ MISSING | ✅ (584) | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `MUBI` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Milleni` | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING |
| `Netflix` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,291) | ✅ (1,283) | ❌ MISSING | ❌ MISSING | ✅ (1,278) | ❌ MISSING |
| `Samsung` | ❌ MISSING | ✅ (349) | ✅ (363) | ❌ MISSING | ❌ MISSING | ✅ (307) | ❌ MISSING |
| `Spotify` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Superonline` | ❌ MISSING | ✅ (140) | ✅ (140) | ❌ MISSING | ❌ MISSING | ✅ (140) | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Tabii` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ✅ (427) | ✅ (428) | ❌ MISSING | ❌ MISSING | ✅ (428) | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ✅ (228) | ✅ (228) | ❌ MISSING | ❌ MISSING | ✅ (228) | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ✅ (111) | ✅ (111) | ❌ MISSING | ❌ MISSING | ✅ (111) | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ✅ (553) | ✅ (553) | ❌ MISSING | ❌ MISSING | ✅ (551) | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Avansas` | ❌ MISSING | ✅ (496) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ✅ (985) | ✅ (1,093) | ❌ MISSING | ❌ MISSING | ✅ (1,935) | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (97,431) | ✅ (97,844) | ❌ MISSING | ❌ MISSING | ✅ (103,018) | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ✅ (3,019) | ✅ (3,041) | ❌ MISSING | ❌ MISSING | ✅ (3,053) | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (28) | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ✅ (1,692) | ✅ (1,685) | ❌ MISSING | ❌ MISSING | ✅ (1,730) | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ✅ (253) | ✅ (254) | ❌ MISSING | ❌ MISSING | ✅ (267) | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) | ✅ (111) |
| `Grupanya` | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ✅ (1,049) | ✅ (992) | ❌ MISSING | ❌ MISSING | ✅ (991) | ❌ MISSING |
| `IVHO` | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ❌ MISSING |
| `Jolly` | ❌ MISSING | ✅ (646) | ✅ (619) | ❌ MISSING | ❌ MISSING | ✅ (590) | ❌ MISSING |
| `KidZania` | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING |
| `MACFit` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ✅ (59) | ✅ (58) | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `Nezih` | ❌ MISSING | ✅ (12,237) | ✅ (12,273) | ❌ MISSING | ❌ MISSING | ✅ (12,230) | ❌ MISSING |
| `Petchef` | ❌ MISSING | ✅ (345) | ✅ (344) | ❌ MISSING | ❌ MISSING | ✅ (350) | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ✅ (8,898) | ✅ (8,917) | ❌ MISSING | ❌ MISSING | ✅ (8,925) | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ✅ (3,075) | ✅ (3,068) | ❌ MISSING | ❌ MISSING | ✅ (3,001) | ❌ MISSING |
| `SPX` | ❌ MISSING | ✅ (1,244) | ✅ (1,252) | ❌ MISSING | ❌ MISSING | ✅ (1,373) | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING |
| `Sportive` | ❌ MISSING | ✅ (1,345) | ✅ (1,349) | ❌ MISSING | ❌ MISSING | ✅ (1,340) | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ✅ (220) | ✅ (223) | ❌ MISSING | ❌ MISSING | ✅ (222) | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ✅ (10,081) | ✅ (10,078) | ❌ MISSING | ❌ MISSING | ✅ (10,078) | ❌ MISSING |
| `VetArt` | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,682) | ✅ (4,682) | ❌ MISSING | ❌ MISSING | ✅ (4,682) | ❌ MISSING |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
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


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (200) | ✅ (201) | ✅ (198) | ✅ (199) | ❌ MISSING | ✅ (198) | ✅ (199) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (478) | ✅ (483) | ✅ (497) | ✅ (472) | ❌ MISSING | ✅ (471) | ✅ (475) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (168) | ✅ (169) | ✅ (166) | ✅ (175) | ❌ MISSING | ✅ (167) | ✅ (164) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (29) | ✅ (32) | ✅ (30) | ✅ (32) | ❌ MISSING | ✅ (30) | ✅ (30) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (22) | ✅ (21) | ✅ (24) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (19) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (75) | ✅ (74) | ✅ (73) | ✅ (69) | ❌ MISSING | ✅ (70) | ✅ (72) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (490) | ✅ (491) | ✅ (497) | ✅ (492) | ❌ MISSING | ✅ (487) | ✅ (490) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (487) | ✅ (487) | ✅ (493) | ✅ (488) | ❌ MISSING | ✅ (488) | ✅ (486) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (48) | ✅ (49) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (143) | ✅ (141) | ✅ (145) | ✅ (143) | ❌ MISSING | ✅ (144) | ✅ (148) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) |
| `Restaurants/Burger King` | ✅ (96) | ✅ (97) | ✅ (96) | ✅ (92) | ❌ MISSING | ✅ (109) | ✅ (97) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ✅ (59) | ✅ (58) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (33) | ✅ (33) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (74) | ✅ (50) | ✅ (51) | ✅ (45) | ❌ MISSING | ✅ (48) | ✅ (52) |
| `Restaurants/Starbucks` | ✅ (107) | ✅ (101) | ✅ (108) | ✅ (101) | ❌ MISSING | ✅ (103) | ✅ (108) |
| `Restaurants/Tavuk Dünyası` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) | ✅ (56) |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (86) | ✅ (89) | ✅ (87) | ❌ MISSING | ✅ (88) | ✅ (88) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (9/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING | ❌ MISSING | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (39/39 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-24` | `2026-11-25` | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (486) | ✅ (494) | ✅ (495) | ✅ (492) | ✅ (497) | ✅ (486) | ✅ (498) |
| `Cosmetics/BeymenBeauty` | ✅ (19,514) | ✅ (19,506) | ✅ (19,552) | ✅ (19,560) | ✅ (19,499) | ✅ (19,369) | ✅ (19,151) |
| `Cosmetics/Dermoeczanem` | ✅ (11,252) | ✅ (11,262) | ✅ (11,266) | ✅ (11,273) | ✅ (11,276) | ✅ (11,275) | ✅ (11,276) |
| `Cosmetics/Dermomarket` | ✅ (12,751) | ✅ (12,720) | ✅ (12,699) | ✅ (12,676) | ✅ (12,666) | ✅ (12,642) | ✅ (12,486) |
| `Cosmetics/Eveshop` | ✅ (8,226) | ✅ (8,248) | ✅ (8,263) | ✅ (8,270) | ✅ (8,282) | ✅ (8,282) | ✅ (8,283) |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) |
| `Cosmetics/GoldenRose` | ✅ (1,942) | ✅ (1,941) | ✅ (1,941) | ✅ (1,941) | ✅ (1,940) | ✅ (1,940) | ✅ (1,940) |
| `Cosmetics/Gratis` | ✅ (13,358) | ✅ (13,254) | ✅ (12,326) | ✅ (13,347) | ✅ (13,362) | ✅ (13,361) | ✅ (13,361) |
| `Cosmetics/Kozmela` | ✅ (7,841) | ✅ (7,827) | ✅ (7,785) | ✅ (7,905) | ✅ (7,933) | ✅ (7,933) | ✅ (7,933) |
| `Cosmetics/LOccitane` | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (442) | ✅ (442) |
| `Cosmetics/M&S` | ✅ (80) | ✅ (82) | ✅ (93) | ✅ (88) | ✅ (86) | ✅ (84) | ✅ (80) |
| `Cosmetics/Pazarium` | ✅ (455) | ✅ (450) | ✅ (453) | ✅ (451) | ✅ (456) | ✅ (452) | ✅ (447) |
| `Cosmetics/Rossmann` | ✅ (9,109) | ✅ (9,074) | ✅ (9,080) | ✅ (9,101) | ✅ (9,294) | ✅ (9,302) | ✅ (9,281) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,269) | ✅ (1,269) | ✅ (1,272) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (67) | ✅ (67) | ✅ (69) | ✅ (67) | ✅ (67) | ✅ (66) | ✅ (66) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (169) | ✅ (168) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (218) | ✅ (198) | ✅ (200) | ✅ (183) | ✅ (179) | ✅ (176) | ✅ (176) |
| `PersonalEffects/Derimod` | ✅ (525) | ✅ (521) | ✅ (519) | ✅ (519) | ✅ (506) | ✅ (505) | ✅ (500) |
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
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `Pazarama` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
| `03_Clothing` | `Pazarama` | ❌ MISSING |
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
| `06_Health` | `Diagnostic&Surgical Services` | ❌ MISSING |
| `07_Transport` | `FuelAndTariffs/TUHIM` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Hyundai` | ❌ MISSING |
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

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-11-29)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `03_Clothing` | `Mudo` | 2,015 | 1,708 | -307 | **-15.2%** | ⚠️ Partial Loss |
| `03_Clothing` | `PullandBear` | 2,321 | 2,004 | -317 | **-13.7%** | ⚠️ Partial Loss |
| `11_Restaurants` | `Restaurants/Burger King` | 109 | 97 | -12 | **-11.0%** | ⚠️ Partial Loss |

</details>
