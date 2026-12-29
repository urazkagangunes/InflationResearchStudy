# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-28` | **Updated At:** `2026-12-30 00:15:42` | **Overall Success:** `321/342` (**93.9%**) | **Total Items Collected:** `1,228,616`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-28) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-28`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.11%** today (`1d`), **+0.67%** this week (`7d`), **+2.46%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.48` (base `2026-11-24=100`) | **Cumulative:** `+1.48%` | **Month-to-Date (`2026-12`):** `+1.41%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-27` | Weekly (7d)<br>`vs 2026-12-21` | Monthly (30d)<br>`vs 2026-11-28` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.11%** | **+0.67%** | **+2.46%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.09% | +0.31% | +1.50% |
| **Simple Average** *(Carli — equal product weight)* | +0.09% | +0.42% | +1.31% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.01% | -0.03% | +0.37% |
| **Rent Only** *(Housing `0411`)* | +0.57% | +5.74% | +10.62% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.11%** | **+0.68%** | **+1.58%** |
| **Matched Products** *(same item on both dates)* | 1,013,611 | 945,763 | 463,565 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 98.8% | 99.0% | 71.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 420/428 (98.1%) | 420/428 (98.1%) | 364/428 (85.0%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.2% Up · 🔻 0.7% Down · ➖ 98.1% Same | 🔺 13.2% Up · 🔻 5.4% Down · ➖ 81.4% Same | 🔺 18.3% Up · 🔻 11.7% Down · ➖ 70.0% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **+0.21%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.28%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.22%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.02%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+2.48%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **+0.04%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.13%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.89%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 17/21 | **+0.42%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+3.62%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+6.49%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 30/32 | **-0.00%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.35%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+2.58%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 35/36 | **-0.01%**<br><sub>94.7% wt · 32/34 subcats</sub> | **+0.20%**<br><sub>98.3% wt · 33/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 40/44 | **+0.05%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.34%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.63%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **-0.15%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.15%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.10%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.15%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.17%**<br><sub>100.0% wt · 20/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 6/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.04%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.15%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.24%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 20 / 24 | 83.3% | 89,162 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,068 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 145,272 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 17 / 21 | 81.0% | 35,320 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 30 / 32 | 93.8% | 176,742 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 23,965 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 35 / 36 | 97.2% | 44,453 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 40 / 44 | 90.9% | 390,211 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 198,671 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,099 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 113,916 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) |
| `Arden` | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) |
| `Basdas` | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) |
| `BizimMarket` | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) | ✅ (1,592) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) |
| `Cagri` | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) | ✅ (7,198) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) |
| `CarrefourSA` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,922) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) |
| `Getir` | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) | ✅ (4,149) | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) |
| `Gurmar` | ✅ (3,342) | ✅ (3,342) | ✅ (3,429) | ✅ (3,410) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,919) | ✅ (4,968) | ✅ (4,968) | ✅ (4,974) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,648) | ✅ (2,631) | ✅ (2,625) | ✅ (2,627) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) |
| `Kale` | ✅ (3,300) | ✅ (3,298) | ✅ (3,304) | ✅ (3,297) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) |
| `Kim` | ✅ (2,241) | ✅ (2,237) | ✅ (2,242) | ✅ (2,275) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) |
| `Macrocenter` | ✅ (8,232) | ✅ (8,049) | ✅ (7,787) | ✅ (8,045) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) |
| `Marketzade` | ✅ (2,748) | ✅ (2,748) | ✅ (2,732) | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,374) | ✅ (5,347) | ✅ (5,257) | ✅ (5,340) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) |
| `Pazarama` | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) | ✅ (10,890) | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) |
| `Sariyer` | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) | ✅ (6,308) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) | ✅ (8,225) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ✅ (333) | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) |
| `AydinHavadisleri` | ❌ MISSING | ✅ (322) | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ❌ MISSING | ✅ (566) | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ❌ MISSING | ✅ (96) | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ❌ MISSING | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ✅ (507) | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ✅ (659) | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ✅ (659) |
| `KarekodSigara` | ❌ MISSING | ✅ (144) | ❌ MISSING | ❌ MISSING | ✅ (145) | ✅ (145) | ✅ (145) |
| `MilliGazete` | ❌ MISSING | ✅ (104) | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ✅ (132) | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ❌ MISSING | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ❌ MISSING | ✅ (857) | ❌ MISSING | ❌ MISSING | ✅ (873) | ✅ (858) | ✅ (858) |
| `WOWTURKEY` | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,508) | ✅ (3,500) | ✅ (3,546) | ✅ (3,570) | ✅ (3,543) | ✅ (3,519) | ✅ (3,503) |
| `Avva` | ✅ (1,556) | ✅ (1,577) | ✅ (1,561) | ✅ (1,606) | ✅ (1,589) | ✅ (1,583) | ✅ (1,595) |
| `Bershka/ProductData` | ✅ (5,169) | ✅ (5,175) | ✅ (5,109) | ✅ (5,091) | ✅ (5,116) | ✅ (5,051) | ✅ (4,989) |
| `Civil` | ✅ (9,159) | ✅ (9,113) | ✅ (9,127) | ✅ (8,555) | ✅ (8,552) | ✅ (8,470) | ✅ (10,525) |
| `Colins` | ✅ (5,735) | ✅ (5,767) | ✅ (5,764) | ✅ (5,799) | ✅ (5,778) | ✅ (5,758) | ✅ (5,743) |
| `Defacto` | ✅ (9,516) | ✅ (9,260) | ✅ (9,200) | ✅ (9,007) | ✅ (9,017) | ✅ (8,801) | ✅ (8,853) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (16,769) | ✅ (16,506) | ✅ (16,569) | ✅ (16,583) | ✅ (16,674) | ✅ (16,809) | ✅ (16,807) |
| `Koton` | ✅ (26,036) | ✅ (28,466) | ✅ (33,105) | ✅ (33,590) | ✅ (34,240) | ✅ (32,524) | ✅ (31,674) |
| `LCWaikiki` | ✅ (18,359) | ✅ (18,557) | ✅ (19,059) | ✅ (18,994) | ✅ (19,451) | ✅ (19,365) | ✅ (19,157) |
| `Loft` | ✅ (4,899) | ✅ (4,862) | ✅ (4,845) | ✅ (4,872) | ✅ (4,834) | ✅ (4,817) | ✅ (4,803) |
| `Lufian` | ✅ (2,604) | ✅ (2,599) | ✅ (2,643) | ✅ (2,638) | ✅ (2,718) | ✅ (2,694) | ✅ (2,486) |
| `Mudo` | ✅ (2,037) | ✅ (2,089) | ✅ (2,115) | ✅ (2,101) | ✅ (2,110) | ✅ (2,063) | ✅ (2,077) |
| `Pazarama` | ✅ (6,642) | ✅ (6,638) | ✅ (6,616) | ✅ (6,618) | ✅ (6,655) | ✅ (6,602) | ✅ (6,601) |
| `PullandBear` | ✅ (2,543) | ✅ (2,557) | ✅ (2,674) | ✅ (2,667) | ✅ (2,684) | ✅ (2,615) | ✅ (2,606) |
| `Stradivarius` | ✅ (4,008) | ✅ (4,000) | ✅ (3,987) | ✅ (4,046) | ✅ (3,867) | ✅ (3,855) | ✅ (4,041) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,375) | ✅ (7,358) | ✅ (7,405) | ✅ (7,397) | ✅ (7,451) | ✅ (7,424) | ✅ (7,496) |
| `Zara` | ✅ (7,266) | ✅ (7,274) | ✅ (7,286) | ✅ (7,259) | ✅ (7,181) | ✅ (7,113) | ✅ (7,180) |
| `adL` | ✅ (2,803) | ✅ (2,802) | ✅ (2,739) | ✅ (2,732) | ✅ (2,876) | ✅ (2,808) | ✅ (2,846) |
| `addax` | ✅ (1,577) | ✅ (1,571) | ✅ (1,582) | ✅ (1,587) | ✅ (1,536) | ✅ (1,525) | ✅ (1,507) |
| `beymenclub` | ✅ (1,816) | ✅ (1,809) | ✅ (1,816) | ✅ (1,804) | ✅ (1,809) | ✅ (1,802) | ✅ (1,797) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (17/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (68) | ✅ (68) | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) |
| `Aygaz` | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `EPDK` | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (70,332) | ✅ (52,834) | ✅ (17,763) | ❌ MISSING | ✅ (52,778) | ✅ (34,758) | ✅ (17,836) |
| `IGDAS` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `ISKI` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `IZSU` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Ipragaz` | ✅ (84) | ✅ (84) | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milangaz` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `Mogaz` | ✅ (81) | ✅ (81) | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) |
| `Odunal` | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (30/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ✅ (1,314) | ❌ MISSING | ❌ MISSING | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ✅ (301) | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ✅ (251) | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ✅ (248) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,654) | ✅ (6,677) | ❌ MISSING | ✅ (6,268) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ✅ (2,321) | ❌ MISSING | ❌ MISSING | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ✅ (19,057) | ❌ MISSING | ❌ MISSING | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ✅ (2,003) | ❌ MISSING | ❌ MISSING | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ✅ (1,489) | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ✅ (165) | ❌ MISSING | ❌ MISSING | ✅ (171) | ✅ (171) | ✅ (269) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) |
| `Getir` | ✅ (902) | ✅ (903) | ✅ (903) | ✅ (903) | ✅ (906) | ✅ (903) | ✅ (904) |
| `HomeGoods/Armut` | ❌ MISSING | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ✅ (1,446) | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) |
| `HomeGoods/Chakra` | ❌ MISSING | ✅ (1,001) | ❌ MISSING | ❌ MISSING | ✅ (1,030) | ✅ (991) | ✅ (987) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ✅ (4,473) | ❌ MISSING | ❌ MISSING | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) |
| `HomeGoods/Ikea` | ❌ MISSING | ✅ (20,149) | ❌ MISSING | ❌ MISSING | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) |
| `HomeGoods/Istikbal` | ❌ MISSING | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) |
| `HomeGoods/Karaca` | ❌ MISSING | ✅ (20,467) | ❌ MISSING | ❌ MISSING | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) |
| `HomeGoods/LCW Home` | ❌ MISSING | ✅ (1,584) | ❌ MISSING | ❌ MISSING | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) |
| `HomeGoods/MadameCoco` | ❌ MISSING | ✅ (3,721) | ❌ MISSING | ❌ MISSING | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ✅ (472) | ❌ MISSING | ❌ MISSING | ✅ (471) | ✅ (463) | ✅ (458) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ✅ (85) | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ✅ (521) | ❌ MISSING | ❌ MISSING | ✅ (513) | ✅ (660) | ✅ (613) |
| `HomeGoods/Vestel` | ❌ MISSING | ✅ (312) | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) | ✅ (312) |
| `HomeGoods/Vivense` | ❌ MISSING | ✅ (26,814) | ❌ MISSING | ❌ MISSING | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) |
| `HomeGoods/jysk` | ❌ MISSING | ✅ (3,396) | ❌ MISSING | ❌ MISSING | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) |
| `Pazarama` | ✅ (35,945) | ✅ (35,975) | ✅ (35,955) | ✅ (35,924) | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ✅ (557) | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ✅ (557) |
| `Fizyoterapistimiz` | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ❌ MISSING | ✅ (30) | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ❌ MISSING | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) |
| `LensMarket` | ❌ MISSING | ✅ (135) | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ❌ MISSING | ✅ (179) | ❌ MISSING | ❌ MISSING | ✅ (178) | ✅ (178) | ✅ (178) |
| `LensOptikal` | ❌ MISSING | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ✅ (105) |
| `Lensci` | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (720) | ✅ (720) | ✅ (725) |
| `Poylin` | ❌ MISSING | ✅ (159) | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) | ✅ (159) |
| `Selcukecza` | ❌ MISSING | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) |
| `SgkKatilimPayi` | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ❌ MISSING | ✅ (294) | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (35/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) | ✅ (23,019) | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (39) | ✅ (48) | ❌ MISSING | ✅ (50) | ✅ (28) | ✅ (55) | ✅ (46) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (13) | ✅ (15) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (34) | ✅ (36) | ❌ MISSING | ✅ (40) | ✅ (38) | ✅ (36) | ✅ (42) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (10) | ✅ (5) | ✅ (3) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (4) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ✅ (44) | ✅ (48) | ❌ MISSING | ✅ (42) | ✅ (46) | ✅ (46) | ✅ (43) |
| `VehiclePrices/Decathlon` | ✅ (94) | ✅ (93) | ❌ MISSING | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (40/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Apple` | ✅ (545) | ✅ (545) | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) |
| `AppleTR` | ✅ (1,165) | ✅ (1,166) | ❌ MISSING | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Arcelik` | ✅ (468) | ✅ (441) | ❌ MISSING | ✅ (456) | ✅ (454) | ✅ (454) | ✅ (485) |
| `Beko` | ✅ (476) | ✅ (469) | ❌ MISSING | ✅ (447) | ✅ (437) | ✅ (433) | ✅ (419) |
| `Beymen` | ✅ (12,278) | ✅ (12,281) | ❌ MISSING | ✅ (12,351) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) |
| `Casper` | ✅ (237) | ✅ (220) | ❌ MISSING | ✅ (201) | ✅ (210) | ✅ (210) | ✅ (203) |
| `DR` | ✅ (1,645) | ✅ (1,664) | ❌ MISSING | ✅ (1,695) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `GAIN` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) |
| `HBOMax` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Huawei` | ✅ (590) | ✅ (590) | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) |
| `Itopya` | ✅ (2,118) | ✅ (2,218) | ❌ MISSING | ✅ (2,271) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) |
| `Kablonet` | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MUBI` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Milleni` | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `MonsterNotebook` | ✅ (245) | ✅ (245) | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) |
| `NetGSM` | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Netflix` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) | ✅ (8,186) | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) |
| `PozitifTeknoloji` | ✅ (1,288) | ✅ (1,312) | ❌ MISSING | ✅ (1,297) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) |
| `Samsung` | ✅ (307) | ✅ (307) | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) |
| `Spotify` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Superonline` | ✅ (144) | ✅ (143) | ❌ MISSING | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) |
| `TVPlus` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Tabii` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Teknosa` | ✅ (368,889) | ✅ (369,873) | ❌ MISSING | ✅ (354,546) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) |
| `Tivibu` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ✅ (421) | ✅ (421) | ❌ MISSING | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) |
| `TurkTelekomEmagaza` | ✅ (124) | ✅ (129) | ❌ MISSING | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) |
| `Turkcell` | ✅ (221) | ✅ (221) | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) |
| `TurkcellPasaj` | ✅ (686) | ✅ (766) | ❌ MISSING | ✅ (833) | ✅ (808) | ✅ (799) | ✅ (772) |
| `Vestel` | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Vodafone` | ✅ (109) | ✅ (109) | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) |
| `VodafoneMagaza` | ✅ (2,751) | ✅ (2,125) | ❌ MISSING | ✅ (2,792) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) |
| `Xiaomi` | ✅ (574) | ✅ (572) | ❌ MISSING | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Avansas` | ✅ (500) | ✅ (499) | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) |
| `Biletinial` | ✅ (1,211) | ✅ (2,078) | ❌ MISSING | ✅ (1,961) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) |
| `DR` | ✅ (120,352) | ✅ (109,152) | ❌ MISSING | ✅ (116,840) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) |
| `Decathlon` | ✅ (3,158) | ✅ (3,159) | ❌ MISSING | ✅ (3,165) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) |
| `Diyanet` | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) |
| `DugunBuketi` | ✅ (1,729) | ✅ (1,710) | ❌ MISSING | ✅ (1,734) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) |
| `DugunCom` | ✅ (282) | ✅ (292) | ❌ MISSING | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ✅ (62) | ✅ (66) | ❌ MISSING | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) |
| `HisarTurizm` | ✅ (773) | ✅ (771) | ❌ MISSING | ✅ (734) | ✅ (722) | ✅ (722) | ✅ (708) |
| `IVHO` | ✅ (695) | ✅ (695) | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Jolly` | ✅ (431) | ✅ (427) | ❌ MISSING | ✅ (518) | ✅ (493) | ✅ (518) | ✅ (543) |
| `KidZania` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Korayspor` | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `MACFit` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `Nezih` | ✅ (12,136) | ✅ (12,125) | ❌ MISSING | ✅ (12,163) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) |
| `Pazarama` | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) | ✅ (28,327) | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) |
| `Petchef` | ✅ (353) | ✅ (353) | ❌ MISSING | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) |
| `Petlebi` | ✅ (8,705) | ✅ (8,721) | ❌ MISSING | ✅ (8,723) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) |
| `Petzzshop` | ✅ (3,007) | ✅ (3,003) | ❌ MISSING | ✅ (2,988) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) |
| `SPX` | ✅ (1,569) | ✅ (1,607) | ❌ MISSING | ✅ (1,628) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Sportive` | ✅ (1,357) | ✅ (1,343) | ❌ MISSING | ✅ (1,324) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) |
| `TemizMama` | ✅ (210) | ✅ (218) | ❌ MISSING | ✅ (218) | ✅ (216) | ✅ (216) | ✅ (211) |
| `ToyzzShop` | ✅ (10,115) | ✅ (10,116) | ❌ MISSING | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) |
| `VetArt` | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ✅ (4,705) | ✅ (4,712) | ❌ MISSING | ✅ (4,714) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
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


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (181) | ✅ (180) | ❌ MISSING | ✅ (187) | ✅ (190) | ✅ (191) | ✅ (197) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (499) | ✅ (498) | ❌ MISSING | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (496) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (165) | ✅ (157) | ❌ MISSING | ✅ (159) | ✅ (157) | ✅ (157) | ✅ (162) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (29) | ✅ (29) | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (20) | ✅ (21) | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (22) | ✅ (21) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (497) | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (498) | ✅ (498) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (498) | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (47) | ✅ (47) | ❌ MISSING | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (139) | ✅ (142) | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Restaurants/Burger King` | ✅ (102) | ✅ (103) | ❌ MISSING | ✅ (103) | ✅ (104) | ✅ (104) | ✅ (104) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ✅ (59) | ✅ (61) | ❌ MISSING | ✅ (60) | ✅ (61) | ✅ (61) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ✅ (19) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (53) | ✅ (56) | ❌ MISSING | ✅ (50) | ✅ (54) | ✅ (56) | ✅ (49) |
| `Restaurants/Starbucks` | ✅ (109) | ✅ (103) | ❌ MISSING | ✅ (104) | ✅ (97) | ✅ (95) | ✅ (103) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (489) | ✅ (505) | ✅ (496) | ✅ (512) | ✅ (507) | ✅ (485) | ✅ (447) |
| `Cosmetics/BeymenBeauty` | ✅ (18,983) | ✅ (19,024) | ✅ (18,945) | ✅ (18,915) | ✅ (18,828) | ✅ (18,699) | ✅ (18,762) |
| `Cosmetics/Dermoeczanem` | ✅ (11,303) | ✅ (11,305) | ✅ (11,306) | ✅ (11,310) | ✅ (11,309) | ✅ (11,309) | ✅ (11,252) |
| `Cosmetics/Dermomarket` | ✅ (12,213) | ✅ (12,292) | ✅ (12,300) | ✅ (12,260) | ✅ (12,218) | ✅ (12,078) | ✅ (12,161) |
| `Cosmetics/Eveshop` | ✅ (8,452) | ✅ (8,452) | ✅ (8,452) | ✅ (8,546) | ✅ (8,564) | ✅ (8,564) | ✅ (8,567) |
| `Cosmetics/Flormar` | ✅ (371) | ✅ (371) | ✅ (371) | ✅ (369) | ✅ (376) | ✅ (376) | ✅ (376) |
| `Cosmetics/GoldenRose` | ✅ (1,447) | ✅ (1,445) | ✅ (1,444) | ✅ (1,442) | ✅ (1,441) | ✅ (1,441) | ✅ (1,411) |
| `Cosmetics/Gratis` | ✅ (12,186) | ✅ (12,909) | ✅ (12,998) | ✅ (13,154) | ✅ (13,205) | ✅ (13,202) | ✅ (13,316) |
| `Cosmetics/Kozmela` | ✅ (8,097) | ✅ (7,925) | ✅ (7,925) | ✅ (7,925) | ✅ (7,961) | ✅ (7,961) | ✅ (7,990) |
| `Cosmetics/LOccitane` | ✅ (469) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) |
| `Cosmetics/M&S` | ✅ (82) | ✅ (88) | ✅ (83) | ✅ (85) | ✅ (40) | ✅ (40) | ✅ (40) |
| `Cosmetics/Pazarium` | ✅ (400) | ✅ (394) | ✅ (394) | ✅ (391) | ✅ (389) | ✅ (386) | ✅ (385) |
| `Cosmetics/Rossmann` | ✅ (7,157) | ✅ (9,435) | ✅ (9,496) | ✅ (9,522) | ✅ (9,572) | ✅ (9,553) | ✅ (9,584) |
| `Cosmetics/Watsons` | ✅ (8,185) | ✅ (8,185) | ✅ (8,189) | ✅ (8,198) | ✅ (8,197) | ✅ (8,197) | ✅ (8,203) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,264) | ✅ (1,271) | ✅ (1,276) | ✅ (1,276) | ✅ (1,276) | ✅ (1,275) | ✅ (1,275) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (70) | ✅ (66) | ✅ (67) | ✅ (67) | ✅ (64) | ✅ (64) | ✅ (67) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,446) | ✅ (15,382) | ✅ (15,334) | ✅ (15,463) | ✅ (15,488) | ✅ (15,478) | ✅ (15,480) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (168) | ✅ (168) | ✅ (162) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (219) | ✅ (219) | ✅ (216) | ✅ (202) | ✅ (199) | ✅ (195) | ✅ (240) |
| `PersonalEffects/Derimod` | ✅ (538) | ✅ (569) | ✅ (548) | ✅ (550) | ✅ (547) | ✅ (541) | ✅ (538) |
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
| `04_Housing` | `ASKI` | ❌ MISSING |
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
| `08_Communication` | `GSMIletisim` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `MonsterNotebook` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-27)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Getir` | 6,333 | 4,159 | -2,174 | **-34.3%** | ⚠️ Partial Loss |
| `04_Housing` | `Hepsiemlak` | 52,778 | 34,758 | -18,020 | **-34.1%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (109 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **84** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **84** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **84** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **84** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **83** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **83** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **83** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **83** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **83** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **75** | 12 |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **67** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **66** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **65** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **65** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **64** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **64** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **64** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **63** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **63** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **63** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **63** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **63** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **63** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **62** | 59 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **60** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **60** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **60** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **60** | 15 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **59** | 695 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **59** | 155 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **59** | 82 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **59** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **59** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **59** | 20 |
| `10_Education` | `Private_University` | 2026-10-31 | **58** | 2,306 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **58** | 322 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **58** | 182 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **58** | 112 |
| `02_Alcohol_Tobacco` | `MilliGazete` | 2026-11-01 | **58** | 104 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **58** | 80 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **58** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **58** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **58** | 40 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **58** | 25 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **53** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **51** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **51** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **48** | 44 |
| `06_Health` | `Selcukecza` | 2026-11-14 | **45** | 5,679 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **44** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **43** | 116 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **39** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **38** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **37** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **37** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **33** | 90 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **33** | 60 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **31** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **28** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **27** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **27** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **27** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **27** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **26** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **25** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **25** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **25** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **25** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **21** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **21** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **21** | 15 |
| `06_Health` | `LensMarket` | 2026-12-10 | **19** | 135 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **19** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **19** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **19** | 80 |
| `10_Education` | `Kolejo` | 2026-12-13 | **15** | 620 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **14** | 7,761 |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | 2026-12-15 | **14** | 132 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **11** | 2,898 |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | 2026-12-18 | **11** | 56 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **10** | 56 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **8** | 26 |
| `01_Food` | `Tarım Kredi Kooperatif` | 2026-12-22 | **7** | 330 |
| `06_Health` | `Poylin` | 2026-12-23 | **6** | 159 |
| `05_Furnishings` | `HomeGoods/OnlineKombi` | 2026-12-23 | **6** | 85 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **6** | 35 |
| `11_Restaurants` | `Restaurants/Köfteci Yusuf` | 2026-12-23 | **6** | 20 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **6** | 19 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-24 | **5** | 1,502 |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 2026-12-24 | **5** | 659 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-23 | **5** | 470 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-24 | **5** | 164 |
| `09_Recreation` | `Getir` | 2026-12-23 | **5** | 112 |
| `06_Health` | `GozumOptik` | 2026-12-24 | **5** | 31 |
| `05_Furnishings` | `HomeGoods/Istikbal` | 2026-12-25 | **4** | 1,265 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-25 | **4** | 301 |
| `01_Food` | `Baskent` | 2026-12-25 | **4** | 93 |
| `06_Health` | `Armut` | 2026-12-25 | **4** | 16 |
| `05_Furnishings` | `HomeGoods/Bellona` | 2026-12-26 | **3** | 1,446 |
| `06_Health` | `Medikalcim` | 2026-12-26 | **3** | 720 |
| `06_Health` | `Baymedikal` | 2026-12-26 | **3** | 557 |
| `05_Furnishings` | `HomeGoods/Vestel` | 2026-12-26 | **3** | 312 |
| `09_Recreation` | `TemizMama` | 2026-12-26 | **3** | 216 |
| `08_Communication` | `Casper` | 2026-12-26 | **3** | 210 |
| `06_Health` | `LensOptik` | 2026-12-26 | **3** | 178 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-26 | **3** | 145 |
| `11_Restaurants` | `Restaurants/Burger King` | 2026-12-26 | **3** | 104 |
| `11_Restaurants` | `Restaurants/Komagene` | 2026-12-26 | **3** | 61 |
| `09_Recreation` | `Diyanet` | 2026-12-26 | **3** | 48 |

</details>
