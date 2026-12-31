# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-30` | **Updated At:** `2026-12-31 19:04:35` | **Overall Success:** `322/342` (**94.2%**) | **Total Items Collected:** `1,303,017`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-30) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-30`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.10%** today (`1d`), **+0.53%** this week (`7d`), **+1.72%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.98` (base `2026-11-24=100`) | **Cumulative:** `+1.98%` | **Month-to-Date (`2026-12`):** `+1.92%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-29` | Weekly (7d)<br>`vs 2026-12-23` | Monthly (30d)<br>`vs 2026-11-30` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.10%** | **+0.53%** | **+1.72%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.00% | +0.34% | +1.33% |
| **Simple Average** *(Carli — equal product weight)* | +1.26% | +1.61% | +1.03% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.09% | -0.06% | +0.31% |
| **Rent Only** *(Housing `0411`)* | +1.64% | +3.60% | +6.39% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.10%** | **+0.80%** | **+1.92%** |
| **Matched Products** *(same item on both dates)* | 1,006,685 | 936,564 | 521,029 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 98.9% | 98.9% | 96.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 418/428 (97.7%) | 418/428 (97.7%) | 412/428 (96.3%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 11.3% Up · 🔻 1.5% Down · ➖ 87.2% Same | 🔺 17.8% Up · 🔻 5.4% Down · ➖ 76.8% Same | 🔺 17.0% Up · 🔻 11.7% Down · ➖ 71.2% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **-0.09%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.04%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.98%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.40%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.47%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+3.21%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.89%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.35%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-3.31%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 19/21 | **+1.01%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+2.45%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+4.06%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 30/32 | **+0.14%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.43%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+2.25%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 34/36 | **+0.34%**<br><sub>97.7% wt · 32/34 subcats</sub> | **+1.71%**<br><sub>97.7% wt · 32/34 subcats</sub> | **+2.91%**<br><sub>85.4% wt · 29/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 42/44 | **+0.30%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.11%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+2.41%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 30/31 | **-0.25%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.20%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.09%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.10%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.48%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.29%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 3/9 | **+0.00%**<br><sub>67.0% wt · 5/7 subcats</sub> | **+0.00%**<br><sub>67.0% wt · 5/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.15%**<br><sub>100.0% wt · 34/35 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.20%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 20 / 24 | 83.3% | 88,970 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,964 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 146,642 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 19 / 21 | 90.5% | 86,929 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 30 / 32 | 93.8% | 197,662 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 24,097 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 34 / 36 | 94.4% | 44,475 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 42 / 44 | 95.5% | 394,434 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 30 / 31 | 96.8% | 196,373 rows | 🟡 **Partial Success** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,118 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 3 / 9 | 33.3% | 19 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 112,625 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) | ✅ (8,632) | ❌ MISSING |
| `Arden` | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) | ✅ (3,291) | ❌ MISSING |
| `Basdas` | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ✅ (2,545) | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (92) | ❌ MISSING |
| `BizimMarket` | ✅ (1,596) | ✅ (1,592) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) | ✅ (1,544) | ❌ MISSING |
| `Cagri` | ✅ (7,189) | ✅ (7,198) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) | ✅ (7,201) | ❌ MISSING |
| `CarrefourSA` | ❌ MISSING | ✅ (3,922) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) | ✅ (3,679) | ❌ MISSING |
| `Getir` | ✅ (6,352) | ✅ (4,149) | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) | ✅ (3,832) | ✅ (5,664) |
| `Gurmar` | ✅ (3,429) | ✅ (3,410) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) | ✅ (3,338) | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,968) | ✅ (4,974) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) | ✅ (4,903) | ❌ MISSING |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,625) | ✅ (2,627) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) | ✅ (2,633) | ❌ MISSING |
| `Kale` | ✅ (3,304) | ✅ (3,297) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) | ✅ (3,261) | ❌ MISSING |
| `Kim` | ✅ (2,242) | ✅ (2,275) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) | ✅ (2,226) | ❌ MISSING |
| `Macrocenter` | ✅ (7,787) | ✅ (8,045) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) | ✅ (7,803) | ❌ MISSING |
| `Marketzade` | ✅ (2,732) | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) | ✅ (2,715) | ❌ MISSING |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,257) | ✅ (5,340) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) | ✅ (5,484) | ❌ MISSING |
| `Pazarama` | ✅ (10,886) | ✅ (10,890) | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) | ✅ (10,889) | ✅ (8,940) |
| `Sariyer` | ✅ (6,305) | ✅ (6,308) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) | ✅ (6,340) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING |
| `sehzade` | ✅ (8,217) | ✅ (8,225) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) | ✅ (8,232) | ❌ MISSING |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING |
| `BirGun` | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (570) | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (72) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (146) | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `TekelList` | ❌ MISSING | ❌ MISSING | ✅ (873) | ✅ (858) | ✅ (858) | ✅ (858) | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (59) | ❌ MISSING |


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

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (19/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING |
| `Armut` | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `EPDK` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (51,620) | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,763) | ❌ MISSING | ✅ (52,778) | ✅ (34,758) | ✅ (17,836) | ✅ (34,740) | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `ISKI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `IZSU` | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING |
| `Odunal` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (30/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23,248) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) | ✅ (1,283) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ✅ (248) | ✅ (248) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ✅ (6,268) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) | ✅ (2,321) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) | ✅ (19,064) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) | ✅ (2,106) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ✅ (171) | ✅ (171) | ✅ (269) | ✅ (285) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) | ✅ (8,277) | ❌ MISSING |
| `Getir` | ✅ (903) | ✅ (903) | ✅ (906) | ✅ (903) | ✅ (904) | ✅ (904) | ✅ (904) |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) | ✅ (1,445) | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ✅ (1,030) | ✅ (991) | ✅ (987) | ✅ (977) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) | ✅ (4,299) | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) | ✅ (20,398) | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) | ✅ (21,154) | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) | ✅ (3,504) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ✅ (471) | ✅ (463) | ✅ (458) | ✅ (469) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ✅ (513) | ✅ (660) | ✅ (613) | ✅ (591) | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) | ✅ (23,792) | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) | ✅ (3,381) | ❌ MISSING |
| `Pazarama` | ✅ (35,955) | ✅ (35,924) | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) | ✅ (35,966) | ✅ (28,993) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (137) | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ❌ MISSING |
| `Lensci` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ✅ (720) | ✅ (720) | ✅ (725) | ✅ (716) | ❌ MISSING |
| `Poylin` | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) | ✅ (5,813) | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `ido_org` | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (34/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (22,983) | ✅ (23,019) | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) | ✅ (23,038) | ✅ (17,596) |
| `PublicTransportation/Boat` | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ✅ (50) | ✅ (28) | ✅ (55) | ✅ (46) | ✅ (43) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (13) | ✅ (15) | ✅ (11) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ✅ (40) | ✅ (38) | ✅ (36) | ✅ (42) | ✅ (49) | ❌ MISSING |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ❌ MISSING | ✅ (10) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/EtasNakliyat` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ❌ MISSING |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (42) | ✅ (46) | ✅ (46) | ✅ (43) | ✅ (48) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (94) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `VehiclePrices/Renault` | ❌ MISSING | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (42/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Apple` | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING |
| `AppleTR` | ❌ MISSING | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) | ✅ (1,169) | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Arcelik` | ❌ MISSING | ✅ (456) | ✅ (454) | ✅ (454) | ✅ (485) | ✅ (431) | ❌ MISSING |
| `Beko` | ❌ MISSING | ✅ (447) | ✅ (437) | ✅ (433) | ✅ (419) | ✅ (406) | ❌ MISSING |
| `Beymen` | ❌ MISSING | ✅ (12,351) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) | ✅ (12,509) | ❌ MISSING |
| `Casper` | ❌ MISSING | ✅ (201) | ✅ (210) | ✅ (210) | ✅ (203) | ✅ (190) | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (1,695) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) | ✅ (1,674) | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `GAIN` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Huawei` | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING |
| `Itopya` | ❌ MISSING | ✅ (2,271) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) | ✅ (2,220) | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MUBI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Milleni` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `MonsterNotebook` | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Netflix` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (8,164) | ✅ (8,186) | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) | ✅ (8,181) | ✅ (5,884) |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,297) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) | ✅ (1,290) | ❌ MISSING |
| `Samsung` | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING |
| `Spotify` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Superonline` | ❌ MISSING | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Tabii` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Teknosa` | ❌ MISSING | ✅ (354,546) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) | ✅ (350,692) | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) | ✅ (420) | ❌ MISSING |
| `TurkTelekomEmagaza` | ❌ MISSING | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) | ✅ (133) | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ✅ (221) | ❌ MISSING |
| `TurkcellPasaj` | ❌ MISSING | ✅ (833) | ✅ (808) | ✅ (799) | ✅ (772) | ✅ (765) | ❌ MISSING |
| `Vestel` | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING |
| `VodafoneMagaza` | ❌ MISSING | ✅ (2,792) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) | ✅ (2,817) | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) | ✅ (574) | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (30/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Avansas` | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) | ✅ (499) | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ✅ (1,961) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) | ✅ (1,380) | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (116,840) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) | ✅ (119,213) | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ✅ (3,165) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) | ✅ (3,169) | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ✅ (1,734) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) | ✅ (1,731) | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) | ✅ (289) | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ❌ MISSING | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) | ✅ (72) | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ✅ (734) | ✅ (722) | ✅ (722) | ✅ (708) | ✅ (704) | ❌ MISSING |
| `IVHO` | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Jolly` | ❌ MISSING | ✅ (518) | ✅ (493) | ✅ (518) | ✅ (543) | ✅ (553) | ❌ MISSING |
| `KidZania` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `MACFit` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Nezih` | ❌ MISSING | ✅ (12,163) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) | ✅ (12,107) | ❌ MISSING |
| `Pazarama` | ✅ (28,254) | ✅ (28,327) | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) | ✅ (28,648) | ✅ (21,032) |
| `Petchef` | ❌ MISSING | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) | ✅ (343) | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ✅ (8,723) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) | ✅ (8,822) | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ✅ (2,988) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) | ❌ MISSING | ❌ MISSING |
| `SPX` | ❌ MISSING | ✅ (1,628) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) | ✅ (1,327) | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Sportive` | ❌ MISSING | ✅ (1,324) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) | ✅ (1,219) | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ✅ (218) | ✅ (216) | ✅ (216) | ✅ (211) | ✅ (210) | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ❌ MISSING |
| `VetArt` | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,714) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) | ✅ (4,724) | ❌ MISSING |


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

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ✅ (187) | ✅ (190) | ✅ (191) | ✅ (197) | ✅ (202) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (496) | ✅ (496) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ✅ (159) | ✅ (157) | ✅ (157) | ✅ (162) | ✅ (167) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (22) | ✅ (21) | ✅ (22) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) | ✅ (65) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ✅ (497) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) | ✅ (55) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) | ✅ (147) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Restaurants/Burger King` | ❌ MISSING | ✅ (103) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING |
| `Restaurants/Domino's` | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (67) | ❌ MISSING |
| `Restaurants/Komagene` | ❌ MISSING | ✅ (60) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (18) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (50) | ✅ (54) | ✅ (56) | ✅ (49) | ✅ (56) | ❌ MISSING |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (104) | ✅ (97) | ✅ (95) | ✅ (103) | ✅ (88) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) | ✅ (89) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (3/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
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
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/LCW Home` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Train` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `09_Recreation` | `Petzzshop` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-29)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Getir` | 6,332 | 3,832 | -2,500 | **-39.5%** | ⚠️ Partial Loss |
| `02_Alcohol_Tobacco` | `MilliGazete` | 104 | 72 | -32 | **-30.8%** | ⚠️ Partial Loss |
| `07_Transport` | `PublicTransportation/Flights/EnuygunInternational` | 15 | 11 | -4 | **-26.7%** | ⚠️ Partial Loss |
| `11_Restaurants` | `Restaurants/Starbucks` | 103 | 88 | -15 | **-14.6%** | ⚠️ Partial Loss |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 659 | 570 | -89 | **-13.5%** | ⚠️ Partial Loss |
| `13_Personal_Care` | `Cosmetics/Gratis` | 13,316 | 11,790 | -1,526 | **-11.5%** | ⚠️ Partial Loss |
| `08_Communication` | `Arcelik` | 485 | 431 | -54 | **-11.1%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (99 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **86** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **86** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **86** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **86** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **85** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **85** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **85** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **85** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **85** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **77** | 12 |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **69** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **68** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **67** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **67** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **66** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **66** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **66** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **65** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **65** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **65** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **65** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **65** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **65** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **64** | 59 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **62** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **62** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **62** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **62** | 15 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **61** | 695 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **61** | 155 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **61** | 82 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **61** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **61** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **61** | 20 |
| `10_Education` | `Private_University` | 2026-10-31 | **60** | 2,306 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **60** | 322 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **60** | 182 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **60** | 112 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **60** | 80 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **60** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **60** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **60** | 40 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **60** | 25 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **55** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **53** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **53** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **50** | 44 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **46** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **45** | 116 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **41** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **40** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **39** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **39** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **35** | 90 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **35** | 60 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **33** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **30** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **29** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **29** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **29** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **29** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **28** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **27** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **27** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **27** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **27** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **23** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **23** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **23** | 15 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **21** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **21** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **21** | 80 |
| `10_Education` | `Kolejo` | 2026-12-13 | **17** | 620 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **16** | 7,761 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **13** | 2,898 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **12** | 56 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **10** | 26 |
| `01_Food` | `Tarım Kredi Kooperatif` | 2026-12-22 | **9** | 330 |
| `06_Health` | `Poylin` | 2026-12-23 | **8** | 159 |
| `05_Furnishings` | `HomeGoods/OnlineKombi` | 2026-12-23 | **8** | 85 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **8** | 35 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **8** | 19 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-24 | **7** | 1,502 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-23 | **7** | 470 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-24 | **7** | 164 |
| `09_Recreation` | `Getir` | 2026-12-23 | **7** | 112 |
| `06_Health` | `GozumOptik` | 2026-12-24 | **7** | 31 |
| `05_Furnishings` | `HomeGoods/Istikbal` | 2026-12-25 | **6** | 1,265 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-25 | **6** | 301 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-26 | **5** | 145 |
| `11_Restaurants` | `Restaurants/Burger King` | 2026-12-26 | **5** | 104 |
| `11_Restaurants` | `Restaurants/Komagene` | 2026-12-26 | **5** | 61 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/HanCivata` | 2026-12-27 | **4** | 1,085 |
| `09_Recreation` | `Petchef` | 2026-12-27 | **4** | 343 |
| `06_Health` | `LensOptikal` | 2026-12-27 | **4** | 105 |
| `13_Personal_Care` | `Getir` | 2026-12-28 | **3** | 1,275 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-12-28 | **3** | 858 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-12-28 | **3** | 91 |
| `06_Health` | `Getir` | 2026-12-28 | **3** | 52 |

</details>
