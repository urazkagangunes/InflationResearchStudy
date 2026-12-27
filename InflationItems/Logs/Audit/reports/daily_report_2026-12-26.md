# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-26` | **Updated At:** `2026-12-27 02:21:08` | **Overall Success:** `238/342` (**69.6%**) | **Total Items Collected:** `871,939`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-26) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-26`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.79%** today (`1d`), **+0.40%** this week (`7d`), **+0.92%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `102.19` (base `2026-11-24=100`) | **Cumulative:** `+2.19%` | **Month-to-Date (`2026-12`):** `+2.13%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-25` | Weekly (7d)<br>`vs 2026-12-19` | Monthly (30d)<br>`vs 2026-11-26` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.79%** | **+0.40%** | **+0.92%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.03% | +0.32% | +1.34% |
| **Simple Average** *(Carli — equal product weight)* | +0.14% | +0.40% | +0.97% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.01% | -0.03% | +0.95% |
| **Rent Only** *(Housing `0411`)* | +10.24% | +1.14% | -4.84% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.79%** | **+1.48%** | **+2.34%** |
| **Matched Products** *(same item on both dates)* | 757,246 | 756,745 | 368,979 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 84.7% | 85.2% | 83.2% |
| **Subcategory Coverage** *(COICOP subcategories)* | 319/428 (74.5%) | 320/428 (74.8%) | 312/428 (72.9%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 8.2% Up · 🔻 1.5% Down · ➖ 90.4% Same | 🔺 14.5% Up · 🔻 5.5% Down · ➖ 80.1% Same | 🔺 16.2% Up · 🔻 11.9% Down · ➖ 71.8% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **-0.19%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.34%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.91%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.83%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.01%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+2.95%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 16/21 | **+6.04%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+0.69%**<br><sub>96.9% wt · 9/14 subcats</sub> | **-2.67%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 29/32 | **-0.06%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.17%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+2.13%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 35/36 | **-0.00%**<br><sub>96.5% wt · 33/34 subcats</sub> | **+0.32%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.49%**<br><sub>89.1% wt · 30/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 40/44 | **+0.21%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.34%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.41%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 29/31 | **+0.05%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.32%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.15%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.09%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.10%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 6/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 74,753 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,083 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 16 / 21 | 76.2% | 26,571 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 29 / 32 | 90.6% | 172,635 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 23,914 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 35 / 36 | 97.2% | 21,644 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 40 / 44 | 90.9% | 381,702 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 29 / 31 | 93.5% | 163,509 rows | 🟡 **Partial Success** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,100 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) |
| `Arden` | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) |
| `Basdas` | ✅ (2,688) | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (93) | ✅ (93) |
| `BizimMarket` | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) | ✅ (1,592) | ✅ (1,581) |
| `Cagri` | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) | ✅ (7,198) | ✅ (7,205) |
| `CarrefourSA` | ✅ (4,987) | ✅ (4,785) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,922) | ✅ (3,928) |
| `Getir` | ✅ (4,193) | ✅ (4,184) | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) | ✅ (4,149) | ❌ MISSING |
| `Gurmar` | ✅ (3,433) | ✅ (3,370) | ✅ (3,342) | ✅ (3,342) | ✅ (3,429) | ✅ (3,410) | ✅ (3,426) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,883) | ✅ (4,898) | ✅ (4,919) | ✅ (4,968) | ✅ (4,968) | ✅ (4,974) | ✅ (4,964) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,655) | ✅ (2,647) | ✅ (2,648) | ✅ (2,631) | ✅ (2,625) | ✅ (2,627) | ✅ (2,619) |
| `Kale` | ✅ (3,302) | ✅ (3,298) | ✅ (3,300) | ✅ (3,298) | ✅ (3,304) | ✅ (3,297) | ✅ (3,313) |
| `Kim` | ✅ (2,221) | ✅ (2,214) | ✅ (2,241) | ✅ (2,237) | ✅ (2,242) | ✅ (2,275) | ✅ (2,269) |
| `Macrocenter` | ✅ (8,347) | ✅ (8,103) | ✅ (8,232) | ✅ (8,049) | ✅ (7,787) | ✅ (8,045) | ✅ (8,001) |
| `Marketzade` | ✅ (2,738) | ✅ (2,738) | ✅ (2,748) | ✅ (2,748) | ✅ (2,732) | ✅ (2,736) | ✅ (2,736) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,394) | ✅ (5,354) | ✅ (5,374) | ✅ (5,347) | ✅ (5,257) | ✅ (5,340) | ✅ (5,313) |
| `Pazarama` | ✅ (11,161) | ✅ (11,174) | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) | ✅ (10,890) | ❌ MISSING |
| `Sariyer` | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) | ✅ (6,308) | ✅ (6,324) |
| `Tarım Kredi Kooperatif` | ✅ (416) | ✅ (389) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) | ✅ (8,225) | ✅ (8,214) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) | ❌ MISSING | ❌ MISSING | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) | ❌ MISSING | ❌ MISSING | ✅ (322) |
| `BirGun` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) | ❌ MISSING | ❌ MISSING | ✅ (566) |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) | ❌ MISSING | ❌ MISSING | ✅ (96) |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) | ❌ MISSING | ❌ MISSING | ✅ (507) |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) | ❌ MISSING | ❌ MISSING | ✅ (659) |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) | ❌ MISSING | ❌ MISSING | ✅ (145) |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) | ❌ MISSING | ❌ MISSING | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) | ❌ MISSING | ❌ MISSING | ✅ (132) |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) |
| `TekelList` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (857) | ❌ MISSING | ❌ MISSING | ✅ (873) |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,532) | ✅ (3,513) | ✅ (3,508) | ✅ (3,500) | ✅ (3,546) | ✅ (3,570) | ❌ MISSING |
| `Avva` | ✅ (1,603) | ✅ (1,575) | ✅ (1,556) | ✅ (1,577) | ✅ (1,561) | ✅ (1,606) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,216) | ✅ (5,195) | ✅ (5,169) | ✅ (5,175) | ✅ (5,109) | ✅ (5,091) | ❌ MISSING |
| `Civil` | ✅ (9,225) | ✅ (9,166) | ✅ (9,159) | ✅ (9,113) | ✅ (9,127) | ✅ (8,555) | ❌ MISSING |
| `Colins` | ✅ (5,761) | ✅ (5,738) | ✅ (5,735) | ✅ (5,767) | ✅ (5,764) | ✅ (5,799) | ❌ MISSING |
| `Defacto` | ✅ (8,849) | ✅ (8,630) | ✅ (9,516) | ✅ (9,260) | ✅ (9,200) | ✅ (9,007) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (16,582) | ✅ (16,687) | ✅ (16,769) | ✅ (16,506) | ✅ (16,569) | ✅ (16,583) | ❌ MISSING |
| `Koton` | ✅ (27,825) | ✅ (27,475) | ✅ (26,036) | ✅ (28,466) | ✅ (33,105) | ✅ (33,590) | ❌ MISSING |
| `LCWaikiki` | ✅ (15,651) | ✅ (18,292) | ✅ (18,359) | ✅ (18,557) | ✅ (19,059) | ✅ (18,994) | ❌ MISSING |
| `Loft` | ✅ (4,944) | ✅ (4,918) | ✅ (4,899) | ✅ (4,862) | ✅ (4,845) | ✅ (4,872) | ❌ MISSING |
| `Lufian` | ✅ (2,629) | ✅ (2,602) | ✅ (2,604) | ✅ (2,599) | ✅ (2,643) | ✅ (2,638) | ❌ MISSING |
| `Mudo` | ✅ (2,130) | ✅ (2,117) | ✅ (2,037) | ✅ (2,089) | ✅ (2,115) | ✅ (2,101) | ❌ MISSING |
| `Pazarama` | ✅ (6,613) | ✅ (6,633) | ✅ (6,642) | ✅ (6,638) | ✅ (6,616) | ✅ (6,618) | ❌ MISSING |
| `PullandBear` | ✅ (2,538) | ✅ (2,533) | ✅ (2,543) | ✅ (2,557) | ✅ (2,674) | ✅ (2,667) | ❌ MISSING |
| `Stradivarius` | ✅ (3,920) | ✅ (3,876) | ✅ (4,008) | ✅ (4,000) | ✅ (3,987) | ✅ (4,046) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,380) | ✅ (7,354) | ✅ (7,375) | ✅ (7,358) | ✅ (7,405) | ✅ (7,397) | ❌ MISSING |
| `Zara` | ✅ (7,305) | ✅ (7,220) | ✅ (7,266) | ✅ (7,274) | ✅ (7,286) | ✅ (7,259) | ❌ MISSING |
| `adL` | ✅ (2,816) | ✅ (2,754) | ✅ (2,803) | ✅ (2,802) | ✅ (2,739) | ✅ (2,732) | ❌ MISSING |
| `addax` | ✅ (1,600) | ✅ (1,600) | ✅ (1,577) | ✅ (1,571) | ✅ (1,582) | ✅ (1,587) | ❌ MISSING |
| `beymenclub` | ✅ (1,830) | ✅ (1,823) | ✅ (1,816) | ✅ (1,809) | ✅ (1,816) | ✅ (1,804) | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (16/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (68) | ✅ (68) | ❌ MISSING | ✅ (68) | ✅ (68) |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `EPDK` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,974) | ❌ MISSING | ✅ (70,332) | ✅ (52,834) | ✅ (17,763) | ❌ MISSING | ✅ (26,011) |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `ISKI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `IZSU` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (3) |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ✅ (81) | ✅ (81) |
| `Odunal` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (29/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,751) |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,314) | ❌ MISSING | ❌ MISSING | ✅ (1,249) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (301) | ❌ MISSING | ❌ MISSING | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ✅ (1,085) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (251) | ❌ MISSING | ❌ MISSING | ✅ (250) |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ❌ MISSING | ✅ (6,654) | ✅ (6,677) | ❌ MISSING | ✅ (6,268) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ✅ (1,659) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,321) | ❌ MISSING | ❌ MISSING | ✅ (2,322) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,057) | ❌ MISSING | ❌ MISSING | ✅ (19,063) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ✅ (5,189) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,003) | ❌ MISSING | ❌ MISSING | ✅ (2,087) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,489) | ❌ MISSING | ❌ MISSING | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (165) | ❌ MISSING | ❌ MISSING | ✅ (171) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ✅ (8,280) |
| `Getir` | ✅ (900) | ✅ (900) | ✅ (902) | ✅ (903) | ✅ (903) | ✅ (903) | ❌ MISSING |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ❌ MISSING | ❌ MISSING | ✅ (1,446) |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,001) | ❌ MISSING | ❌ MISSING | ✅ (1,037) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,473) | ❌ MISSING | ❌ MISSING | ✅ (4,342) |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,149) | ❌ MISSING | ❌ MISSING | ✅ (20,288) |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ✅ (1,265) |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,467) | ❌ MISSING | ❌ MISSING | ✅ (21,535) |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,584) | ❌ MISSING | ❌ MISSING | ✅ (1,421) |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,721) | ❌ MISSING | ❌ MISSING | ✅ (3,633) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (472) | ❌ MISSING | ❌ MISSING | ✅ (483) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) | ❌ MISSING | ❌ MISSING | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (521) | ❌ MISSING | ❌ MISSING | ✅ (514) |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (312) | ❌ MISSING | ❌ MISSING | ✅ (312) |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26,814) | ❌ MISSING | ❌ MISSING | ✅ (25,425) |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,396) | ❌ MISSING | ❌ MISSING | ✅ (3,388) |
| `Pazarama` | ✅ (36,681) | ✅ (36,711) | ✅ (35,945) | ✅ (35,975) | ✅ (35,955) | ✅ (35,924) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) | ❌ MISSING | ❌ MISSING | ✅ (557) |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30) | ❌ MISSING | ❌ MISSING | ✅ (31) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ✅ (8,046) |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ✅ (7,761) |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) | ❌ MISSING | ❌ MISSING | ✅ (135) |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) | ❌ MISSING | ❌ MISSING | ✅ (178) |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (105) |
| `Lensci` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (64) |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (720) |
| `Poylin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (159) | ❌ MISSING | ❌ MISSING | ✅ (159) |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ✅ (5,679) |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `ido_org` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) | ❌ MISSING | ❌ MISSING | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (35/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,217) | ✅ (23,212) | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) | ✅ (23,019) | ❌ MISSING |
| `PublicTransportation/Boat` | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ❌ MISSING | ✅ (39) | ✅ (48) | ❌ MISSING | ✅ (50) | ✅ (52) |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (14) | ✅ (15) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ❌ MISSING | ✅ (34) | ✅ (36) | ❌ MISSING | ✅ (40) | ✅ (43) |
| `PublicTransportation/Minibus` | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (10) | ✅ (8) |
| `Services/EnuygunWindyCar` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Services/EtasNakliyat` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (48) | ❌ MISSING | ✅ (42) | ✅ (45) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ❌ MISSING | ✅ (94) | ✅ (93) | ❌ MISSING | ✅ (93) | ✅ (94) |
| `VehiclePrices/Euromaster` | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) |
| `VehiclePrices/Renault` | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (40/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Apple` | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ✅ (545) | ✅ (545) |
| `AppleTR` | ❌ MISSING | ❌ MISSING | ✅ (1,165) | ✅ (1,166) | ❌ MISSING | ✅ (1,167) | ✅ (1,167) |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Arcelik` | ❌ MISSING | ❌ MISSING | ✅ (468) | ✅ (441) | ❌ MISSING | ✅ (456) | ✅ (428) |
| `Beko` | ❌ MISSING | ❌ MISSING | ✅ (476) | ✅ (469) | ❌ MISSING | ✅ (447) | ✅ (437) |
| `Beymen` | ❌ MISSING | ❌ MISSING | ✅ (12,278) | ✅ (12,281) | ❌ MISSING | ✅ (12,351) | ✅ (12,423) |
| `Casper` | ❌ MISSING | ❌ MISSING | ✅ (237) | ✅ (220) | ❌ MISSING | ✅ (201) | ✅ (210) |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (1,645) | ✅ (1,664) | ❌ MISSING | ✅ (1,695) | ✅ (1,719) |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) |
| `GAIN` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ✅ (4,472) | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ✅ (4,159) | ✅ (4,159) |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `Huawei` | ❌ MISSING | ❌ MISSING | ✅ (590) | ✅ (590) | ❌ MISSING | ✅ (590) | ✅ (590) |
| `Itopya` | ❌ MISSING | ❌ MISSING | ✅ (2,118) | ✅ (2,218) | ❌ MISSING | ✅ (2,271) | ✅ (2,257) |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) |
| `MUBI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Milleni` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) |
| `MonsterNotebook` | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) | ❌ MISSING | ✅ (245) | ✅ (245) |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) |
| `Netflix` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,331) | ✅ (8,335) | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) | ✅ (8,186) | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ✅ (1,288) | ✅ (1,312) | ❌ MISSING | ✅ (1,297) | ✅ (1,293) |
| `Samsung` | ❌ MISSING | ❌ MISSING | ✅ (307) | ✅ (307) | ❌ MISSING | ✅ (307) | ✅ (307) |
| `Spotify` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Superonline` | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (143) | ❌ MISSING | ✅ (141) | ✅ (141) |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Tabii` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Teknosa` | ❌ MISSING | ❌ MISSING | ✅ (368,889) | ✅ (369,873) | ❌ MISSING | ✅ (354,546) | ✅ (350,525) |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ✅ (421) | ✅ (421) | ❌ MISSING | ✅ (416) | ✅ (416) |
| `TurkTelekomEmagaza` | ❌ MISSING | ❌ MISSING | ✅ (124) | ✅ (129) | ❌ MISSING | ✅ (130) | ✅ (130) |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) |
| `TurkcellPasaj` | ❌ MISSING | ❌ MISSING | ✅ (686) | ✅ (766) | ❌ MISSING | ✅ (833) | ✅ (824) |
| `Vestel` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) | ✅ (63) |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (109) | ❌ MISSING | ✅ (109) | ✅ (109) |
| `VodafoneMagaza` | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ✅ (2,125) | ❌ MISSING | ✅ (2,792) | ✅ (2,808) |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ✅ (574) | ✅ (572) | ❌ MISSING | ✅ (574) | ✅ (574) |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (29/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `Avansas` | ❌ MISSING | ❌ MISSING | ✅ (500) | ✅ (499) | ❌ MISSING | ✅ (499) | ✅ (499) |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ✅ (1,211) | ✅ (2,078) | ❌ MISSING | ✅ (1,961) | ✅ (1,773) |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (120,352) | ✅ (109,152) | ❌ MISSING | ✅ (116,840) | ✅ (111,241) |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ✅ (3,158) | ✅ (3,159) | ❌ MISSING | ✅ (3,165) | ✅ (3,168) |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ✅ (1,729) | ✅ (1,710) | ❌ MISSING | ✅ (1,734) | ✅ (1,707) |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ✅ (282) | ✅ (292) | ❌ MISSING | ✅ (287) | ✅ (287) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (66) | ❌ MISSING | ✅ (72) | ✅ (72) |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ✅ (773) | ✅ (771) | ❌ MISSING | ✅ (734) | ✅ (725) |
| `IVHO` | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) |
| `Jolly` | ❌ MISSING | ❌ MISSING | ✅ (431) | ✅ (427) | ❌ MISSING | ✅ (518) | ✅ (496) |
| `KidZania` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) |
| `MACFit` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) |
| `Nezih` | ❌ MISSING | ❌ MISSING | ✅ (12,136) | ✅ (12,125) | ❌ MISSING | ✅ (12,163) | ✅ (12,256) |
| `Pazarama` | ✅ (28,496) | ✅ (28,402) | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) | ✅ (28,327) | ❌ MISSING |
| `Petchef` | ❌ MISSING | ❌ MISSING | ✅ (353) | ✅ (353) | ❌ MISSING | ✅ (353) | ✅ (353) |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ✅ (8,705) | ✅ (8,721) | ❌ MISSING | ✅ (8,723) | ✅ (8,842) |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ✅ (3,007) | ✅ (3,003) | ❌ MISSING | ✅ (2,988) | ✅ (2,982) |
| `SPX` | ❌ MISSING | ❌ MISSING | ✅ (1,569) | ✅ (1,607) | ❌ MISSING | ✅ (1,628) | ✅ (1,597) |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Sportive` | ❌ MISSING | ❌ MISSING | ✅ (1,357) | ✅ (1,343) | ❌ MISSING | ✅ (1,324) | ✅ (1,322) |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ✅ (210) | ✅ (218) | ❌ MISSING | ✅ (218) | ✅ (216) |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ✅ (10,115) | ✅ (10,116) | ❌ MISSING | ✅ (10,120) | ✅ (10,120) |
| `VetArt` | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ✅ (4,705) | ✅ (4,712) | ❌ MISSING | ✅ (4,714) | ✅ (4,722) |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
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


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ❌ MISSING | ✅ (181) | ✅ (180) | ❌ MISSING | ✅ (187) | ✅ (191) |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ✅ (498) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (157) | ❌ MISSING | ✅ (159) | ✅ (157) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ❌ MISSING | ✅ (29) | ✅ (29) | ❌ MISSING | ✅ (31) | ✅ (31) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (21) | ❌ MISSING | ✅ (20) | ✅ (19) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (62) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ❌ MISSING | ✅ (497) | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ❌ MISSING | ✅ (47) | ✅ (47) | ❌ MISSING | ✅ (48) | ✅ (48) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ❌ MISSING | ✅ (139) | ✅ (142) | ❌ MISSING | ✅ (142) | ✅ (142) |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) |
| `Restaurants/Burger King` | ❌ MISSING | ❌ MISSING | ✅ (102) | ✅ (103) | ❌ MISSING | ✅ (103) | ✅ (104) |
| `Restaurants/Domino's` | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (61) | ❌ MISSING | ✅ (60) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ✅ (50) | ✅ (54) |
| `Restaurants/Starbucks` | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (103) | ❌ MISSING | ✅ (104) | ✅ (105) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ❌ MISSING | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (87) | ✅ (87) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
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

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (479) | ✅ (498) | ✅ (489) | ✅ (505) | ✅ (496) | ✅ (512) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,091) | ✅ (18,960) | ✅ (18,983) | ✅ (19,024) | ✅ (18,945) | ✅ (18,915) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,300) | ✅ (11,300) | ✅ (11,303) | ✅ (11,305) | ✅ (11,306) | ✅ (11,310) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,240) | ✅ (12,138) | ✅ (12,213) | ✅ (12,292) | ✅ (12,300) | ✅ (12,260) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,411) | ✅ (8,411) | ✅ (8,452) | ✅ (8,452) | ✅ (8,452) | ✅ (8,546) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (370) | ✅ (370) | ✅ (371) | ✅ (371) | ✅ (371) | ✅ (369) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,445) | ✅ (1,444) | ✅ (1,447) | ✅ (1,445) | ✅ (1,444) | ✅ (1,442) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,354) | ✅ (12,353) | ✅ (12,186) | ✅ (12,909) | ✅ (12,998) | ✅ (13,154) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,183) | ✅ (8,183) | ✅ (8,097) | ✅ (7,925) | ✅ (7,925) | ✅ (7,925) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (470) | ✅ (470) | ✅ (470) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (86) | ✅ (85) | ✅ (82) | ✅ (88) | ✅ (83) | ✅ (85) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (402) | ✅ (398) | ✅ (400) | ✅ (394) | ✅ (394) | ✅ (391) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,587) | ✅ (9,497) | ✅ (7,157) | ✅ (9,435) | ✅ (9,496) | ✅ (9,522) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (8,266) | ✅ (8,266) | ✅ (8,185) | ✅ (8,185) | ✅ (8,189) | ✅ (8,198) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,271) | ✅ (1,276) | ✅ (1,276) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (75) | ✅ (70) | ✅ (70) | ✅ (66) | ✅ (67) | ✅ (67) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,444) | ✅ (15,448) | ✅ (15,446) | ✅ (15,382) | ✅ (15,334) | ✅ (15,463) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (216) | ✅ (202) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (546) | ✅ (541) | ✅ (538) | ✅ (569) | ✅ (548) | ✅ (550) | ❌ MISSING |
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
| `04_Housing` | `ASKI` | ❌ MISSING |
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `04_Housing` | `Ulusoy` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `GSMIletisim` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-25)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/Train` | 10 | 8 | -2 | **-20.0%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (74 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **65** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **64** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **63** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **63** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **62** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **62** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **62** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **61** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **61** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **61** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **61** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **61** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **61** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **60** | 59 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **57** | 695 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **57** | 155 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **57** | 82 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **57** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **57** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **57** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **56** | 322 |
| `02_Alcohol_Tobacco` | `MilliGazete` | 2026-11-01 | **56** | 104 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **56** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **51** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **49** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **49** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **46** | 44 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **44** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **44** | 91 |
| `06_Health` | `Selcukecza` | 2026-11-14 | **43** | 5,679 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **37** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **36** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **35** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **35** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **31** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **29** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **26** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **25** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **25** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **25** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **25** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **24** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **23** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **23** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **23** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **23** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **19** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **19** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **19** | 15 |
| `06_Health` | `LensMarket` | 2026-12-10 | **17** | 135 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **17** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **17** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **17** | 80 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **13** | 25 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **12** | 7,761 |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | 2026-12-15 | **12** | 132 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **9** | 353 |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | 2026-12-18 | **9** | 56 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **8** | 56 |
| `05_Furnishings` | `HomeGoods/Armut` | 2026-12-20 | **7** | 15 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **6** | 26 |
| `01_Food` | `Tarım Kredi Kooperatif` | 2026-12-22 | **5** | 330 |
| `06_Health` | `Poylin` | 2026-12-23 | **4** | 159 |
| `06_Health` | `LensOptikal` | 2026-12-23 | **4** | 105 |
| `05_Furnishings` | `HomeGoods/OnlineKombi` | 2026-12-23 | **4** | 85 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **4** | 35 |
| `11_Restaurants` | `Restaurants/Köfteci Yusuf` | 2026-12-23 | **4** | 20 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **4** | 19 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/LoyaMakina` | 2026-12-24 | **3** | 1,659 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-24 | **3** | 1,502 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-12-24 | **3** | 873 |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 2026-12-24 | **3** | 659 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-24 | **3** | 164 |
| `06_Health` | `GozumOptik` | 2026-12-24 | **3** | 31 |

</details>
