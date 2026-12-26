# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-25` | **Updated At:** `2026-12-26 02:43:02` | **Overall Success:** `261/342` (**76.3%**) | **Total Items Collected:** `1,041,840`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-25) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-25`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.09%** today (`1d`), **+0.06%** this week (`7d`), **+0.81%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.39` (base `2026-11-24=100`) | **Cumulative:** `+1.39%` | **Month-to-Date (`2026-12`):** `+1.32%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-24` | Weekly (7d)<br>`vs 2026-12-18` | Monthly (30d)<br>`vs 2026-11-25` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.09%** | **+0.06%** | **+0.81%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.09% | +0.06% | +0.81% |
| **Simple Average** *(Carli — equal product weight)* | -0.01% | +0.07% | +0.66% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.00% | +0.04% | +0.10% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.09%** | **+0.71%** | **+1.39%** |
| **Matched Products** *(same item on both dates)* | 881,351 | 494,288 | 399,361 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 82.7% | 82.0% | 81.8% |
| **Subcategory Coverage** *(COICOP subcategories)* | 364/428 (85.0%) | 362/428 (84.6%) | 357/428 (83.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 7.2% Up · 🔻 1.9% Down · ➖ 90.9% Same | 🔺 5.4% Up · 🔻 5.7% Down · ➖ 88.8% Same | 🔺 15.4% Up · 🔻 12.8% Down · ➖ 71.9% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **-0.17%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.99%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.25%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.03%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.40%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 16/21 | **+0.08%**<br><sub>37.6% wt · 8/14 subcats</sub> | **+0.09%**<br><sub>37.6% wt · 8/14 subcats</sub> | **+0.55%**<br><sub>37.6% wt · 8/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 3/32 | **+0.00%**<br><sub>6.1% wt · 3/54 subcats</sub> | **+0.00%**<br><sub>6.1% wt · 3/54 subcats</sub> | **+0.00%**<br><sub>6.1% wt · 3/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/20 | **-0.23%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.22%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **+0.00%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.06%**<br><sub>96.0% wt · 32/34 subcats</sub> | **+0.39%**<br><sub>97.8% wt · 32/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 42/44 | **-0.03%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.35%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **+0.08%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.29%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.09%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **-0.33%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.62%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.54%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.00%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.68%**<br><sub>100.0% wt · 34/35 subcats</sub> | **+0.35%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 20 / 24 | 83.3% | 89,860 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 146,590 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 16 / 21 | 76.2% | 563 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 3 / 32 | 9.4% | 43,095 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 20 | 5.0% | 52 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,655 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 42 / 44 | 95.5% | 398,325 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 197,611 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,092 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 114,260 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) | ✅ (8,595) |
| `Arden` | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) | ✅ (3,313) |
| `Basdas` | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) | ✅ (2,541) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (93) |
| `BizimMarket` | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) | ✅ (1,592) |
| `Cagri` | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) | ✅ (7,198) |
| `CarrefourSA` | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,922) |
| `Getir` | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) | ✅ (4,149) |
| `Gurmar` | ✅ (3,405) | ✅ (3,433) | ✅ (3,370) | ✅ (3,342) | ✅ (3,342) | ✅ (3,429) | ✅ (3,410) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,893) | ✅ (4,883) | ✅ (4,898) | ✅ (4,919) | ✅ (4,968) | ✅ (4,968) | ✅ (4,974) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,660) | ✅ (2,655) | ✅ (2,647) | ✅ (2,648) | ✅ (2,631) | ✅ (2,625) | ✅ (2,627) |
| `Kale` | ✅ (3,310) | ✅ (3,302) | ✅ (3,298) | ✅ (3,300) | ✅ (3,298) | ✅ (3,304) | ✅ (3,297) |
| `Kim` | ✅ (2,232) | ✅ (2,221) | ✅ (2,214) | ✅ (2,241) | ✅ (2,237) | ✅ (2,242) | ✅ (2,275) |
| `Macrocenter` | ✅ (8,007) | ✅ (8,347) | ✅ (8,103) | ✅ (8,232) | ✅ (8,049) | ✅ (7,787) | ✅ (8,045) |
| `Marketzade` | ✅ (2,738) | ✅ (2,738) | ✅ (2,738) | ✅ (2,748) | ✅ (2,748) | ✅ (2,732) | ✅ (2,736) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,394) | ✅ (5,394) | ✅ (5,354) | ✅ (5,374) | ✅ (5,347) | ✅ (5,257) | ✅ (5,340) |
| `Pazarama` | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) | ✅ (10,890) |
| `Sariyer` | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) | ✅ (6,308) |
| `Tarım Kredi Kooperatif` | ✅ (416) | ✅ (416) | ✅ (389) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) | ✅ (8,225) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) | ❌ MISSING | ❌ MISSING |
| `BirGun` | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ✅ (144) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `TekelList` | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (857) | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,529) | ✅ (3,532) | ✅ (3,513) | ✅ (3,508) | ✅ (3,500) | ✅ (3,546) | ✅ (3,570) |
| `Avva` | ✅ (1,593) | ✅ (1,603) | ✅ (1,575) | ✅ (1,556) | ✅ (1,577) | ✅ (1,561) | ✅ (1,606) |
| `Bershka/ProductData` | ✅ (5,311) | ✅ (5,216) | ✅ (5,195) | ✅ (5,169) | ✅ (5,175) | ✅ (5,109) | ✅ (5,091) |
| `Civil` | ✅ (9,248) | ✅ (9,225) | ✅ (9,166) | ✅ (9,159) | ✅ (9,113) | ✅ (9,127) | ✅ (8,555) |
| `Colins` | ✅ (5,784) | ✅ (5,761) | ✅ (5,738) | ✅ (5,735) | ✅ (5,767) | ✅ (5,764) | ✅ (5,799) |
| `Defacto` | ✅ (8,868) | ✅ (8,849) | ✅ (8,630) | ✅ (9,516) | ✅ (9,260) | ✅ (9,200) | ✅ (9,007) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (16,573) | ✅ (16,582) | ✅ (16,687) | ✅ (16,769) | ✅ (16,506) | ✅ (16,569) | ✅ (16,583) |
| `Koton` | ✅ (28,211) | ✅ (27,825) | ✅ (27,475) | ✅ (26,036) | ✅ (28,466) | ✅ (33,105) | ✅ (33,590) |
| `LCWaikiki` | ✅ (18,540) | ✅ (15,651) | ✅ (18,292) | ✅ (18,359) | ✅ (18,557) | ✅ (19,059) | ✅ (18,994) |
| `Loft` | ✅ (4,785) | ✅ (4,944) | ✅ (4,918) | ✅ (4,899) | ✅ (4,862) | ✅ (4,845) | ✅ (4,872) |
| `Lufian` | ✅ (2,612) | ✅ (2,629) | ✅ (2,602) | ✅ (2,604) | ✅ (2,599) | ✅ (2,643) | ✅ (2,638) |
| `Mudo` | ✅ (2,133) | ✅ (2,130) | ✅ (2,117) | ✅ (2,037) | ✅ (2,089) | ✅ (2,115) | ✅ (2,101) |
| `Pazarama` | ✅ (6,624) | ✅ (6,613) | ✅ (6,633) | ✅ (6,642) | ✅ (6,638) | ✅ (6,616) | ✅ (6,618) |
| `PullandBear` | ✅ (2,541) | ✅ (2,538) | ✅ (2,533) | ✅ (2,543) | ✅ (2,557) | ✅ (2,674) | ✅ (2,667) |
| `Stradivarius` | ✅ (4,026) | ✅ (3,920) | ✅ (3,876) | ✅ (4,008) | ✅ (4,000) | ✅ (3,987) | ✅ (4,046) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,406) | ✅ (7,380) | ✅ (7,354) | ✅ (7,375) | ✅ (7,358) | ✅ (7,405) | ✅ (7,397) |
| `Zara` | ✅ (7,378) | ✅ (7,305) | ✅ (7,220) | ✅ (7,266) | ✅ (7,274) | ✅ (7,286) | ✅ (7,259) |
| `adL` | ✅ (2,907) | ✅ (2,816) | ✅ (2,754) | ✅ (2,803) | ✅ (2,802) | ✅ (2,739) | ✅ (2,732) |
| `addax` | ✅ (1,600) | ✅ (1,600) | ✅ (1,600) | ✅ (1,577) | ✅ (1,571) | ✅ (1,582) | ✅ (1,587) |
| `beymenclub` | ✅ (1,839) | ✅ (1,830) | ✅ (1,823) | ✅ (1,816) | ✅ (1,809) | ✅ (1,816) | ✅ (1,804) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (16/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (68) | ❌ MISSING | ❌ MISSING | ✅ (68) | ✅ (68) | ❌ MISSING | ✅ (68) |
| `Aygaz` | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) |
| `Baskentgaz` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `EPDK` | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (52,980) | ✅ (17,974) | ❌ MISSING | ✅ (70,332) | ✅ (52,834) | ✅ (17,763) | ❌ MISSING |
| `IGDAS` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `ISKI` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `IZSU` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Ipragaz` | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ✅ (84) |
| `Izmirgaz` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Komurdeposu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Milangaz` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `Mogaz` | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ✅ (81) |
| `Odunal` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) |
| `Tetik` | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) |
| `Yakgelsin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (3/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,506) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,340) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,314) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (301) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (249) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (251) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,692) | ❌ MISSING | ❌ MISSING | ✅ (6,654) | ✅ (6,677) | ❌ MISSING | ✅ (6,268) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,317) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,321) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,061) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,057) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,187) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,996) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,003) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,489) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (674) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (165) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,297) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (900) | ✅ (900) | ✅ (900) | ✅ (902) | ✅ (903) | ✅ (903) | ✅ (903) |
| `HomeGoods/Armut` | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,448) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (1,023) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,001) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,558) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,473) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (20,203) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,149) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (20,339) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,467) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,830) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,584) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,652) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,721) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (484) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (472) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (532) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (521) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (312) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (312) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (29,216) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26,814) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,411) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,396) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (36,704) | ✅ (36,681) | ✅ (36,711) | ✅ (35,945) | ✅ (35,975) | ✅ (35,955) | ✅ (35,924) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ✅ (557) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30) | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ✅ (179) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ✅ (105) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) | ❌ MISSING | ❌ MISSING |
| `Lensci` | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ✅ (793) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Poylin` | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (159) | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `ido_org` | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) | ✅ (23,019) |
| `PublicTransportation/Boat` | ✅ (131) | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (43) | ❌ MISSING | ❌ MISSING | ✅ (39) | ✅ (48) | ❌ MISSING | ✅ (50) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (14) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (42) | ❌ MISSING | ❌ MISSING | ✅ (34) | ✅ (36) | ❌ MISSING | ✅ (40) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (10) |
| `Services/EnuygunWindyCar` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Services/EtasNakliyat` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) |
| `Services/YurticiKargo` | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) |
| `VehiclePrices/Arabam` | ✅ (49) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (48) | ❌ MISSING | ✅ (42) |
| `VehiclePrices/Decathlon` | ✅ (95) | ❌ MISSING | ❌ MISSING | ✅ (94) | ✅ (93) | ❌ MISSING | ✅ (93) |
| `VehiclePrices/Euromaster` | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (32) | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) |
| `VehiclePrices/Mondial` | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `VehiclePrices/Renault` | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) |
| `VehiclePrices/Salcano` | ✅ (194) | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (42/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Apple` | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ✅ (545) |
| `AppleTR` | ✅ (1,166) | ❌ MISSING | ❌ MISSING | ✅ (1,165) | ✅ (1,166) | ❌ MISSING | ✅ (1,167) |
| `AppleTVPlus` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Arcelik` | ✅ (519) | ❌ MISSING | ❌ MISSING | ✅ (468) | ✅ (441) | ❌ MISSING | ✅ (456) |
| `Beko` | ✅ (482) | ❌ MISSING | ❌ MISSING | ✅ (476) | ✅ (469) | ❌ MISSING | ✅ (447) |
| `Beymen` | ✅ (12,302) | ❌ MISSING | ❌ MISSING | ✅ (12,278) | ✅ (12,281) | ❌ MISSING | ✅ (12,351) |
| `Casper` | ✅ (230) | ❌ MISSING | ❌ MISSING | ✅ (237) | ✅ (220) | ❌ MISSING | ✅ (201) |
| `DR` | ✅ (1,671) | ❌ MISSING | ❌ MISSING | ✅ (1,645) | ✅ (1,664) | ❌ MISSING | ✅ (1,695) |
| `DisneyPlus` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `GAIN` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `GIBIRNet` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) |
| `GSMIletisim` | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ✅ (4,159) |
| `HBOMax` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `Huawei` | ✅ (587) | ❌ MISSING | ❌ MISSING | ✅ (590) | ✅ (590) | ❌ MISSING | ✅ (590) |
| `Itopya` | ✅ (2,154) | ❌ MISSING | ❌ MISSING | ✅ (2,118) | ✅ (2,218) | ❌ MISSING | ✅ (2,271) |
| `Kablonet` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) |
| `MUBI` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Milleni` | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) |
| `MonsterNotebook` | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) | ❌ MISSING | ✅ (245) |
| `NetGSM` | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) |
| `Netflix` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) | ✅ (8,186) |
| `PozitifTeknoloji` | ✅ (1,289) | ❌ MISSING | ❌ MISSING | ✅ (1,288) | ✅ (1,312) | ❌ MISSING | ✅ (1,297) |
| `Samsung` | ✅ (307) | ❌ MISSING | ❌ MISSING | ✅ (307) | ✅ (307) | ❌ MISSING | ✅ (307) |
| `Spotify` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Superonline` | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (143) | ❌ MISSING | ✅ (141) |
| `TVPlus` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Tabii` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Teknosa` | ✅ (370,318) | ❌ MISSING | ❌ MISSING | ✅ (368,889) | ✅ (369,873) | ❌ MISSING | ✅ (354,546) |
| `Tivibu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) |
| `TurkTelekom` | ✅ (421) | ❌ MISSING | ❌ MISSING | ✅ (421) | ✅ (421) | ❌ MISSING | ✅ (416) |
| `TurkTelekomEmagaza` | ✅ (118) | ❌ MISSING | ❌ MISSING | ✅ (124) | ✅ (129) | ❌ MISSING | ✅ (130) |
| `Turkcell` | ✅ (221) | ❌ MISSING | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING | ✅ (221) |
| `TurkcellPasaj` | ✅ (625) | ❌ MISSING | ❌ MISSING | ✅ (686) | ✅ (766) | ❌ MISSING | ✅ (833) |
| `Vestel` | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) |
| `Vodafone` | ✅ (109) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (109) | ❌ MISSING | ✅ (109) |
| `VodafoneMagaza` | ✅ (2,751) | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ✅ (2,125) | ❌ MISSING | ✅ (2,792) |
| `Xiaomi` | ✅ (572) | ❌ MISSING | ❌ MISSING | ✅ (574) | ✅ (572) | ❌ MISSING | ✅ (574) |
| `YouTubePremium` | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) |
| `ArnavutkoyBelediyesi` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Avansas` | ✅ (500) | ❌ MISSING | ❌ MISSING | ✅ (500) | ✅ (499) | ❌ MISSING | ✅ (499) |
| `Biletinial` | ✅ (1,205) | ❌ MISSING | ❌ MISSING | ✅ (1,211) | ✅ (2,078) | ❌ MISSING | ✅ (1,961) |
| `DR` | ✅ (115,100) | ❌ MISSING | ❌ MISSING | ✅ (120,352) | ✅ (109,152) | ❌ MISSING | ✅ (116,840) |
| `Decathlon` | ✅ (3,112) | ❌ MISSING | ❌ MISSING | ✅ (3,158) | ✅ (3,159) | ❌ MISSING | ✅ (3,165) |
| `Diyanet` | ✅ (48) | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) |
| `DugunBuketi` | ✅ (1,681) | ❌ MISSING | ❌ MISSING | ✅ (1,729) | ✅ (1,710) | ❌ MISSING | ✅ (1,734) |
| `DugunCom` | ✅ (283) | ❌ MISSING | ❌ MISSING | ✅ (282) | ✅ (292) | ❌ MISSING | ✅ (287) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ✅ (62) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (66) | ❌ MISSING | ✅ (72) |
| `HisarTurizm` | ✅ (806) | ❌ MISSING | ❌ MISSING | ✅ (773) | ✅ (771) | ❌ MISSING | ✅ (734) |
| `IVHO` | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ✅ (695) |
| `IstanbulAkvaryum` | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) |
| `Jolly` | ✅ (445) | ❌ MISSING | ❌ MISSING | ✅ (431) | ✅ (427) | ❌ MISSING | ✅ (518) |
| `KidZania` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Korayspor` | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) |
| `MACFit` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Milli_Piyango` | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `Nezih` | ✅ (12,170) | ❌ MISSING | ❌ MISSING | ✅ (12,136) | ✅ (12,125) | ❌ MISSING | ✅ (12,163) |
| `Pazarama` | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) | ✅ (28,327) |
| `Petchef` | ✅ (353) | ❌ MISSING | ❌ MISSING | ✅ (353) | ✅ (353) | ❌ MISSING | ✅ (353) |
| `Petlebi` | ✅ (8,842) | ❌ MISSING | ❌ MISSING | ✅ (8,705) | ✅ (8,721) | ❌ MISSING | ✅ (8,723) |
| `Petzzshop` | ✅ (2,993) | ❌ MISSING | ❌ MISSING | ✅ (3,007) | ✅ (3,003) | ❌ MISSING | ✅ (2,988) |
| `SPX` | ✅ (1,585) | ❌ MISSING | ❌ MISSING | ✅ (1,569) | ✅ (1,607) | ❌ MISSING | ✅ (1,628) |
| `SporIstanbul` | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) |
| `Sportive` | ✅ (1,367) | ❌ MISSING | ❌ MISSING | ✅ (1,357) | ✅ (1,343) | ❌ MISSING | ✅ (1,324) |
| `TemizMama` | ✅ (209) | ❌ MISSING | ❌ MISSING | ✅ (210) | ✅ (218) | ❌ MISSING | ✅ (218) |
| `ToyzzShop` | ✅ (10,111) | ❌ MISSING | ❌ MISSING | ✅ (10,115) | ✅ (10,116) | ❌ MISSING | ✅ (10,120) |
| `VetArt` | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (21) |
| `Zuhal_Muzik` | ✅ (4,687) | ❌ MISSING | ❌ MISSING | ✅ (4,705) | ✅ (4,712) | ❌ MISSING | ✅ (4,714) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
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


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (185) | ❌ MISSING | ❌ MISSING | ✅ (181) | ✅ (180) | ❌ MISSING | ✅ (187) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (157) | ❌ MISSING | ✅ (159) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (29) | ❌ MISSING | ❌ MISSING | ✅ (29) | ✅ (29) | ❌ MISSING | ✅ (31) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (21) | ❌ MISSING | ✅ (20) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (61) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (497) | ✅ (497) | ❌ MISSING | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (497) | ❌ MISSING | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (46) | ❌ MISSING | ❌ MISSING | ✅ (47) | ✅ (47) | ❌ MISSING | ✅ (48) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (139) | ✅ (142) | ❌ MISSING | ✅ (142) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) |
| `Restaurants/Burger King` | ✅ (103) | ❌ MISSING | ❌ MISSING | ✅ (102) | ✅ (103) | ❌ MISSING | ✅ (103) |
| `Restaurants/Domino's` | ✅ (73) | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) |
| `Restaurants/Komagene` | ✅ (60) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (61) | ❌ MISSING | ✅ (60) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (20) | ❌ MISSING | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ✅ (50) |
| `Restaurants/Starbucks` | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (103) | ❌ MISSING | ✅ (104) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (88) | ❌ MISSING | ❌ MISSING | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (87) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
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


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (471) | ✅ (479) | ✅ (498) | ✅ (489) | ✅ (505) | ✅ (496) | ✅ (512) |
| `Cosmetics/BeymenBeauty` | ✅ (19,190) | ✅ (19,091) | ✅ (18,960) | ✅ (18,983) | ✅ (19,024) | ✅ (18,945) | ✅ (18,915) |
| `Cosmetics/Dermoeczanem` | ✅ (11,300) | ✅ (11,300) | ✅ (11,300) | ✅ (11,303) | ✅ (11,305) | ✅ (11,306) | ✅ (11,310) |
| `Cosmetics/Dermomarket` | ✅ (12,244) | ✅ (12,240) | ✅ (12,138) | ✅ (12,213) | ✅ (12,292) | ✅ (12,300) | ✅ (12,260) |
| `Cosmetics/Eveshop` | ✅ (8,411) | ✅ (8,411) | ✅ (8,411) | ✅ (8,452) | ✅ (8,452) | ✅ (8,452) | ✅ (8,546) |
| `Cosmetics/Flormar` | ✅ (370) | ✅ (370) | ✅ (370) | ✅ (371) | ✅ (371) | ✅ (371) | ✅ (369) |
| `Cosmetics/GoldenRose` | ✅ (1,445) | ✅ (1,445) | ✅ (1,444) | ✅ (1,447) | ✅ (1,445) | ✅ (1,444) | ✅ (1,442) |
| `Cosmetics/Gratis` | ✅ (12,356) | ✅ (12,354) | ✅ (12,353) | ✅ (12,186) | ✅ (12,909) | ✅ (12,998) | ✅ (13,154) |
| `Cosmetics/Kozmela` | ✅ (8,183) | ✅ (8,183) | ✅ (8,183) | ✅ (8,097) | ✅ (7,925) | ✅ (7,925) | ✅ (7,925) |
| `Cosmetics/LOccitane` | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (470) | ✅ (470) | ✅ (470) |
| `Cosmetics/M&S` | ✅ (89) | ✅ (86) | ✅ (85) | ✅ (82) | ✅ (88) | ✅ (83) | ✅ (85) |
| `Cosmetics/Pazarium` | ✅ (402) | ✅ (402) | ✅ (398) | ✅ (400) | ✅ (394) | ✅ (394) | ✅ (391) |
| `Cosmetics/Rossmann` | ✅ (9,341) | ✅ (9,587) | ✅ (9,497) | ✅ (7,157) | ✅ (9,435) | ✅ (9,496) | ✅ (9,522) |
| `Cosmetics/Watsons` | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,185) | ✅ (8,185) | ✅ (8,189) | ✅ (8,198) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,271) | ✅ (1,276) | ✅ (1,276) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (68) | ✅ (75) | ✅ (70) | ✅ (70) | ✅ (66) | ✅ (67) | ✅ (67) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,418) | ✅ (15,444) | ✅ (15,448) | ✅ (15,446) | ✅ (15,382) | ✅ (15,334) | ✅ (15,463) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (221) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (216) | ✅ (202) |
| `PersonalEffects/Derimod` | ✅ (541) | ✅ (546) | ✅ (541) | ✅ (538) | ✅ (569) | ✅ (548) | ✅ (550) |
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
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Hepsiemlak` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-24)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Getir` | 6,352 | 4,149 | -2,203 | **-34.7%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (70 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **82** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **82** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **82** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **82** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **81** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **81** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **81** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **81** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **81** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **73** | 12 |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **64** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **63** | 5,626 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **61** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **61** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **61** | 120 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **60** | 72 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **59** | 59 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **58** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **58** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **58** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **58** | 15 |
| `10_Education` | `Private_University` | 2026-10-31 | **56** | 2,306 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **56** | 695 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **56** | 182 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **56** | 155 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **56** | 112 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **56** | 82 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **56** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **56** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **56** | 40 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **56** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **56** | 26 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **56** | 25 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **50** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **48** | 131 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **43** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **43** | 91 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **42** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **41** | 116 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **35** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **34** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **34** | 18 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **31** | 60 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **25** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **24** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **24** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **24** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **24** | 35 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **22** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **22** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **22** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **22** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **18** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **18** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **18** | 15 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **16** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **16** | 80 |
| `10_Education` | `Kolejo` | 2026-12-13 | **13** | 620 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **12** | 25 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **9** | 2,898 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **8** | 353 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **5** | 26 |
| `01_Food` | `Tarım Kredi Kooperatif` | 2026-12-22 | **4** | 330 |
| `11_Restaurants` | `Restaurants/Terra Pizza` | 2026-12-22 | **4** | 87 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-23 | **3** | 470 |
| `09_Recreation` | `TemizMama` | 2026-12-23 | **3** | 218 |
| `09_Recreation` | `Getir` | 2026-12-23 | **3** | 112 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **3** | 35 |
| `11_Restaurants` | `Restaurants/Köfteci Yusuf` | 2026-12-23 | **3** | 20 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **3** | 19 |

</details>
