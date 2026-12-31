# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-31` | **Updated At:** `2026-12-31 19:02:25` | **Overall Success:** `85/342` (**24.9%**) | **Total Items Collected:** `349,578`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-31) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-31`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.76%** today (`1d`), **+2.04%** this week (`7d`), **-0.51%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `102.57` (base `2026-11-24=100`) | **Cumulative:** `+2.57%` | **Month-to-Date (`2026-12`):** `+2.50%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-30` | Weekly (7d)<br>`vs 2026-12-24` | Monthly (30d)<br>`vs 2026-12-01` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.76%** | **+2.04%** | **-0.51%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.76% | +2.04% | -0.51% |
| **Simple Average** *(Carli — equal product weight)* | +0.19% | +0.41% | +0.33% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.01% | -0.01% | -0.04% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.76%** | **+1.07%** | **+2.27%** |
| **Matched Products** *(same item on both dates)* | 256,356 | 244,330 | 185,545 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 44.6% | 44.6% | 36.9% |
| **Subcategory Coverage** *(COICOP subcategories)* | 210/428 (49.1%) | 212/428 (49.5%) | 171/428 (40.0%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 2.1% Up · 🔻 0.9% Down · ➖ 97.0% Same | 🔺 7.4% Up · 🔻 4.1% Down · ➖ 88.5% Same | 🔺 11.5% Up · 🔻 9.8% Down · ➖ 78.7% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 2/24 | **+1.47%**<br><sub>88.9% wt · 69/130 subcats</sub> | **+3.15%**<br><sub>88.9% wt · 72/130 subcats</sub> | **-0.01%**<br><sub>78.4% wt · 49/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **+0.23%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.70%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.99%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **+0.62%**<br><sub>20.7% wt · 2/14 subcats</sub> | **+3.91%**<br><sub>20.7% wt · 2/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 2/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.23%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 1/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/44 | **+0.32%**<br><sub>42.9% wt · 5/11 subcats</sub> | **+1.39%**<br><sub>42.9% wt · 5/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | **-0.08%**<br><sub>46.4% wt · 13/30 subcats</sub> | **+0.91%**<br><sub>46.4% wt · 12/30 subcats</sub> | **+0.41%**<br><sub>11.2% wt · 1/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 0/9 | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **+0.04%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.03%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.28%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 2 / 24 | 8.3% | 14,604 rows | 🔴 **Critical Missing** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 146,561 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 2 / 32 | 6.2% | 29,897 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 20 | 5.0% | 52 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 1 / 36 | 2.8% | 17,596 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 44 | 2.3% | 5,884 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 21,144 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 0 / 9 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 110,131 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (2/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) | ❌ MISSING | ❌ MISSING |
| `Arden` | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) | ❌ MISSING | ❌ MISSING |
| `Basdas` | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ❌ MISSING | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ❌ MISSING | ❌ MISSING |
| `BizimMarket` | ✅ (1,596) | ✅ (1,592) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) | ❌ MISSING | ❌ MISSING |
| `Cagri` | ✅ (7,189) | ✅ (7,198) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) | ❌ MISSING | ❌ MISSING |
| `CarrefourSA` | ❌ MISSING | ✅ (3,922) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (6,352) | ✅ (4,149) | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) | ✅ (3,832) | ✅ (5,664) |
| `Gurmar` | ✅ (3,429) | ✅ (3,410) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) | ❌ MISSING | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,968) | ✅ (4,974) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) | ❌ MISSING | ❌ MISSING |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,625) | ✅ (2,627) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) | ❌ MISSING | ❌ MISSING |
| `Kale` | ✅ (3,304) | ✅ (3,297) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) | ❌ MISSING | ❌ MISSING |
| `Kim` | ✅ (2,242) | ✅ (2,275) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) | ❌ MISSING | ❌ MISSING |
| `Macrocenter` | ✅ (7,787) | ✅ (8,045) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) | ❌ MISSING | ❌ MISSING |
| `Marketzade` | ✅ (2,732) | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) | ❌ MISSING | ❌ MISSING |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,257) | ✅ (5,340) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (10,886) | ✅ (10,890) | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) | ✅ (10,889) | ✅ (8,940) |
| `Sariyer` | ✅ (6,305) | ✅ (6,308) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) | ❌ MISSING | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING | ❌ MISSING |
| `sehzade` | ✅ (8,217) | ✅ (8,225) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) | ❌ MISSING | ❌ MISSING |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING |
| `BirGun` | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ✅ (659) | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ✅ (145) | ✅ (145) | ✅ (145) | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `TekelList` | ❌ MISSING | ❌ MISSING | ✅ (873) | ✅ (858) | ✅ (858) | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,546) | ✅ (3,570) | ✅ (3,543) | ✅ (3,519) | ✅ (3,503) | ✅ (3,509) | ✅ (3,241) |
| `Avva` | ✅ (1,561) | ✅ (1,606) | ✅ (1,589) | ✅ (1,583) | ✅ (1,595) | ✅ (1,579) | ✅ (1,584) |
| `Bershka/ProductData` | ✅ (5,109) | ✅ (5,091) | ✅ (5,116) | ✅ (5,051) | ✅ (4,989) | ✅ (5,061) | ✅ (5,250) |
| `Civil` | ✅ (9,127) | ✅ (8,555) | ✅ (8,552) | ✅ (8,470) | ✅ (10,525) | ✅ (10,392) | ✅ (10,730) |
| `Colins` | ✅ (5,764) | ✅ (5,799) | ✅ (5,778) | ✅ (5,758) | ✅ (5,743) | ✅ (5,766) | ✅ (5,751) |
| `Defacto` | ✅ (9,200) | ✅ (9,007) | ✅ (9,017) | ✅ (8,801) | ✅ (8,853) | ✅ (8,844) | ✅ (8,841) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (16,569) | ✅ (16,583) | ✅ (16,674) | ✅ (16,809) | ✅ (16,807) | ✅ (16,750) | ✅ (16,779) |
| `Koton` | ✅ (33,105) | ✅ (33,590) | ✅ (34,240) | ✅ (32,524) | ✅ (31,674) | ✅ (31,928) | ✅ (31,931) |
| `LCWaikiki` | ✅ (19,059) | ✅ (18,994) | ✅ (19,451) | ✅ (19,365) | ✅ (19,157) | ✅ (19,148) | ✅ (19,421) |
| `Loft` | ✅ (4,845) | ✅ (4,872) | ✅ (4,834) | ✅ (4,817) | ✅ (4,803) | ✅ (4,787) | ✅ (4,806) |
| `Lufian` | ✅ (2,643) | ✅ (2,638) | ✅ (2,718) | ✅ (2,694) | ✅ (2,486) | ✅ (2,496) | ✅ (2,506) |
| `Mudo` | ✅ (2,115) | ✅ (2,101) | ✅ (2,110) | ✅ (2,063) | ✅ (2,077) | ✅ (2,043) | ✅ (2,022) |
| `Pazarama` | ✅ (6,616) | ✅ (6,618) | ✅ (6,655) | ✅ (6,602) | ✅ (6,601) | ✅ (6,621) | ✅ (5,954) |
| `PullandBear` | ✅ (2,674) | ✅ (2,667) | ✅ (2,684) | ✅ (2,615) | ✅ (2,606) | ✅ (2,626) | ✅ (2,587) |
| `Stradivarius` | ✅ (3,987) | ✅ (4,046) | ✅ (3,867) | ✅ (3,855) | ✅ (4,041) | ✅ (3,989) | ✅ (3,977) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,405) | ✅ (7,397) | ✅ (7,451) | ✅ (7,424) | ✅ (7,496) | ✅ (7,505) | ✅ (7,493) |
| `Zara` | ✅ (7,286) | ✅ (7,259) | ✅ (7,181) | ✅ (7,113) | ✅ (7,180) | ✅ (7,293) | ✅ (7,381) |
| `adL` | ✅ (2,739) | ✅ (2,732) | ✅ (2,876) | ✅ (2,808) | ✅ (2,846) | ✅ (2,924) | ✅ (2,902) |
| `addax` | ✅ (1,582) | ✅ (1,587) | ✅ (1,536) | ✅ (1,525) | ✅ (1,507) | ✅ (1,505) | ✅ (1,531) |
| `beymenclub` | ✅ (1,816) | ✅ (1,804) | ✅ (1,809) | ✅ (1,802) | ✅ (1,797) | ✅ (1,802) | ✅ (1,800) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `EPDK` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,763) | ❌ MISSING | ✅ (52,778) | ✅ (34,758) | ✅ (17,836) | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `ISKI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `IZSU` | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING |
| `Odunal` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (2/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) | ✅ (301) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ✅ (248) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ✅ (6,268) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ✅ (171) | ✅ (171) | ✅ (269) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (903) | ✅ (903) | ✅ (906) | ✅ (903) | ✅ (904) | ✅ (904) | ✅ (904) |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ✅ (1,030) | ✅ (991) | ✅ (987) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ✅ (471) | ✅ (463) | ✅ (458) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ✅ (513) | ✅ (660) | ✅ (613) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) | ✅ (312) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (35,955) | ✅ (35,924) | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) | ✅ (35,966) | ✅ (28,993) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ✅ (557) | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ✅ (178) | ✅ (178) | ✅ (178) | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ✅ (105) | ❌ MISSING | ❌ MISSING |
| `Lensci` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ✅ (720) | ✅ (720) | ✅ (725) | ❌ MISSING | ❌ MISSING |
| `Poylin` | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) | ✅ (159) | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `ido_org` | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (1/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/KGM` | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Opet` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ZES` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (22,983) | ✅ (23,019) | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) | ✅ (23,038) | ✅ (17,596) |
| `PublicTransportation/Boat` | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Ferry` | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ✅ (50) | ✅ (28) | ✅ (55) | ✅ (46) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (13) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ✅ (40) | ✅ (38) | ✅ (36) | ✅ (42) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Train` | ❌ MISSING | ✅ (10) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/EtasNakliyat` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/IKEA` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/IsikSurucu` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/TUVTURK` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |
| `Services/YurticiKargo` | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Akakce` | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (42) | ✅ (46) | ✅ (46) | ✅ (43) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Euromaster` | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Honda` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Renault` | ❌ MISSING | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Apple` | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING |
| `AppleTR` | ❌ MISSING | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Arcelik` | ❌ MISSING | ✅ (456) | ✅ (454) | ✅ (454) | ✅ (485) | ❌ MISSING | ❌ MISSING |
| `Beko` | ❌ MISSING | ✅ (447) | ✅ (437) | ✅ (433) | ✅ (419) | ❌ MISSING | ❌ MISSING |
| `Beymen` | ❌ MISSING | ✅ (12,351) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) | ❌ MISSING | ❌ MISSING |
| `Casper` | ❌ MISSING | ✅ (201) | ✅ (210) | ✅ (210) | ✅ (203) | ❌ MISSING | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (1,695) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `GAIN` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Huawei` | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING | ❌ MISSING |
| `Itopya` | ❌ MISSING | ✅ (2,271) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `MUBI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Milleni` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `MonsterNotebook` | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Netflix` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (8,164) | ✅ (8,186) | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) | ✅ (8,181) | ✅ (5,884) |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,297) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) | ❌ MISSING | ❌ MISSING |
| `Samsung` | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING | ❌ MISSING |
| `Spotify` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Superonline` | ❌ MISSING | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Tabii` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Teknosa` | ❌ MISSING | ✅ (354,546) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) | ❌ MISSING | ❌ MISSING |
| `TurkTelekomEmagaza` | ❌ MISSING | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING | ❌ MISSING |
| `TurkcellPasaj` | ❌ MISSING | ✅ (833) | ✅ (808) | ✅ (799) | ✅ (772) | ❌ MISSING | ❌ MISSING |
| `Vestel` | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING | ❌ MISSING |
| `VodafoneMagaza` | ❌ MISSING | ✅ (2,792) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (2/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `Avansas` | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ✅ (1,961) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) | ❌ MISSING | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (116,840) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ✅ (3,165) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ✅ (1,734) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ❌ MISSING | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ✅ (734) | ✅ (722) | ✅ (722) | ✅ (708) | ❌ MISSING | ❌ MISSING |
| `IVHO` | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING |
| `Jolly` | ❌ MISSING | ✅ (518) | ✅ (493) | ✅ (518) | ✅ (543) | ❌ MISSING | ❌ MISSING |
| `KidZania` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `MACFit` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `Nezih` | ❌ MISSING | ✅ (12,163) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (28,254) | ✅ (28,327) | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) | ✅ (28,648) | ✅ (21,032) |
| `Petchef` | ❌ MISSING | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ✅ (8,723) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ✅ (2,988) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) | ❌ MISSING | ❌ MISSING |
| `SPX` | ❌ MISSING | ✅ (1,628) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `Sportive` | ❌ MISSING | ✅ (1,324) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ✅ (218) | ✅ (216) | ✅ (216) | ✅ (211) | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ❌ MISSING | ❌ MISSING |
| `VetArt` | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,714) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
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


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ✅ (187) | ✅ (190) | ✅ (191) | ✅ (197) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (496) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ✅ (159) | ✅ (157) | ✅ (157) | ✅ (162) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (22) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ✅ (497) | ✅ (498) | ✅ (498) | ✅ (498) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) | ❌ MISSING | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Anzelha` | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Burger King` | ❌ MISSING | ✅ (103) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Domino's` | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Komagene` | ❌ MISSING | ✅ (60) | ✅ (61) | ✅ (61) | ✅ (61) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Publin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (50) | ✅ (54) | ✅ (56) | ✅ (49) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (104) | ✅ (97) | ✅ (95) | ✅ (103) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 12_Insurance — 7-Day CSV Matrix (0/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (496) | ✅ (512) | ✅ (507) | ✅ (485) | ✅ (447) | ✅ (506) | ✅ (466) |
| `Cosmetics/BeymenBeauty` | ✅ (18,945) | ✅ (18,915) | ✅ (18,828) | ✅ (18,699) | ✅ (18,762) | ✅ (18,686) | ✅ (18,575) |
| `Cosmetics/Dermoeczanem` | ✅ (11,306) | ✅ (11,310) | ✅ (11,309) | ✅ (11,309) | ✅ (11,252) | ✅ (11,341) | ✅ (11,347) |
| `Cosmetics/Dermomarket` | ✅ (12,300) | ✅ (12,260) | ✅ (12,218) | ✅ (12,078) | ✅ (12,161) | ✅ (12,170) | ✅ (12,191) |
| `Cosmetics/Eveshop` | ✅ (8,452) | ✅ (8,546) | ✅ (8,564) | ✅ (8,564) | ✅ (8,567) | ✅ (8,568) | ✅ (8,568) |
| `Cosmetics/Flormar` | ✅ (371) | ✅ (369) | ✅ (376) | ✅ (376) | ✅ (376) | ✅ (377) | ✅ (377) |
| `Cosmetics/GoldenRose` | ✅ (1,444) | ✅ (1,442) | ✅ (1,441) | ✅ (1,441) | ✅ (1,411) | ✅ (1,411) | ✅ (1,408) |
| `Cosmetics/Gratis` | ✅ (12,998) | ✅ (13,154) | ✅ (13,205) | ✅ (13,202) | ✅ (13,316) | ✅ (11,790) | ✅ (12,115) |
| `Cosmetics/Kozmela` | ✅ (7,925) | ✅ (7,925) | ✅ (7,961) | ✅ (7,961) | ✅ (7,990) | ✅ (7,991) | ✅ (7,994) |
| `Cosmetics/LOccitane` | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) |
| `Cosmetics/M&S` | ✅ (83) | ✅ (85) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `Cosmetics/Pazarium` | ✅ (394) | ✅ (391) | ✅ (389) | ✅ (386) | ✅ (385) | ✅ (384) | ✅ (383) |
| `Cosmetics/Rossmann` | ✅ (9,496) | ✅ (9,522) | ✅ (9,572) | ✅ (9,553) | ✅ (9,584) | ✅ (9,598) | ✅ (9,625) |
| `Cosmetics/Watsons` | ✅ (8,189) | ✅ (8,198) | ✅ (8,197) | ✅ (8,197) | ✅ (8,203) | ✅ (8,100) | ✅ (8,124) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,276) | ✅ (1,276) | ✅ (1,276) | ✅ (1,275) | ✅ (1,275) | ✅ (1,275) | ✅ (1,275) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (67) | ✅ (67) | ✅ (64) | ✅ (64) | ✅ (67) | ✅ (67) | ✅ (74) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,334) | ✅ (15,463) | ✅ (15,488) | ✅ (15,478) | ✅ (15,480) | ✅ (15,470) | ✅ (12,718) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (168) | ✅ (168) | ✅ (162) | ✅ (162) | ✅ (162) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (216) | ✅ (202) | ✅ (199) | ✅ (195) | ✅ (240) | ✅ (244) | ✅ (245) |
| `PersonalEffects/Derimod` | ✅ (548) | ✅ (550) | ✅ (547) | ✅ (541) | ✅ (538) | ✅ (541) | ✅ (540) |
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
| `01_Food` | `A101` | ❌ MISSING |
| `01_Food` | `Arden` | ❌ MISSING |
| `01_Food` | `Basdas` | ❌ MISSING |
| `01_Food` | `Baskent` | ❌ MISSING |
| `01_Food` | `BizimMarket` | ❌ MISSING |
| `01_Food` | `Cagri` | ❌ MISSING |
| `01_Food` | `CarrefourSA` | ❌ MISSING |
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
| `08_Communication` | `AppleTR` | ❌ MISSING |
| `08_Communication` | `AppleTVPlus` | ❌ MISSING |
| `08_Communication` | `Arcelik` | ❌ MISSING |
| `08_Communication` | `Beko` | ❌ MISSING |
| `08_Communication` | `Beymen` | ❌ MISSING |
| `08_Communication` | `Casper` | ❌ MISSING |
| `08_Communication` | `DR` | ❌ MISSING |
| `08_Communication` | `DisneyPlus` | ❌ MISSING |
| `08_Communication` | `GAIN` | ❌ MISSING |
| `08_Communication` | `GIBIRNet` | ❌ MISSING |
| `08_Communication` | `GSMIletisim` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Gurgencler` | ❌ MISSING |
| `08_Communication` | `HBOMax` | ❌ MISSING |
| `08_Communication` | `Huawei` | ❌ MISSING |
| `08_Communication` | `Itopya` | ❌ MISSING |
| `08_Communication` | `Kablonet` | ❌ MISSING |
| `08_Communication` | `MUBI` | ❌ MISSING |
| `08_Communication` | `Milleni` | ❌ MISSING |
| `08_Communication` | `MonsterNotebook` | ❌ MISSING |
| `08_Communication` | `NetGSM` | ❌ MISSING |
| `08_Communication` | `Netflix` | ❌ MISSING |
| `08_Communication` | `PozitifTeknoloji` | ❌ MISSING |
| `08_Communication` | `Samsung` | ❌ MISSING |
| `08_Communication` | `Spotify` | ❌ MISSING |
| `08_Communication` | `Superonline` | ❌ MISSING |
| `08_Communication` | `TVPlus` | ❌ MISSING |
| `08_Communication` | `Tabii` | ❌ MISSING |
| `08_Communication` | `Teknosa` | ❌ MISSING |
| `08_Communication` | `Tivibu` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `08_Communication` | `TurkNet` | ❌ MISSING |
| `08_Communication` | `TurkTelekom` | ❌ MISSING |
| `08_Communication` | `TurkTelekomEmagaza` | ❌ MISSING |
| `08_Communication` | `Turkcell` | ❌ MISSING |
| `08_Communication` | `TurkcellPasaj` | ❌ MISSING |
| `08_Communication` | `Vestel` | ❌ MISSING |
| `08_Communication` | `Vodafone` | ❌ MISSING |
| `08_Communication` | `VodafoneMagaza` | ❌ MISSING |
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
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `EarthquakeInsurance/DASK` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TurkiyeFinans` | ❌ MISSING |
| `12_Insurance` | `HomeInsurance/TurkiyeFinans` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-30)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `08_Communication` | `Pazarama` | 8,181 | 5,884 | -2,297 | **-28.1%** | ⚠️ Partial Loss |
| `09_Recreation` | `Pazarama` | 28,648 | 21,032 | -7,616 | **-26.6%** | ⚠️ Partial Loss |
| `07_Transport` | `Pazarama` | 23,038 | 17,596 | -5,442 | **-23.6%** | ⚠️ Partial Loss |
| `05_Furnishings` | `Pazarama` | 35,966 | 28,993 | -6,973 | **-19.4%** | ⚠️ Partial Loss |
| `01_Food` | `Pazarama` | 10,889 | 8,940 | -1,949 | **-17.9%** | ⚠️ Partial Loss |
| `13_Personal_Care` | `Pazarama` | 15,470 | 12,718 | -2,752 | **-17.8%** | ⚠️ Partial Loss |
| `03_Clothing` | `Pazarama` | 6,621 | 5,954 | -667 | **-10.1%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (28 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **87** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **87** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **87** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **87** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **86** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **86** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **86** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **86** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **86** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **78** | 12 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **63** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **63** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **63** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **63** | 15 |
| `10_Education` | `Private_University` | 2026-10-31 | **61** | 2,306 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **61** | 182 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **61** | 112 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **61** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **61** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **61** | 40 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **61** | 25 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **47** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **46** | 116 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **36** | 60 |
| `10_Education` | `Kolejo` | 2026-12-13 | **18** | 620 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **14** | 2,898 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-23 | **8** | 470 |
| `09_Recreation` | `Getir` | 2026-12-23 | **8** | 112 |

</details>
