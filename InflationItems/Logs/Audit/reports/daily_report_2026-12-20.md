# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-20` | **Updated At:** `2026-12-25 20:25:12` | **Overall Success:** `326/342` (**95.3%**) | **Total Items Collected:** `1,377,085`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-20) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-20`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.03%** today (`1d`), **+0.11%** this week (`7d`), **+0.63%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.67` (base `2026-11-24=100`) | **Cumulative:** `+0.67%` | **Month-to-Date (`2026-12`):** `+0.60%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-19` | Weekly (7d)<br>`vs 2026-12-13` | Monthly (30d)<br>`vs 2026-11-20` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.03%** | **+0.11%** | **+0.63%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.05% | +0.14% | +0.64% |
| **Simple Average** *(Carli — equal product weight)* | +0.09% | +0.07% | +0.73% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.03% | +0.03% | -0.04% |
| **Rent Only** *(Housing `0411`)* | +0.24% | -0.57% | +0.08% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.03%** | **+0.46%** | N/A |
| **Matched Products** *(same item on both dates)* | 1,060,000 | 653,511 | 547,476 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 99.3% | 99.3% | 98.2% |
| **Subcategory Coverage** *(COICOP subcategories)* | 422/428 (98.6%) | 421/428 (98.4%) | 414/428 (96.7%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.7% Up · 🔻 0.5% Down · ➖ 97.9% Same | 🔺 5.5% Up · 🔻 5.1% Down · ➖ 89.4% Same | 🔺 15.9% Up · 🔻 11.9% Down · ➖ 72.2% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **+0.02%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.92%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.98%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.41%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.91%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.08%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.26%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.60%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 18/21 | **+0.13%**<br><sub>93.9% wt · 8/14 subcats</sub> | **-0.39%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+0.14%**<br><sub>93.9% wt · 8/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 32/32 | **-0.01%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.96%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-1.04%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.08%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.50%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **-0.01%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.08%**<br><sub>100.0% wt · 34/34 subcats</sub> | **-0.20%**<br><sub>94.3% wt · 31/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 42/44 | **+0.06%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.51%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.61%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **+0.22%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.15%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.52%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **-0.54%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.14%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.04%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 6/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **+0.08%**<br><sub>100.0% wt · 35/35 subcats</sub> | **-0.37%**<br><sub>100.0% wt · 34/35 subcats</sub> | **+1.42%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 20 / 24 | 83.3% | 91,983 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,057 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 138,023 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 18 / 21 | 85.7% | 123,579 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 32 / 32 | 100.0% | 218,051 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 23,245 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,902 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 42 / 44 | 95.5% | 413,448 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 199,132 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,094 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 113,834 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) | ❌ MISSING |
| `Arden` | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) | ❌ MISSING |
| `Basdas` | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ❌ MISSING |
| `BizimMarket` | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) | ❌ MISSING |
| `Cagri` | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) | ❌ MISSING |
| `CarrefourSA` | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) | ❌ MISSING |
| `Gurmar` | ✅ (3,405) | ✅ (3,433) | ✅ (3,370) | ✅ (3,342) | ✅ (3,342) | ✅ (3,429) | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,893) | ✅ (4,883) | ✅ (4,898) | ✅ (4,919) | ✅ (4,968) | ✅ (4,968) | ❌ MISSING |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,660) | ✅ (2,655) | ✅ (2,647) | ✅ (2,648) | ✅ (2,631) | ✅ (2,625) | ❌ MISSING |
| `Kale` | ✅ (3,310) | ✅ (3,302) | ✅ (3,298) | ✅ (3,300) | ✅ (3,298) | ✅ (3,304) | ❌ MISSING |
| `Kim` | ✅ (2,232) | ✅ (2,221) | ✅ (2,214) | ✅ (2,241) | ✅ (2,237) | ✅ (2,242) | ❌ MISSING |
| `Macrocenter` | ✅ (8,007) | ✅ (8,347) | ✅ (8,103) | ✅ (8,232) | ✅ (8,049) | ✅ (7,787) | ❌ MISSING |
| `Marketzade` | ✅ (2,738) | ✅ (2,738) | ✅ (2,738) | ✅ (2,748) | ✅ (2,748) | ✅ (2,732) | ❌ MISSING |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,394) | ✅ (5,394) | ✅ (5,354) | ✅ (5,374) | ✅ (5,347) | ✅ (5,257) | ❌ MISSING |
| `Pazarama` | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) | ❌ MISSING |
| `Sariyer` | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (416) | ✅ (416) | ✅ (389) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING |
| `sehzade` | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) | ❌ MISSING |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING |
| `BirGun` | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING |
| `Butikicki` | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ✅ (659) | ✅ (659) | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ❌ MISSING |
| `KarekodSigara` | ✅ (144) | ✅ (144) | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (144) | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING |
| `TekelList` | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ✅ (857) | ✅ (873) | ❌ MISSING |
| `WOWTURKEY` | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,529) | ✅ (3,532) | ✅ (3,513) | ✅ (3,508) | ✅ (3,500) | ✅ (3,546) | ❌ MISSING |
| `Avva` | ✅ (1,593) | ✅ (1,603) | ✅ (1,575) | ✅ (1,556) | ✅ (1,577) | ✅ (1,561) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,311) | ✅ (5,216) | ✅ (5,195) | ✅ (5,169) | ✅ (5,175) | ✅ (5,109) | ❌ MISSING |
| `Civil` | ✅ (9,248) | ✅ (9,225) | ✅ (9,166) | ✅ (9,159) | ✅ (9,113) | ✅ (9,127) | ❌ MISSING |
| `Colins` | ✅ (5,784) | ✅ (5,761) | ✅ (5,738) | ✅ (5,735) | ✅ (5,767) | ✅ (5,764) | ❌ MISSING |
| `Defacto` | ✅ (8,868) | ✅ (8,849) | ✅ (8,630) | ✅ (9,516) | ✅ (9,260) | ✅ (9,200) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (16,573) | ✅ (16,582) | ✅ (16,687) | ✅ (16,769) | ✅ (16,506) | ✅ (16,569) | ❌ MISSING |
| `Koton` | ✅ (28,211) | ✅ (27,825) | ✅ (27,475) | ✅ (26,036) | ✅ (28,466) | ✅ (33,105) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,540) | ✅ (15,651) | ✅ (18,292) | ✅ (18,359) | ✅ (18,557) | ✅ (19,059) | ❌ MISSING |
| `Loft` | ✅ (4,785) | ✅ (4,944) | ✅ (4,918) | ✅ (4,899) | ✅ (4,862) | ✅ (4,845) | ❌ MISSING |
| `Lufian` | ✅ (2,612) | ✅ (2,629) | ✅ (2,602) | ✅ (2,604) | ✅ (2,599) | ✅ (2,643) | ❌ MISSING |
| `Mudo` | ✅ (2,133) | ✅ (2,130) | ✅ (2,117) | ✅ (2,037) | ✅ (2,089) | ✅ (2,115) | ❌ MISSING |
| `Pazarama` | ✅ (6,624) | ✅ (6,613) | ✅ (6,633) | ✅ (6,642) | ✅ (6,638) | ✅ (6,616) | ❌ MISSING |
| `PullandBear` | ✅ (2,541) | ✅ (2,538) | ✅ (2,533) | ✅ (2,543) | ✅ (2,557) | ✅ (2,674) | ❌ MISSING |
| `Stradivarius` | ✅ (4,026) | ✅ (3,920) | ✅ (3,876) | ✅ (4,008) | ✅ (4,000) | ✅ (3,987) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,406) | ✅ (7,380) | ✅ (7,354) | ✅ (7,375) | ✅ (7,358) | ✅ (7,405) | ❌ MISSING |
| `Zara` | ✅ (7,378) | ✅ (7,305) | ✅ (7,220) | ✅ (7,266) | ✅ (7,274) | ✅ (7,286) | ❌ MISSING |
| `adL` | ✅ (2,907) | ✅ (2,816) | ✅ (2,754) | ✅ (2,803) | ✅ (2,802) | ✅ (2,739) | ❌ MISSING |
| `addax` | ✅ (1,600) | ✅ (1,600) | ✅ (1,600) | ✅ (1,577) | ✅ (1,571) | ✅ (1,582) | ❌ MISSING |
| `beymenclub` | ✅ (1,839) | ✅ (1,830) | ✅ (1,823) | ✅ (1,816) | ✅ (1,809) | ✅ (1,816) | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (18/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (68) | ✅ (68) | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) | ❌ MISSING |
| `Aygaz` | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `EPDK` | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ✅ (52,076) | ✅ (52,319) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (70,673) | ✅ (70,710) | ❌ MISSING | ✅ (70,332) | ✅ (52,834) | ✅ (34,962) | ❌ MISSING |
| `IGDAS` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `ISKI` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `IZSU` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ✅ (84) | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Milangaz` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `Mogaz` | ✅ (81) | ✅ (81) | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (80) | ❌ MISSING |
| `Odunal` | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (32/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,537) | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,506) | ✅ (31,406) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,272) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,340) | ✅ (1,338) | ❌ MISSING | ❌ MISSING | ✅ (1,314) | ✅ (1,322) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (300) | ✅ (301) | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,084) | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ✅ (1,084) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (249) | ✅ (250) | ❌ MISSING | ❌ MISSING | ✅ (251) | ✅ (250) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,692) | ✅ (6,634) | ❌ MISSING | ✅ (6,654) | ✅ (6,677) | ✅ (6,303) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,651) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ✅ (1,659) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,317) | ✅ (2,317) | ❌ MISSING | ❌ MISSING | ✅ (2,321) | ✅ (2,322) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,061) | ✅ (19,062) | ❌ MISSING | ❌ MISSING | ✅ (19,057) | ✅ (19,061) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,187) | ✅ (5,189) | ❌ MISSING | ❌ MISSING | ✅ (5,187) | ✅ (5,188) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,996) | ✅ (1,996) | ❌ MISSING | ❌ MISSING | ✅ (2,003) | ✅ (2,015) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ✅ (1,489) | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (674) | ✅ (153) | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (169) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,297) | ✅ (8,298) | ❌ MISSING | ❌ MISSING | ✅ (8,297) | ✅ (8,302) | ❌ MISSING |
| `Getir` | ✅ (900) | ✅ (900) | ✅ (900) | ✅ (902) | ✅ (903) | ✅ (903) | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,448) | ✅ (1,448) | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (1,023) | ✅ (1,010) | ❌ MISSING | ❌ MISSING | ✅ (1,001) | ✅ (1,126) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,558) | ✅ (4,542) | ❌ MISSING | ❌ MISSING | ✅ (4,473) | ✅ (4,469) | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (20,203) | ✅ (20,210) | ❌ MISSING | ❌ MISSING | ✅ (20,149) | ✅ (20,288) | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,253) | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ✅ (1,265) | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (20,339) | ✅ (19,794) | ❌ MISSING | ❌ MISSING | ✅ (20,467) | ✅ (20,351) | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,830) | ✅ (1,632) | ❌ MISSING | ❌ MISSING | ✅ (1,584) | ✅ (1,504) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,652) | ✅ (3,606) | ❌ MISSING | ❌ MISSING | ✅ (3,721) | ✅ (3,665) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (484) | ✅ (481) | ❌ MISSING | ❌ MISSING | ✅ (472) | ✅ (483) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (532) | ✅ (527) | ❌ MISSING | ❌ MISSING | ✅ (521) | ✅ (522) | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (312) | ✅ (312) | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (29,216) | ✅ (28,437) | ❌ MISSING | ❌ MISSING | ✅ (26,814) | ✅ (33,126) | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,411) | ✅ (3,400) | ❌ MISSING | ❌ MISSING | ✅ (3,396) | ✅ (3,392) | ❌ MISSING |
| `Pazarama` | ✅ (36,704) | ✅ (36,681) | ✅ (36,711) | ✅ (35,945) | ✅ (35,975) | ✅ (35,955) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Armut` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ✅ (557) | ✅ (557) | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ✅ (30) | ✅ (31) | ❌ MISSING | ❌ MISSING | ✅ (30) | ✅ (31) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,761) | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ❌ MISSING |
| `LensMarket` | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING |
| `LensOptik` | ✅ (179) | ✅ (179) | ❌ MISSING | ❌ MISSING | ✅ (179) | ✅ (179) | ❌ MISSING |
| `LensOptikal` | ✅ (105) | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ❌ MISSING |
| `Lensci` | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ✅ (793) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (746) | ❌ MISSING |
| `Poylin` | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `ido_org` | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (43) | ✅ (48) | ❌ MISSING | ✅ (39) | ✅ (48) | ✅ (44) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (15) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (42) | ✅ (39) | ❌ MISSING | ✅ (34) | ✅ (36) | ✅ (36) | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (12) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (4) | ✅ (3) | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (2) | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (49) | ✅ (49) | ❌ MISSING | ✅ (44) | ✅ (48) | ✅ (43) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (95) | ✅ (95) | ❌ MISSING | ✅ (94) | ✅ (93) | ✅ (94) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (42/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Apple` | ✅ (545) | ✅ (545) | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING |
| `AppleTR` | ✅ (1,166) | ✅ (1,166) | ❌ MISSING | ✅ (1,165) | ✅ (1,166) | ✅ (1,167) | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Arcelik` | ✅ (519) | ✅ (477) | ❌ MISSING | ✅ (468) | ✅ (441) | ✅ (456) | ❌ MISSING |
| `Beko` | ✅ (482) | ✅ (466) | ❌ MISSING | ✅ (476) | ✅ (469) | ✅ (419) | ❌ MISSING |
| `Beymen` | ✅ (12,302) | ✅ (12,247) | ❌ MISSING | ✅ (12,278) | ✅ (12,281) | ✅ (12,312) | ❌ MISSING |
| `Casper` | ✅ (230) | ✅ (230) | ❌ MISSING | ✅ (237) | ✅ (220) | ✅ (205) | ❌ MISSING |
| `DR` | ✅ (1,671) | ✅ (1,653) | ❌ MISSING | ✅ (1,645) | ✅ (1,664) | ✅ (1,685) | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `GAIN` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ❌ MISSING |
| `HBOMax` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Huawei` | ✅ (587) | ✅ (587) | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING |
| `Itopya` | ✅ (2,154) | ✅ (2,157) | ❌ MISSING | ✅ (2,118) | ✅ (2,218) | ✅ (2,277) | ❌ MISSING |
| `Kablonet` | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MUBI` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Milleni` | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `MonsterNotebook` | ✅ (245) | ✅ (245) | ❌ MISSING | ✅ (245) | ✅ (245) | ✅ (245) | ❌ MISSING |
| `NetGSM` | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Netflix` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,289) | ✅ (1,289) | ❌ MISSING | ✅ (1,288) | ✅ (1,312) | ✅ (1,323) | ❌ MISSING |
| `Samsung` | ✅ (307) | ✅ (307) | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING |
| `Spotify` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Superonline` | ✅ (143) | ✅ (143) | ❌ MISSING | ✅ (144) | ✅ (143) | ✅ (141) | ❌ MISSING |
| `TVPlus` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Tabii` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Teknosa` | ✅ (370,318) | ✅ (369,961) | ❌ MISSING | ✅ (368,889) | ✅ (369,873) | ✅ (370,138) | ❌ MISSING |
| `Tivibu` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ✅ (421) | ✅ (421) | ❌ MISSING | ✅ (421) | ✅ (421) | ✅ (417) | ❌ MISSING |
| `TurkTelekomEmagaza` | ✅ (118) | ✅ (118) | ❌ MISSING | ✅ (124) | ✅ (129) | ✅ (133) | ❌ MISSING |
| `Turkcell` | ✅ (221) | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ✅ (221) | ❌ MISSING |
| `TurkcellPasaj` | ✅ (625) | ✅ (641) | ❌ MISSING | ✅ (686) | ✅ (766) | ✅ (833) | ❌ MISSING |
| `Vestel` | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Vodafone` | ✅ (109) | ✅ (109) | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING |
| `VodafoneMagaza` | ✅ (2,751) | ✅ (2,751) | ❌ MISSING | ✅ (2,751) | ✅ (2,125) | ✅ (2,764) | ❌ MISSING |
| `Xiaomi` | ✅ (572) | ✅ (578) | ❌ MISSING | ✅ (574) | ✅ (572) | ✅ (574) | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ❌ MISSING | ✅ (155) | ❌ MISSING | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Avansas` | ✅ (500) | ✅ (500) | ❌ MISSING | ✅ (500) | ✅ (499) | ✅ (499) | ❌ MISSING |
| `Biletinial` | ✅ (1,205) | ✅ (1,308) | ❌ MISSING | ✅ (1,211) | ✅ (2,078) | ✅ (1,470) | ❌ MISSING |
| `DR` | ✅ (115,100) | ✅ (118,748) | ❌ MISSING | ✅ (120,352) | ✅ (109,152) | ✅ (120,303) | ❌ MISSING |
| `Decathlon` | ✅ (3,112) | ✅ (3,141) | ❌ MISSING | ✅ (3,158) | ✅ (3,159) | ✅ (3,168) | ❌ MISSING |
| `Diyanet` | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING |
| `DugunBuketi` | ✅ (1,681) | ✅ (1,727) | ❌ MISSING | ✅ (1,729) | ✅ (1,710) | ✅ (1,700) | ❌ MISSING |
| `DugunCom` | ✅ (283) | ✅ (284) | ❌ MISSING | ✅ (282) | ✅ (292) | ✅ (289) | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (66) | ✅ (72) | ❌ MISSING |
| `HisarTurizm` | ✅ (806) | ✅ (780) | ❌ MISSING | ✅ (773) | ✅ (771) | ✅ (738) | ❌ MISSING |
| `IVHO` | ✅ (695) | ✅ (695) | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Jolly` | ✅ (445) | ✅ (443) | ❌ MISSING | ✅ (431) | ✅ (427) | ✅ (456) | ❌ MISSING |
| `KidZania` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Korayspor` | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `MACFit` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Nezih` | ✅ (12,170) | ✅ (12,168) | ❌ MISSING | ✅ (12,136) | ✅ (12,125) | ✅ (12,131) | ❌ MISSING |
| `Pazarama` | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) | ❌ MISSING |
| `Petchef` | ✅ (353) | ✅ (353) | ❌ MISSING | ✅ (353) | ✅ (353) | ✅ (353) | ❌ MISSING |
| `Petlebi` | ✅ (8,842) | ✅ (8,885) | ❌ MISSING | ✅ (8,705) | ✅ (8,721) | ✅ (8,730) | ❌ MISSING |
| `Petzzshop` | ✅ (2,993) | ✅ (3,045) | ❌ MISSING | ✅ (3,007) | ✅ (3,003) | ✅ (2,991) | ❌ MISSING |
| `SPX` | ✅ (1,585) | ✅ (1,579) | ❌ MISSING | ✅ (1,569) | ✅ (1,607) | ✅ (1,636) | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Sportive` | ✅ (1,367) | ✅ (1,361) | ❌ MISSING | ✅ (1,357) | ✅ (1,343) | ✅ (1,339) | ❌ MISSING |
| `TemizMama` | ✅ (209) | ✅ (209) | ❌ MISSING | ✅ (210) | ✅ (218) | ✅ (218) | ❌ MISSING |
| `ToyzzShop` | ✅ (10,111) | ✅ (10,113) | ❌ MISSING | ✅ (10,115) | ✅ (10,116) | ✅ (10,121) | ❌ MISSING |
| `VetArt` | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,687) | ✅ (4,687) | ❌ MISSING | ✅ (4,705) | ✅ (4,712) | ✅ (4,712) | ❌ MISSING |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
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


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (185) | ✅ (184) | ❌ MISSING | ✅ (181) | ✅ (180) | ✅ (184) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (498) | ✅ (496) | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (164) | ✅ (165) | ❌ MISSING | ✅ (165) | ✅ (157) | ✅ (146) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (29) | ✅ (29) | ❌ MISSING | ✅ (29) | ✅ (29) | ✅ (29) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (61) | ✅ (59) | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (63) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (498) | ✅ (498) | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (498) | ✅ (498) | ❌ MISSING | ✅ (498) | ✅ (497) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (46) | ✅ (48) | ❌ MISSING | ✅ (47) | ✅ (47) | ✅ (46) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (143) | ✅ (149) | ❌ MISSING | ✅ (139) | ✅ (142) | ✅ (143) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (103) | ✅ (103) | ❌ MISSING | ✅ (102) | ✅ (103) | ✅ (103) | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (60) | ✅ (57) | ❌ MISSING | ✅ (59) | ✅ (61) | ✅ (61) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (56) | ✅ (48) | ❌ MISSING | ✅ (53) | ✅ (56) | ✅ (58) | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (105) | ✅ (105) | ❌ MISSING | ✅ (109) | ✅ (103) | ✅ (105) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (88) | ✅ (88) | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (87) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (471) | ✅ (479) | ✅ (498) | ✅ (489) | ✅ (505) | ✅ (496) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,190) | ✅ (19,091) | ✅ (18,960) | ✅ (18,983) | ✅ (19,024) | ✅ (18,945) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,300) | ✅ (11,300) | ✅ (11,300) | ✅ (11,303) | ✅ (11,305) | ✅ (11,306) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,244) | ✅ (12,240) | ✅ (12,138) | ✅ (12,213) | ✅ (12,292) | ✅ (12,300) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,411) | ✅ (8,411) | ✅ (8,411) | ✅ (8,452) | ✅ (8,452) | ✅ (8,452) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (370) | ✅ (370) | ✅ (370) | ✅ (371) | ✅ (371) | ✅ (371) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,445) | ✅ (1,445) | ✅ (1,444) | ✅ (1,447) | ✅ (1,445) | ✅ (1,444) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,356) | ✅ (12,354) | ✅ (12,353) | ✅ (12,186) | ✅ (12,909) | ✅ (12,998) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,183) | ✅ (8,183) | ✅ (8,183) | ✅ (8,097) | ✅ (7,925) | ✅ (7,925) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (470) | ✅ (470) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (89) | ✅ (86) | ✅ (85) | ✅ (82) | ✅ (88) | ✅ (83) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (402) | ✅ (402) | ✅ (398) | ✅ (400) | ✅ (394) | ✅ (394) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,341) | ✅ (9,587) | ✅ (9,497) | ✅ (7,157) | ✅ (9,435) | ✅ (9,496) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,185) | ✅ (8,185) | ✅ (8,189) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,271) | ✅ (1,276) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (68) | ✅ (75) | ✅ (70) | ✅ (70) | ✅ (66) | ✅ (67) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,418) | ✅ (15,444) | ✅ (15,448) | ✅ (15,446) | ✅ (15,382) | ✅ (15,334) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (221) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (216) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (541) | ✅ (546) | ✅ (541) | ✅ (538) | ✅ (569) | ✅ (548) | ❌ MISSING |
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
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
| `04_Housing` | `ASKI` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `TKI` | ❌ MISSING |
| `06_Health` | `Medikalcim` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-19)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Yapıyoz` | 674 | 153 | -521 | **-77.3%** | ⚠️ Severe Loss |
| `01_Food` | `Getir` | 6,242 | 4,193 | -2,049 | **-32.8%** | ⚠️ Partial Loss |
| `03_Clothing` | `LCWaikiki` | 18,540 | 15,651 | -2,889 | **-15.6%** | ⚠️ Partial Loss |
| `11_Restaurants` | `Restaurants/Simit Sarayı` | 56 | 48 | -8 | **-14.3%** | ⚠️ Partial Loss |
| `05_Furnishings` | `HomeGoods/LCW Home` | 1,830 | 1,632 | -198 | **-10.8%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (100 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **77** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **77** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **77** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **77** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **76** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **76** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **76** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **76** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **76** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **68** | 12 |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **59** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **58** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **57** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **57** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **56** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **56** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **56** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **55** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **55** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **55** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **55** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **55** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **55** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **54** | 59 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **53** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **53** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **53** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **53** | 15 |
| `10_Education` | `Private_University` | 2026-10-31 | **51** | 2,306 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **51** | 695 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **51** | 182 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **51** | 155 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **51** | 112 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **51** | 82 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **51** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **51** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **51** | 40 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **51** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **51** | 26 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **51** | 25 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **51** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **50** | 322 |
| `02_Alcohol_Tobacco` | `MilliGazete` | 2026-11-01 | **50** | 104 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **50** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **45** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **43** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **43** | 16 |
| `07_Transport` | `PublicTransportation/Train` | 2026-11-09 | **41** | 13 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **40** | 44 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-11-11 | **39** | 25 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **38** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **38** | 91 |
| `06_Health` | `Selcukecza` | 2026-11-14 | **37** | 5,679 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **37** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **36** | 116 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **31** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **30** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **29** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **29** | 18 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **26** | 60 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **25** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **23** | 566 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-11-26 | **23** | 35 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-11-29 | **22** | 848 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **20** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **19** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **19** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **19** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **19** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **18** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **17** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **17** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **17** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **17** | 13 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-05 | **16** | 56 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **13** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **13** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **13** | 15 |
| `06_Health` | `LensMarket` | 2026-12-10 | **11** | 135 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **11** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **11** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **11** | 80 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-13 | **8** | 1,502 |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 2026-12-13 | **8** | 659 |
| `10_Education` | `Kolejo` | 2026-12-13 | **8** | 620 |
| `06_Health` | `Lensci` | 2026-12-13 | **8** | 63 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **7** | 25 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **6** | 7,761 |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | 2026-12-15 | **6** | 132 |
| `06_Health` | `Armut` | 2026-12-15 | **6** | 16 |
| `05_Furnishings` | `HomeGoods/OnlineKombi` | 2026-12-16 | **5** | 85 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **4** | 2,898 |
| `06_Health` | `LensOptik` | 2026-12-17 | **4** | 179 |
| `11_Restaurants` | `Restaurants/Burger King` | 2026-12-17 | **4** | 103 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-18 | **3** | 469 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **3** | 353 |
| `07_Transport` | `FuelAndTariffs/Opet` | 2026-12-18 | **3** | 164 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-18 | **3** | 164 |
| `07_Transport` | `VehiclePrices/Decathlon` | 2026-12-18 | **3** | 95 |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | 2026-12-18 | **3** | 56 |

</details>
