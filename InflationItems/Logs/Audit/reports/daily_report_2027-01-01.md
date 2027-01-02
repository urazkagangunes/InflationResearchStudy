# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2027-01-01` | **Updated At:** `2027-01-02 04:05:47` | **Overall Success:** `230/342` (**67.3%**) | **Total Items Collected:** `892,335`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2027-01-01) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2027-01-01`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.93%** today (`1d`), **+1.44%** this week (`7d`), **+2.07%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `102.89` (base `2026-11-24=100`) | **Cumulative:** `+2.89%` | **Month-to-Date (`2027-01`):** `+0.93%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-31` | Weekly (7d)<br>`vs 2026-12-25` | Monthly (30d)<br>`vs 2026-12-02` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.93%** | **+1.44%** | **+2.07%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +1.24% | +1.39% | +1.93% |
| **Simple Average** *(Carli — equal product weight)* | +0.77% | +2.83% | +0.66% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.21% | +0.37% | +1.01% |
| **Rent Only** *(Housing `0411`)* | -0.32% | +4.23% | +6.05% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.93%** | **+1.48%** | **+2.46%** |
| **Matched Products** *(same item on both dates)* | 760,575 | 734,944 | 337,196 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 83.9% | 83.2% | 83.1% |
| **Subcategory Coverage** *(COICOP subcategories)* | 310/428 (72.4%) | 309/428 (72.2%) | 307/428 (71.7%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 7.7% Up · 🔻 6.0% Down · ➖ 86.3% Same | 🔺 23.6% Up · 🔻 5.2% Down · ➖ 71.2% Same | 🔺 17.4% Up · 🔻 12.4% Down · ➖ 70.2% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 17/24 | **+0.54%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.68%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.86%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.28%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+3.21%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 15/21 | **+1.31%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+3.96%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+5.31%**<br><sub>93.9% wt · 8/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 27/32 | **+0.53%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.50%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.70%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **+5.47%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+5.48%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+5.72%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 31/36 | **+0.20%**<br><sub>97.2% wt · 29/34 subcats</sub> | **+0.03%**<br><sub>94.2% wt · 29/34 subcats</sub> | **-0.83%**<br><sub>93.7% wt · 28/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 41/44 | **+0.53%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.77%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+2.55%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 29/31 | **+0.32%**<br><sub>100.0% wt · 29/30 subcats</sub> | **+0.34%**<br><sub>95.7% wt · 28/30 subcats</sub> | **-0.29%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+2.14%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+2.63%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+1.94%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 3/9 | **+1.71%**<br><sub>51.9% wt · 4/7 subcats</sub> | **+1.71%**<br><sub>51.9% wt · 4/7 subcats</sub> | **+1.87%**<br><sub>51.9% wt · 4/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 17 / 24 | 70.8% | 74,172 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,964 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 15 / 21 | 71.4% | 69,081 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 27 / 32 | 84.4% | 141,266 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 24,428 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 31 / 36 | 86.1% | 21,349 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 41 / 44 | 93.2% | 388,462 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 29 / 31 | 93.5% | 166,440 rows | 🟡 **Partial Success** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,154 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 3 / 9 | 33.3% | 19 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (17/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,595) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) | ✅ (8,632) | ✅ (8,669) | ✅ (8,672) |
| `Arden` | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) | ✅ (3,291) | ✅ (3,291) | ✅ (3,293) |
| `Basdas` | ✅ (2,541) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ✅ (2,545) | ✅ (2,545) | ✅ (2,387) |
| `Baskent` | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,592) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) | ✅ (1,544) | ✅ (1,580) | ✅ (1,569) |
| `Cagri` | ✅ (7,198) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) | ✅ (7,201) | ✅ (7,297) | ✅ (7,189) |
| `CarrefourSA` | ✅ (3,922) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) | ✅ (3,679) | ✅ (3,711) | ✅ (3,675) |
| `Getir` | ✅ (4,149) | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) | ✅ (3,832) | ✅ (5,664) | ❌ MISSING |
| `Gurmar` | ✅ (3,410) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) | ✅ (3,338) | ✅ (3,365) | ✅ (3,380) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,974) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) | ✅ (4,903) | ✅ (4,899) | ✅ (4,882) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,627) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) | ✅ (2,633) | ✅ (2,635) | ✅ (2,653) |
| `Kale` | ✅ (3,297) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) | ✅ (3,261) | ✅ (3,264) | ✅ (3,252) |
| `Kim` | ✅ (2,275) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) | ✅ (2,226) | ✅ (2,228) | ✅ (2,216) |
| `Macrocenter` | ✅ (8,045) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) | ✅ (7,803) | ✅ (7,904) | ✅ (7,994) |
| `Marketzade` | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) | ✅ (2,715) | ✅ (2,714) | ✅ (2,709) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,340) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) | ✅ (5,484) | ✅ (5,562) | ✅ (5,601) |
| `Pazarama` | ✅ (10,890) | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) | ✅ (10,889) | ✅ (8,940) | ❌ MISSING |
| `Sariyer` | ✅ (6,308) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) | ✅ (6,340) | ✅ (6,353) | ✅ (6,253) |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING |
| `sehzade` | ✅ (8,225) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) | ✅ (8,232) | ✅ (8,335) | ✅ (8,355) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) |
| `AydinHavadisleri` | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ❌ MISSING | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ❌ MISSING | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (570) | ✅ (570) | ✅ (570) |
| `KarekodSigara` | ❌ MISSING | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) |
| `MilliGazete` | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (146) | ✅ (146) | ✅ (146) |
| `RizeTakip` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ❌ MISSING | ✅ (873) | ✅ (858) | ✅ (858) | ✅ (858) | ✅ (858) | ✅ (858) |
| `WOWTURKEY` | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (59) | ✅ (59) | ✅ (59) |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,570) | ✅ (3,543) | ✅ (3,519) | ✅ (3,503) | ✅ (3,509) | ✅ (3,241) | ❌ MISSING |
| `Avva` | ✅ (1,606) | ✅ (1,589) | ✅ (1,583) | ✅ (1,595) | ✅ (1,579) | ✅ (1,584) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,091) | ✅ (5,116) | ✅ (5,051) | ✅ (4,989) | ✅ (5,061) | ✅ (5,250) | ❌ MISSING |
| `Civil` | ✅ (8,555) | ✅ (8,552) | ✅ (8,470) | ✅ (10,525) | ✅ (10,392) | ✅ (10,730) | ❌ MISSING |
| `Colins` | ✅ (5,799) | ✅ (5,778) | ✅ (5,758) | ✅ (5,743) | ✅ (5,766) | ✅ (5,751) | ❌ MISSING |
| `Defacto` | ✅ (9,007) | ✅ (9,017) | ✅ (8,801) | ✅ (8,853) | ✅ (8,844) | ✅ (8,841) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (16,583) | ✅ (16,674) | ✅ (16,809) | ✅ (16,807) | ✅ (16,750) | ✅ (16,779) | ❌ MISSING |
| `Koton` | ✅ (33,590) | ✅ (34,240) | ✅ (32,524) | ✅ (31,674) | ✅ (31,928) | ✅ (31,931) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,994) | ✅ (19,451) | ✅ (19,365) | ✅ (19,157) | ✅ (19,148) | ✅ (19,421) | ❌ MISSING |
| `Loft` | ✅ (4,872) | ✅ (4,834) | ✅ (4,817) | ✅ (4,803) | ✅ (4,787) | ✅ (4,806) | ❌ MISSING |
| `Lufian` | ✅ (2,638) | ✅ (2,718) | ✅ (2,694) | ✅ (2,486) | ✅ (2,496) | ✅ (2,506) | ❌ MISSING |
| `Mudo` | ✅ (2,101) | ✅ (2,110) | ✅ (2,063) | ✅ (2,077) | ✅ (2,043) | ✅ (2,022) | ❌ MISSING |
| `Pazarama` | ✅ (6,618) | ✅ (6,655) | ✅ (6,602) | ✅ (6,601) | ✅ (6,621) | ✅ (5,954) | ❌ MISSING |
| `PullandBear` | ✅ (2,667) | ✅ (2,684) | ✅ (2,615) | ✅ (2,606) | ✅ (2,626) | ✅ (2,587) | ❌ MISSING |
| `Stradivarius` | ✅ (4,046) | ✅ (3,867) | ✅ (3,855) | ✅ (4,041) | ✅ (3,989) | ✅ (3,977) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,397) | ✅ (7,451) | ✅ (7,424) | ✅ (7,496) | ✅ (7,505) | ✅ (7,493) | ❌ MISSING |
| `Zara` | ✅ (7,259) | ✅ (7,181) | ✅ (7,113) | ✅ (7,180) | ✅ (7,293) | ✅ (7,381) | ❌ MISSING |
| `adL` | ✅ (2,732) | ✅ (2,876) | ✅ (2,808) | ✅ (2,846) | ✅ (2,924) | ✅ (2,902) | ❌ MISSING |
| `addax` | ✅ (1,587) | ✅ (1,536) | ✅ (1,525) | ✅ (1,507) | ✅ (1,505) | ✅ (1,531) | ❌ MISSING |
| `beymenclub` | ✅ (1,804) | ✅ (1,809) | ✅ (1,802) | ✅ (1,797) | ✅ (1,802) | ✅ (1,800) | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (15/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) |
| `Armut` | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) |
| `Aygaz` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `EPDK` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (51,620) | ✅ (51,547) | ✅ (51,838) |
| `Hepsiemlak` | ❌ MISSING | ✅ (52,778) | ✅ (34,758) | ✅ (17,836) | ✅ (34,740) | ✅ (34,736) | ✅ (16,780) |
| `IGDAS` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `ISKI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `IZSU` | ✅ (4) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Ipragaz` | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (9) |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milangaz` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `Mogaz` | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) |
| `Odunal` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (27/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,540) | ✅ (12,547) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23,248) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) | ✅ (1,283) | ✅ (2,889) | ✅ (2,892) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ✅ (249) | ✅ (249) | ✅ (248) | ✅ (248) | ✅ (283) | ✅ (254) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,268) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,658) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) | ✅ (2,321) | ✅ (3,418) | ✅ (3,418) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) | ✅ (19,064) | ✅ (19,064) | ✅ (19,053) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,187) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) | ✅ (2,106) | ✅ (2,180) | ✅ (2,218) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ✅ (171) | ✅ (171) | ✅ (269) | ✅ (285) | ✅ (286) | ✅ (286) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) | ✅ (8,277) | ✅ (8,261) | ✅ (8,246) |
| `Getir` | ✅ (903) | ✅ (906) | ✅ (903) | ✅ (904) | ✅ (904) | ✅ (904) | ❌ MISSING |
| `HomeGoods/Armut` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) | ✅ (1,445) | ✅ (1,447) | ✅ (1,451) |
| `HomeGoods/Chakra` | ❌ MISSING | ✅ (1,030) | ✅ (991) | ✅ (987) | ✅ (977) | ✅ (1,024) | ✅ (1,044) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) | ✅ (4,299) | ✅ (4,287) | ✅ (4,275) |
| `HomeGoods/Ikea` | ❌ MISSING | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) | ✅ (20,398) | ✅ (20,398) | ✅ (20,398) |
| `HomeGoods/Istikbal` | ❌ MISSING | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) |
| `HomeGoods/Karaca` | ❌ MISSING | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) | ✅ (21,154) | ✅ (21,476) | ✅ (22,032) |
| `HomeGoods/LCW Home` | ❌ MISSING | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) | ✅ (3,504) | ✅ (3,533) | ✅ (3,554) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ✅ (471) | ✅ (463) | ✅ (458) | ✅ (469) | ✅ (464) | ✅ (465) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ✅ (513) | ✅ (660) | ✅ (613) | ✅ (591) | ✅ (569) | ✅ (561) |
| `HomeGoods/Vestel` | ❌ MISSING | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) |
| `HomeGoods/Vivense` | ❌ MISSING | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) | ✅ (23,792) | ✅ (23,740) | ✅ (23,776) |
| `HomeGoods/jysk` | ❌ MISSING | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) | ✅ (3,381) | ✅ (3,385) | ✅ (3,386) |
| `Pazarama` | ✅ (35,924) | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) | ✅ (35,966) | ✅ (28,993) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (547) |
| `Fizyoterapistimiz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,047) | ✅ (8,047) |
| `KasTipMerkezi` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) |
| `LensMarket` | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (137) | ✅ (137) | ✅ (137) |
| `LensOptik` | ❌ MISSING | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) |
| `LensOptikal` | ❌ MISSING | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) |
| `Lensci` | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ✅ (720) | ✅ (720) | ✅ (725) | ✅ (716) | ✅ (716) | ✅ (716) |
| `Poylin` | ❌ MISSING | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) |
| `Selcukecza` | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) | ✅ (5,813) | ✅ (6,205) | ✅ (6,205) |
| `SgkKatilimPayi` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (31/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,856) |
| `FuelAndTariffs/Opet` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,019) | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) | ✅ (23,038) | ✅ (17,596) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (50) | ✅ (28) | ✅ (55) | ✅ (46) | ✅ (43) | ✅ (44) | ✅ (52) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (14) | ✅ (14) | ✅ (13) | ✅ (15) | ✅ (11) | ✅ (16) | ✅ (15) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (40) | ✅ (38) | ✅ (36) | ✅ (42) | ✅ (49) | ✅ (37) | ✅ (38) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (10) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) | ✅ (3) | ✅ (1) | ✅ (2) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ✅ (42) | ✅ (46) | ✅ (46) | ✅ (43) | ✅ (48) | ✅ (50) | ✅ (50) |
| `VehiclePrices/Decathlon` | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (94) | ✅ (94) | ✅ (93) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (21) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (41/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Apple` | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) |
| `AppleTR` | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) | ✅ (1,169) | ✅ (1,169) | ✅ (1,169) |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Arcelik` | ✅ (456) | ✅ (454) | ✅ (454) | ✅ (485) | ✅ (431) | ✅ (432) | ✅ (243) |
| `Beko` | ✅ (447) | ✅ (437) | ✅ (433) | ✅ (419) | ✅ (406) | ✅ (447) | ✅ (264) |
| `Beymen` | ✅ (12,351) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) | ✅ (12,509) | ✅ (12,507) | ✅ (12,507) |
| `Casper` | ✅ (201) | ✅ (210) | ✅ (210) | ✅ (203) | ✅ (190) | ✅ (186) | ✅ (224) |
| `DR` | ✅ (1,695) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) | ✅ (1,674) | ✅ (1,662) | ✅ (1,641) |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `GAIN` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (15) |
| `GSMIletisim` | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,176) | ✅ (4,176) |
| `HBOMax` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Huawei` | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (594) |
| `Itopya` | ✅ (2,271) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) | ✅ (2,220) | ✅ (2,225) | ✅ (2,228) |
| `Kablonet` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MUBI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Milleni` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `MonsterNotebook` | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |
| `NetGSM` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Netflix` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,186) | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) | ✅ (8,181) | ✅ (5,884) | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,297) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) | ✅ (1,290) | ✅ (1,352) | ✅ (1,370) |
| `Samsung` | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) |
| `Spotify` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Superonline` | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (142) | ✅ (142) |
| `TVPlus` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Tabii` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Teknosa` | ✅ (354,546) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) | ✅ (350,692) | ✅ (352,002) | ✅ (353,111) |
| `Tivibu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) | ✅ (420) | ✅ (420) | ✅ (420) |
| `TurkTelekomEmagaza` | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) | ✅ (133) | ✅ (130) | ✅ (134) |
| `Turkcell` | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ✅ (221) | ✅ (220) | ✅ (217) |
| `TurkcellPasaj` | ✅ (833) | ✅ (808) | ✅ (799) | ✅ (772) | ✅ (765) | ✅ (761) | ✅ (770) |
| `Vestel` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Vodafone` | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (104) |
| `VodafoneMagaza` | ✅ (2,792) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) | ✅ (2,817) | ✅ (2,826) | ✅ (2,837) |
| `Xiaomi` | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) | ✅ (574) | ✅ (587) | ✅ (575) |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (29/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Avansas` | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) | ✅ (499) | ✅ (504) | ✅ (502) |
| `Biletinial` | ✅ (1,961) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) | ✅ (1,380) | ✅ (1,546) | ✅ (1,447) |
| `DR` | ✅ (116,840) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) | ✅ (119,213) | ✅ (117,734) | ✅ (114,787) |
| `Decathlon` | ✅ (3,165) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) | ✅ (3,169) | ✅ (3,168) | ✅ (3,165) |
| `Diyanet` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) |
| `DugunBuketi` | ✅ (1,734) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) | ✅ (1,731) | ✅ (1,692) | ✅ (1,714) |
| `DugunCom` | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) | ✅ (289) | ✅ (296) | ✅ (294) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) | ✅ (72) | ✅ (67) | ✅ (66) |
| `HisarTurizm` | ✅ (734) | ✅ (722) | ✅ (722) | ✅ (708) | ✅ (704) | ✅ (686) | ✅ (682) |
| `IVHO` | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Jolly` | ✅ (518) | ✅ (493) | ✅ (518) | ✅ (543) | ✅ (553) | ✅ (550) | ✅ (561) |
| `KidZania` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Korayspor` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `MACFit` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `Nezih` | ✅ (12,163) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) | ✅ (12,107) | ✅ (12,047) | ✅ (11,967) |
| `Pazarama` | ✅ (28,327) | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) | ✅ (28,648) | ✅ (21,032) | ❌ MISSING |
| `Petchef` | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) | ✅ (343) | ✅ (343) | ✅ (339) |
| `Petlebi` | ✅ (8,723) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) | ✅ (8,822) | ✅ (8,782) | ✅ (8,884) |
| `Petzzshop` | ✅ (2,988) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) | ❌ MISSING | ✅ (3,034) | ✅ (3,016) |
| `SPX` | ✅ (1,628) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) | ✅ (1,327) | ✅ (1,490) | ✅ (1,514) |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Sportive` | ✅ (1,324) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) | ✅ (1,219) | ✅ (1,301) | ✅ (1,317) |
| `TemizMama` | ✅ (218) | ✅ (216) | ✅ (216) | ✅ (211) | ✅ (210) | ✅ (210) | ✅ (210) |
| `ToyzzShop` | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) |
| `VetArt` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ✅ (4,714) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) | ✅ (4,724) | ✅ (4,724) | ✅ (4,724) |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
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

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (187) | ✅ (190) | ✅ (191) | ✅ (197) | ✅ (202) | ✅ (205) | ✅ (211) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (496) | ✅ (496) | ✅ (495) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (159) | ✅ (157) | ✅ (157) | ✅ (162) | ✅ (167) | ✅ (167) | ✅ (167) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (34) | ✅ (34) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (20) | ✅ (21) | ✅ (22) | ✅ (21) | ✅ (22) | ✅ (23) | ✅ (22) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) | ✅ (65) | ✅ (65) | ✅ (67) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (497) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) | ✅ (497) | ✅ (496) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) | ✅ (55) | ✅ (55) | ✅ (56) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) | ✅ (147) | ✅ (149) | ✅ (148) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (25) |
| `Restaurants/Burger King` | ✅ (103) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (111) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (67) | ✅ (67) | ✅ (67) |
| `Restaurants/Komagene` | ✅ (60) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (18) | ✅ (20) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (50) | ✅ (54) | ✅ (56) | ✅ (49) | ✅ (56) | ✅ (54) | ✅ (56) |
| `Restaurants/Starbucks` | ✅ (104) | ✅ (97) | ✅ (95) | ✅ (103) | ✅ (88) | ✅ (90) | ✅ (99) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) | ✅ (89) | ✅ (89) | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (3/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (512) | ✅ (507) | ✅ (485) | ✅ (447) | ✅ (506) | ✅ (466) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (18,915) | ✅ (18,828) | ✅ (18,699) | ✅ (18,762) | ✅ (18,686) | ✅ (18,575) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,310) | ✅ (11,309) | ✅ (11,309) | ✅ (11,252) | ✅ (11,341) | ✅ (11,347) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,260) | ✅ (12,218) | ✅ (12,078) | ✅ (12,161) | ✅ (12,170) | ✅ (12,191) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,546) | ✅ (8,564) | ✅ (8,564) | ✅ (8,567) | ✅ (8,568) | ✅ (8,568) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (369) | ✅ (376) | ✅ (376) | ✅ (376) | ✅ (377) | ✅ (377) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,442) | ✅ (1,441) | ✅ (1,441) | ✅ (1,411) | ✅ (1,411) | ✅ (1,408) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (13,154) | ✅ (13,205) | ✅ (13,202) | ✅ (13,316) | ✅ (11,790) | ✅ (12,115) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (7,925) | ✅ (7,961) | ✅ (7,961) | ✅ (7,990) | ✅ (7,991) | ✅ (7,994) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (85) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (391) | ✅ (389) | ✅ (386) | ✅ (385) | ✅ (384) | ✅ (383) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,522) | ✅ (9,572) | ✅ (9,553) | ✅ (9,584) | ✅ (9,598) | ✅ (9,625) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (8,198) | ✅ (8,197) | ✅ (8,197) | ✅ (8,203) | ✅ (8,100) | ✅ (8,124) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,276) | ✅ (1,276) | ✅ (1,275) | ✅ (1,275) | ✅ (1,275) | ✅ (1,275) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (67) | ✅ (64) | ✅ (64) | ✅ (67) | ✅ (67) | ✅ (74) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,463) | ✅ (15,488) | ✅ (15,478) | ✅ (15,480) | ✅ (15,470) | ✅ (12,718) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (168) | ✅ (168) | ✅ (162) | ✅ (162) | ✅ (162) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (202) | ✅ (199) | ✅ (195) | ✅ (240) | ✅ (244) | ✅ (245) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (550) | ✅ (547) | ✅ (541) | ✅ (538) | ✅ (541) | ✅ (540) | ❌ MISSING |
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
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `Pazarama` | ❌ MISSING |
| `01_Food` | `Tarım Kredi Kooperatif` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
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
| `04_Housing` | `Ipragaz` | ❌ MISSING |
| `04_Housing` | `Komurdeposu` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `TKI` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `04_Housing` | `Ulusoy` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/LCW Home` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Train` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Hyundai` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Renault` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `09_Recreation` | `Getir` | ❌ MISSING |
| `09_Recreation` | `Pazarama` | ❌ MISSING |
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
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-31)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `04_Housing` | `Hepsiemlak` | 34,736 | 16,780 | -17,956 | **-51.7%** | ⚠️ Severe Loss |
| `08_Communication` | `Arcelik` | 432 | 243 | -189 | **-43.8%** | ⚠️ Partial Loss |
| `08_Communication` | `Beko` | 447 | 264 | -183 | **-40.9%** | ⚠️ Partial Loss |
| `08_Communication` | `GIBIRNet` | 22 | 15 | -7 | **-31.8%** | ⚠️ Partial Loss |
| `04_Housing` | `Izmirgaz` | 11 | 9 | -2 | **-18.2%** | ⚠️ Partial Loss |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Hausmart` | 283 | 254 | -29 | **-10.2%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (62 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **71** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **70** | 5,626 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **69** | 69 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **68** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **68** | 120 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **67** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **67** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **67** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **67** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **66** | 59 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **63** | 695 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **63** | 155 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **63** | 82 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **63** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **63** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **63** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **62** | 322 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **62** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **57** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **55** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **55** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **52** | 44 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **43** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **42** | 11 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **41** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **37** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **35** | 566 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **31** | 55 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **30** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **29** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **29** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **29** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **29** | 13 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **25** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **25** | 15 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **23** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **23** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **23** | 80 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **18** | 7,761 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **14** | 56 |
| `06_Health` | `Poylin` | 2026-12-23 | **10** | 159 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **10** | 35 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **10** | 19 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-24 | **9** | 1,502 |
| `06_Health` | `GozumOptik` | 2026-12-24 | **9** | 31 |
| `05_Furnishings` | `HomeGoods/Istikbal` | 2026-12-25 | **8** | 1,265 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-25 | **8** | 301 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-26 | **7** | 145 |
| `11_Restaurants` | `Restaurants/Komagene` | 2026-12-26 | **7** | 61 |
| `06_Health` | `LensOptikal` | 2026-12-27 | **6** | 105 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-12-28 | **5** | 858 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-12-28 | **5** | 91 |
| `06_Health` | `LensOptik` | 2026-12-29 | **4** | 178 |
| `06_Health` | `Lensci` | 2026-12-29 | **4** | 63 |
| `06_Health` | `Armut` | 2026-12-29 | **4** | 16 |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 2026-12-30 | **3** | 570 |
| `09_Recreation` | `TemizMama` | 2026-12-30 | **3** | 210 |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | 2026-12-30 | **3** | 146 |
| `06_Health` | `LensMarket` | 2026-12-30 | **3** | 137 |
| `11_Restaurants` | `Restaurants/Terra Pizza` | 2026-12-30 | **3** | 89 |
| `02_Alcohol_Tobacco` | `MilliGazete` | 2026-12-30 | **3** | 72 |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | 2026-12-30 | **3** | 59 |

</details>
