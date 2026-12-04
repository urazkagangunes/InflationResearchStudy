# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-04` | **Updated At:** `2026-12-04 13:57:37` | **Overall Success:** `254/328` (**77.4%**) | **Total Items Collected:** `810,703`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-04) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-04`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.04%** today (`1d`), **+0.81%** this week (`7d`), **+1.71%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-03` | Weekly (7d)<br>`vs 2026-11-27` | Monthly (30d)<br>`vs 2026-11-04` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.04%** | **+0.81%** | **+1.71%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.04% | +0.83% | +0.87% |
| **Simple Average** *(Carli — equal product weight)* | -0.27% | +1.82% | +0.83% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.03% | +0.59% | -0.16% |
| **Rent Only** *(Housing `0411`)* | +0.06% | -0.25% | +10.64% |
| **Matched Products** *(same item on both dates)* | 625,042 | 485,866 | 481,902 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 71.2% | 70.8% | 71.2% |
| **Subcategory Coverage** *(COICOP subcategories)* | 366/428 (85.5%) | 362/428 (84.6%) | 366/428 (85.5%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.9% Up · 🔻 2.9% Down · ➖ 95.2% Same | 🔺 15.3% Up · 🔻 8.6% Down · ➖ 76.1% Same | 🔺 16.4% Up · 🔻 13.0% Down · ➖ 70.5% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 22/24 | **-0.09%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.69%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.71%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.50%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.58%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.05%**<br><sub>100.0% wt · 62/62 subcats</sub> | **+0.31%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-3.10%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 19/21 | **+0.09%**<br><sub>96.9% wt · 9/14 subcats</sub> | **-0.15%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+7.00%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 30/32 | **+0.42%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+3.05%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.68%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.11%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.45%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 1/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 30/30 | **+0.34%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.50%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.03%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **-0.14%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.82%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+1.16%**<br><sub>100.0% wt · 30/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 9/9 | **+0.07%**<br><sub>39.9% wt · 4/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | **+1.73%**<br><sub>39.9% wt · 4/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **+0.10%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.28%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.82%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 22 / 24 | 91.7% | 103,476 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,968 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 140,570 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 19 / 21 | 90.5% | 576 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 30 / 32 | 93.8% | 180,199 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 23,907 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 1 / 36 | 2.8% | 22,697 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 30 / 30 | 100.0% | 30,344 rows | 🟢 **Complete (100%)** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 183,528 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 9 / 9 | 100.0% | 675 rows | 🟢 **Complete (100%)** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 117,054 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (22/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,597) | ✅ (8,597) | ✅ (8,596) | ✅ (8,612) | ✅ (8,611) | ✅ (8,642) | ✅ (8,593) |
| `Arden` | ✅ (3,348) | ✅ (3,353) | ✅ (3,353) | ✅ (3,353) | ✅ (3,356) | ✅ (3,356) | ✅ (3,359) |
| `Basdas` | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) | ✅ (2,771) | ✅ (2,779) | ✅ (2,781) | ✅ (2,764) |
| `Baskent` | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (93) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,501) | ✅ (1,482) | ✅ (1,457) | ✅ (1,484) | ✅ (1,477) | ✅ (1,485) | ✅ (1,541) |
| `Cagri` | ✅ (7,026) | ✅ (7,123) | ✅ (7,024) | ✅ (7,010) | ✅ (7,004) | ✅ (6,996) | ✅ (7,022) |
| `CarrefourSA` | ✅ (4,944) | ✅ (4,825) | ✅ (4,761) | ✅ (4,502) | ✅ (4,597) | ✅ (4,558) | ✅ (4,689) |
| `Getir` | ✅ (6,265) | ✅ (6,385) | ✅ (6,375) | ✅ (6,160) | ✅ (6,175) | ✅ (6,199) | ✅ (6,203) |
| `Gurmar` | ✅ (3,266) | ✅ (3,249) | ✅ (3,301) | ❌ MISSING | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY |
| `Hakmar` | ✅ (1,164) | ✅ (1,140) | ✅ (1,140) | ✅ (1,140) | ✅ (1,140) | ✅ (1,142) | ✅ (1,142) |
| `Hapeloglu` | ✅ (5,181) | ✅ (5,184) | ✅ (5,146) | ✅ (5,156) | ✅ (5,063) | ✅ (4,995) | ✅ (4,917) |
| `HappyCenter` | ✅ (5,894) | ✅ (5,924) | ✅ (5,924) | ✅ (5,924) | ✅ (5,945) | ✅ (5,945) | ✅ (5,945) |
| `Ideal` | ✅ (2,563) | ✅ (2,722) | ✅ (2,713) | ✅ (2,440) | ✅ (2,700) | ✅ (2,699) | ❌ MISSING |
| `Kale` | ✅ (2,955) | ✅ (2,907) | ✅ (2,953) | ✅ (3,000) | ✅ (3,046) | ✅ (3,037) | ✅ (3,036) |
| `Kim` | ❌ MISSING | ❌ MISSING | ✅ (2,210) | ✅ (2,220) | ✅ (2,174) | ✅ (2,185) | ✅ (2,194) |
| `Macrocenter` | ✅ (7,780) | ✅ (7,710) | ✅ (7,445) | ✅ (7,978) | ✅ (7,897) | ✅ (7,637) | ✅ (7,437) |
| `Marketzade` | ✅ (2,747) | ✅ (2,747) | ✅ (2,747) | ✅ (2,735) | ✅ (2,733) | ✅ (2,765) | ✅ (2,765) |
| `Migros` | ✅ (7,599) | ✅ (7,599) | ✅ (7,599) | ✅ (7,653) | ✅ (7,653) | ✅ (7,666) | ✅ (7,624) |
| `Mopas` | ✅ (5,439) | ✅ (5,484) | ✅ (5,491) | ✅ (5,496) | ✅ (5,527) | ✅ (5,461) | ✅ (5,481) |
| `Pazarama` | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (10,860) | ✅ (11,371) | ✅ (11,379) |
| `Sariyer` | ✅ (6,358) | ✅ (6,309) | ✅ (6,239) | ✅ (6,259) | ✅ (6,290) | ✅ (6,369) | ✅ (6,352) |
| `Tarım Kredi Kooperatif` | ✅ (186) | ✅ (196) | ✅ (196) | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (87) |
| `sehzade` | ✅ (9,334) | ✅ (9,313) | ✅ (9,275) | ✅ (9,276) | ✅ (9,189) | ✅ (9,178) | ✅ (9,164) |
| `sok_market` | ✅ (1,689) | ✅ (1,701) | ✅ (1,701) | ✅ (1,701) | ✅ (1,692) | ✅ (1,691) | ✅ (1,690) |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ✅ (493) | ✅ (489) | ✅ (488) | ✅ (505) | ✅ (504) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (576) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (79) | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (864) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,309) | ✅ (3,286) | ✅ (3,265) | ✅ (3,250) | ✅ (3,292) | ✅ (3,334) | ✅ (3,359) |
| `Avva` | ✅ (1,572) | ✅ (1,552) | ✅ (1,543) | ✅ (1,573) | ✅ (1,600) | ✅ (1,604) | ✅ (1,592) |
| `Bershka/ProductData` | ✅ (5,388) | ✅ (5,434) | ✅ (5,427) | ✅ (5,355) | ✅ (5,412) | ✅ (5,434) | ✅ (4,824) |
| `Civil` | ✅ (8,863) | ✅ (8,683) | ✅ (8,643) | ✅ (10,357) | ✅ (10,341) | ✅ (10,370) | ✅ (10,413) |
| `Colins` | ✅ (5,755) | ✅ (5,718) | ✅ (5,601) | ✅ (5,586) | ✅ (5,586) | ✅ (5,586) | ✅ (5,563) |
| `Defacto` | ✅ (7,882) | ✅ (8,024) | ✅ (7,891) | ✅ (7,745) | ✅ (8,592) | ✅ (8,111) | ✅ (8,116) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,290) | ✅ (18,181) | ✅ (17,937) | ✅ (17,953) | ✅ (18,101) | ✅ (18,311) | ✅ (18,420) |
| `Koton` | ✅ (28,077) | ✅ (25,319) | ✅ (24,587) | ✅ (24,199) | ✅ (26,761) | ✅ (27,166) | ✅ (27,406) |
| `LCWaikiki` | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (18,250) | ✅ (18,370) | ✅ (18,413) | ✅ (18,375) |
| `Loft` | ✅ (4,854) | ✅ (4,840) | ✅ (4,805) | ✅ (4,832) | ✅ (4,834) | ✅ (4,834) | ✅ (4,831) |
| `Lufian` | ✅ (2,630) | ✅ (2,672) | ✅ (2,636) | ✅ (2,688) | ✅ (2,723) | ✅ (2,725) | ✅ (2,731) |
| `Mudo` | ✅ (1,771) | ✅ (2,015) | ✅ (1,708) | ✅ (1,988) | ✅ (1,745) | ✅ (2,045) | ✅ (1,750) |
| `Pazarama` | ✅ (66) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,446) | ✅ (6,537) | ✅ (6,554) |
| `PullandBear` | ✅ (2,054) | ✅ (2,321) | ✅ (2,004) | ✅ (2,233) | ✅ (2,288) | ✅ (2,355) | ✅ (2,368) |
| `Stradivarius` | ✅ (4,007) | ✅ (4,009) | ✅ (4,107) | ✅ (4,127) | ✅ (3,782) | ✅ (4,122) | ✅ (3,440) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,130) | ✅ (7,130) | ✅ (7,103) | ✅ (7,137) | ✅ (7,132) | ✅ (7,109) | ✅ (7,262) |
| `Zara` | ✅ (6,983) | ✅ (6,985) | ✅ (6,976) | ✅ (7,084) | ✅ (6,986) | ✅ (7,159) | ✅ (7,141) |
| `adL` | ✅ (2,734) | ✅ (2,748) | ✅ (2,755) | ✅ (2,670) | ✅ (2,679) | ✅ (2,724) | ✅ (2,796) |
| `addax` | ✅ (1,653) | ✅ (1,653) | ✅ (1,653) | ✅ (1,637) | ✅ (1,635) | ✅ (1,666) | ✅ (1,682) |
| `beymenclub` | ✅ (1,858) | ✅ (1,850) | ✅ (1,861) | ✅ (1,863) | ✅ (1,867) | ✅ (1,868) | ✅ (1,873) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (19/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Armut` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `Aygaz` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `EPDK` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Emlakjet` | ✅ (51,751) | ✅ (51,457) | ✅ (51,182) | ✅ (51,129) | ✅ (50,552) | ✅ (51,107) | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `ISKI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `IZSU` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Ipragaz` | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milangaz` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `Mogaz` | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) |
| `Odunal` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `Odunmarket` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `TKI` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `Tetik` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (30/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,539) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,019) | ✅ (31,140) | ✅ (31,121) | ✅ (31,387) | ✅ (31,759) | ✅ (31,285) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,348) | ✅ (1,347) | ✅ (1,344) | ✅ (1,342) | ✅ (1,333) | ✅ (1,332) | ✅ (1,332) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,063) | ✅ (1,068) | ✅ (1,068) | ✅ (1,070) | ✅ (1,074) | ✅ (1,073) | ✅ (1,074) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (245) | ✅ (246) | ✅ (250) | ✅ (243) | ✅ (243) | ✅ (248) | ✅ (245) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,508) | ✅ (6,481) | ✅ (6,687) | ✅ (5,701) | ✅ (5,728) | ✅ (5,760) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,344) | ✅ (2,346) | ✅ (2,346) | ✅ (2,346) | ✅ (2,348) | ✅ (2,309) | ✅ (2,311) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,065) | ✅ (19,065) | ✅ (19,065) | ✅ (19,068) | ✅ (19,069) | ✅ (19,068) | ✅ (19,054) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,167) | ✅ (5,170) | ✅ (5,170) | ✅ (5,170) | ✅ (5,171) | ✅ (5,171) | ✅ (5,170) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,654) | ✅ (1,654) | ✅ (1,654) | ✅ (1,670) | ✅ (1,677) | ✅ (1,677) | ✅ (1,683) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (677) | ✅ (678) | ✅ (678) | ✅ (676) | ✅ (674) | ✅ (674) | ✅ (673) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,366) | ✅ (8,365) | ✅ (8,358) | ✅ (8,352) | ✅ (8,350) | ✅ (8,353) | ✅ (8,343) |
| `Getir` | ✅ (885) | ✅ (897) | ✅ (897) | ✅ (893) | ✅ (900) | ✅ (900) | ✅ (900) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,451) | ✅ (1,451) | ✅ (1,451) | ✅ (1,446) | ✅ (1,434) | ✅ (1,445) | ✅ (1,450) |
| `HomeGoods/Chakra` | ✅ (1,148) | ✅ (1,141) | ✅ (1,097) | ✅ (1,078) | ✅ (1,093) | ✅ (1,093) | ✅ (1,121) |
| `HomeGoods/EnglishHome` | ✅ (4,362) | ✅ (4,552) | ✅ (4,512) | ✅ (4,374) | ✅ (4,649) | ✅ (4,906) | ✅ (4,755) |
| `HomeGoods/Ikea` | ✅ (19,874) | ✅ (19,874) | ✅ (19,874) | ✅ (19,872) | ✅ (19,853) | ✅ (19,853) | ✅ (19,854) |
| `HomeGoods/Istikbal` | ✅ (1,303) | ✅ (1,303) | ✅ (1,303) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) |
| `HomeGoods/Karaca` | ✅ (20,511) | ✅ (20,124) | ✅ (19,939) | ✅ (19,754) | ✅ (19,687) | ✅ (19,695) | ✅ (19,968) |
| `HomeGoods/LCW Home` | ✅ (1,930) | ✅ (1,903) | ✅ (1,871) | ✅ (1,806) | ✅ (2,019) | ✅ (2,092) | ✅ (2,070) |
| `HomeGoods/MadameCoco` | ✅ (3,605) | ✅ (3,610) | ✅ (3,440) | ✅ (3,321) | ✅ (3,525) | ✅ (3,984) | ✅ (3,903) |
| `HomeGoods/MediaMarkt` | ✅ (499) | ✅ (494) | ✅ (488) | ✅ (489) | ✅ (482) | ✅ (486) | ✅ (493) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (513) | ✅ (518) | ✅ (507) | ✅ (500) | ✅ (529) | ✅ (525) | ✅ (520) |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (306) |
| `HomeGoods/Vivense` | ✅ (28,769) | ✅ (28,763) | ✅ (28,761) | ✅ (28,497) | ✅ (28,780) | ✅ (29,684) | ✅ (27,073) |
| `HomeGoods/jysk` | ✅ (3,439) | ✅ (3,442) | ✅ (3,435) | ✅ (3,428) | ✅ (3,423) | ✅ (3,434) | ✅ (3,429) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (36,093) | ✅ (37,110) | ✅ (37,119) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (564) | ✅ (565) | ✅ (565) | ✅ (565) | ✅ (566) | ✅ (568) | ✅ (568) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (30) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (136) | ✅ (136) |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ✅ (663) | ✅ (663) | ✅ (663) | ✅ (661) | ✅ (661) | ✅ (662) | ✅ (662) |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (155) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (1/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,879) | ✅ (1,925) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ❌ MISSING | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22,949) | ✅ (22,698) | ✅ (22,697) |
| `PublicTransportation/Boat` | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ✅ (41) | ✅ (38) | ✅ (42) | ✅ (57) | ✅ (50) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ✅ (4) | ✅ (7) | ✅ (11) | ✅ (12) | ✅ (6) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Services/EtasNakliyat` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `VehiclePrices/Akakce` | ❌ MISSING | ✅ (64) | ✅ (64) | ✅ (32) | ✅ (64) | ✅ (64) | ❌ MISSING |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (50) | ✅ (50) | ❌ MISSING | ✅ (50) | ✅ (50) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (91) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (95) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING |
| `VehiclePrices/Renault` | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (30/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Apple` | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Beymen` | ✅ (11,937) | ✅ (11,897) | ✅ (11,858) | ✅ (11,788) | ✅ (11,707) | ✅ (11,822) | ✅ (11,944) |
| `DR` | ✅ (1,599) | ✅ (1,599) | ✅ (1,592) | ✅ (1,553) | ✅ (1,592) | ✅ (1,584) | ✅ (1,638) |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `GAIN` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (15) | ✅ (22) | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ✅ (4,470) | ✅ (4,470) | ✅ (4,470) | ✅ (4,470) | ✅ (4,470) | ✅ (4,472) | ✅ (4,472) |
| `HBOMax` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Huawei` | ✅ (584) | ✅ (584) | ✅ (584) | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (580) |
| `Kablonet` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MUBI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Milleni` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `NetGSM` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Netflix` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,633) | ✅ (7,990) | ✅ (8,007) |
| `PozitifTeknoloji` | ✅ (1,281) | ✅ (1,278) | ✅ (1,278) | ✅ (1,277) | ✅ (1,291) | ✅ (1,291) | ✅ (1,293) |
| `Samsung` | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) |
| `Spotify` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Superonline` | ✅ (140) | ✅ (140) | ✅ (140) | ✅ (140) | ✅ (140) | ✅ (140) | ✅ (141) |
| `TVPlus` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Tabii` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Tivibu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `TurkNet` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ✅ (428) | ✅ (428) | ✅ (428) | ✅ (428) | ✅ (428) | ✅ (428) | ✅ (421) |
| `Turkcell` | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (228) |
| `Vodafone` | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (109) |
| `Xiaomi` | ✅ (553) | ✅ (551) | ✅ (553) | ✅ (551) | ✅ (547) | ✅ (547) | ✅ (548) |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ✅ (4) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Avansas` | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (504) | ✅ (504) | ✅ (504) |
| `Biletinial` | ✅ (1,894) | ✅ (1,935) | ✅ (1,908) | ✅ (2,212) | ✅ (2,200) | ✅ (2,248) | ✅ (1,792) |
| `DR` | ✅ (81,378) | ✅ (103,018) | ✅ (101,203) | ✅ (115,835) | ✅ (95,383) | ✅ (114,368) | ✅ (115,804) |
| `Decathlon` | ✅ (3,056) | ✅ (3,053) | ✅ (3,045) | ✅ (3,036) | ✅ (3,013) | ✅ (3,018) | ✅ (3,028) |
| `Diyanet` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (16) |
| `DugunBuketi` | ✅ (1,707) | ✅ (1,730) | ✅ (1,739) | ✅ (1,689) | ✅ (1,724) | ✅ (1,686) | ✅ (1,692) |
| `DugunCom` | ✅ (262) | ✅ (267) | ✅ (267) | ✅ (269) | ✅ (253) | ✅ (263) | ✅ (265) |
| `Getir` | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) |
| `Grupanya` | ✅ (63) | ✅ (63) | ✅ (59) | ✅ (57) | ✅ (58) | ✅ (60) | ✅ (59) |
| `HisarTurizm` | ✅ (993) | ✅ (991) | ✅ (988) | ✅ (977) | ✅ (984) | ✅ (965) | ✅ (942) |
| `IVHO` | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Jolly` | ✅ (599) | ✅ (590) | ✅ (585) | ✅ (574) | ✅ (542) | ✅ (536) | ✅ (542) |
| `KidZania` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Korayspor` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `MACFit` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ✅ (58) | ✅ (59) | ✅ (58) | ✅ (59) | ✅ (58) | ✅ (58) | ✅ (58) |
| `Nezih` | ✅ (12,234) | ✅ (12,230) | ✅ (12,229) | ✅ (12,094) | ✅ (12,087) | ✅ (12,064) | ✅ (48) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (29,272) | ✅ (27,786) | ✅ (27,805) |
| `Petchef` | ✅ (350) | ✅ (350) | ✅ (351) | ✅ (349) | ✅ (349) | ✅ (349) | ✅ (350) |
| `Petlebi` | ✅ (8,941) | ✅ (8,925) | ✅ (8,901) | ✅ (8,893) | ✅ (8,845) | ✅ (8,850) | ✅ (8,856) |
| `Petzzshop` | ✅ (2,984) | ✅ (3,001) | ✅ (2,948) | ✅ (2,921) | ✅ (2,886) | ✅ (2,955) | ✅ (2,942) |
| `SPX` | ✅ (1,371) | ✅ (1,373) | ✅ (1,376) | ✅ (1,379) | ✅ (1,383) | ✅ (1,489) | ✅ (1,500) |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Sportive` | ✅ (1,342) | ✅ (1,340) | ✅ (1,333) | ✅ (1,354) | ✅ (1,204) | ✅ (1,227) | ✅ (1,228) |
| `TemizMama` | ✅ (222) | ✅ (222) | ✅ (222) | ✅ (222) | ✅ (222) | ✅ (222) | ✅ (222) |
| `ToyzzShop` | ✅ (10,078) | ✅ (10,078) | ✅ (10,076) | ✅ (10,076) | ✅ (10,056) | ✅ (10,056) | ✅ (10,060) |
| `VetArt` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ✅ (4,682) | ✅ (4,682) | ✅ (4,682) | ✅ (4,681) | ✅ (4,681) | ✅ (4,681) | ✅ (4,681) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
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

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ✅ (198) | ✅ (199) | ✅ (191) | ✅ (161) | ✅ (155) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ✅ (471) | ✅ (475) | ✅ (476) | ✅ (473) | ✅ (475) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ✅ (167) | ✅ (164) | ✅ (140) | ✅ (130) | ✅ (121) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ✅ (18) | ✅ (19) | ✅ (15) | ✅ (14) | ✅ (13) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ✅ (70) | ✅ (72) | ✅ (72) | ✅ (53) | ✅ (53) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ✅ (487) | ✅ (490) | ✅ (492) | ✅ (489) | ✅ (492) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ✅ (488) | ✅ (486) | ✅ (439) | ✅ (411) | ✅ (429) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (45) | ✅ (38) | ✅ (36) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ✅ (144) | ✅ (148) | ✅ (134) | ✅ (123) | ✅ (118) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Restaurants/Burger King` | ❌ MISSING | ✅ (109) | ✅ (97) | ✅ (100) | ✅ (101) | ✅ (101) | ❌ MISSING |
| `Restaurants/Domino's` | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (48) | ✅ (52) | ❌ MISSING | ✅ (52) | ✅ (52) | ❌ MISSING |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (103) | ✅ (108) | ❌ MISSING | ✅ (108) | ✅ (105) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (88) | ✅ (88) | ❌ MISSING | ✅ (89) | ✅ (89) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (9/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` | `2026-12-03` | `2026-12-04` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (497) | ✅ (486) | ✅ (498) | ✅ (485) | ✅ (496) | ✅ (493) | ✅ (491) |
| `Cosmetics/BeymenBeauty` | ✅ (19,499) | ✅ (19,369) | ✅ (19,151) | ✅ (19,137) | ✅ (19,179) | ✅ (19,213) | ✅ (19,331) |
| `Cosmetics/Dermoeczanem` | ✅ (11,276) | ✅ (11,275) | ✅ (11,276) | ✅ (11,272) | ✅ (11,262) | ✅ (11,261) | ✅ (11,294) |
| `Cosmetics/Dermomarket` | ✅ (12,666) | ✅ (12,642) | ✅ (12,486) | ✅ (12,561) | ✅ (12,544) | ✅ (12,555) | ✅ (12,582) |
| `Cosmetics/Eveshop` | ✅ (8,282) | ✅ (8,282) | ✅ (8,283) | ✅ (8,283) | ✅ (8,293) | ✅ (8,321) | ✅ (8,322) |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) |
| `Cosmetics/GoldenRose` | ✅ (1,940) | ✅ (1,940) | ✅ (1,940) | ✅ (1,936) | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) |
| `Cosmetics/Gratis` | ✅ (13,362) | ✅ (13,361) | ✅ (13,361) | ✅ (13,565) | ✅ (13,580) | ✅ (13,749) | ✅ (13,653) |
| `Cosmetics/Kozmela` | ✅ (7,933) | ✅ (7,933) | ✅ (7,933) | ✅ (8,278) | ✅ (8,318) | ✅ (8,304) | ✅ (8,338) |
| `Cosmetics/LOccitane` | ✅ (435) | ✅ (442) | ✅ (442) | ✅ (442) | ✅ (444) | ✅ (448) | ✅ (448) |
| `Cosmetics/M&S` | ✅ (86) | ✅ (84) | ✅ (80) | ✅ (83) | ✅ (84) | ✅ (82) | ✅ (83) |
| `Cosmetics/Pazarium` | ✅ (456) | ✅ (452) | ✅ (447) | ✅ (448) | ✅ (447) | ✅ (446) | ✅ (446) |
| `Cosmetics/Rossmann` | ✅ (9,294) | ✅ (9,302) | ✅ (9,281) | ✅ (9,211) | ✅ (9,213) | ✅ (9,262) | ✅ (9,268) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,269) | ✅ (1,269) | ✅ (1,272) | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) | ✅ (1,261) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (67) | ✅ (66) | ✅ (66) | ✅ (71) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15,002) | ✅ (15,285) | ✅ (15,272) |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (169) | ✅ (168) | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (168) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (179) | ✅ (176) | ✅ (176) | ✅ (218) | ✅ (216) | ✅ (218) | ✅ (218) |
| `PersonalEffects/Derimod` | ✅ (506) | ✅ (505) | ✅ (500) | ✅ (501) | ✅ (514) | ✅ (535) | ✅ (532) |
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
| `01_Food` | `Ideal` | ❌ MISSING |
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Hepsiemlak` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-03)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `09_Recreation` | `Nezih` | 12,064 | 48 | -12,016 | **-99.6%** | ⚠️ Severe Loss |
| `09_Recreation` | `Diyanet` | 28 | 16 | -12 | **-42.9%** | ⚠️ Partial Loss |
| `09_Recreation` | `Biletinial` | 2,248 | 1,792 | -456 | **-20.3%** | ⚠️ Partial Loss |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 708 | 576 | -132 | **-18.6%** | ⚠️ Partial Loss |
| `03_Clothing` | `Stradivarius` | 4,122 | 3,440 | -682 | **-16.5%** | ⚠️ Partial Loss |
| `03_Clothing` | `Mudo` | 2,045 | 1,750 | -295 | **-14.4%** | ⚠️ Partial Loss |
| `03_Clothing` | `Bershka/ProductData` | 5,434 | 4,824 | -610 | **-11.2%** | ⚠️ Partial Loss |

</details>
