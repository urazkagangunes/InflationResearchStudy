# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-25` | **Updated At:** `2026-12-25 23:43:21` | **Overall Success:** `85/342` (**24.9%**) | **Total Items Collected:** `376,121`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-25) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-25`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.02%** today (`1d`), **+0.08%** this week (`7d`), **-1.01%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.47` (base `2026-11-24=100`) | **Cumulative:** `+1.47%` | **Month-to-Date (`2026-12`):** `+1.40%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-24` | Weekly (7d)<br>`vs 2026-12-18` | Monthly (30d)<br>`vs 2026-11-25` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.02%** | **+0.08%** | **-1.01%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.02% | +0.08% | -1.01% |
| **Simple Average** *(Carli — equal product weight)* | -0.02% | +0.06% | +0.38% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.02% | -0.03% | -0.15% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.02%** | **+0.78%** | **+1.47%** |
| **Matched Products** *(same item on both dates)* | 269,489 | 245,287 | 178,981 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 45.9% | 44.6% | 17.2% |
| **Subcategory Coverage** *(COICOP subcategories)* | 221/428 (51.6%) | 219/428 (51.2%) | 121/428 (28.3%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.8% Up · 🔻 2.2% Down · ➖ 96.0% Same | 🔺 5.5% Up · 🔻 6.4% Down · ➖ 88.1% Same | 🔺 13.1% Up · 🔻 9.8% Down · ➖ 77.1% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 2/24 | **+0.05%**<br><sub>93.1% wt · 78/130 subcats</sub> | **+0.07%**<br><sub>87.6% wt · 76/130 subcats</sub> | N/A<br><sub>0.0% wt · 0/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.25%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.03%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.40%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **+0.18%**<br><sub>20.7% wt · 2/14 subcats</sub> | **+0.31%**<br><sub>20.7% wt · 2/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 2/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.22%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 1/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/44 | **-0.65%**<br><sub>42.9% wt · 5/11 subcats</sub> | **+1.11%**<br><sub>42.9% wt · 5/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | **-0.07%**<br><sub>52.9% wt · 15/30 subcats</sub> | **+1.80%**<br><sub>52.9% wt · 15/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 0/9 | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.00%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.68%**<br><sub>100.0% wt · 34/35 subcats</sub> | **+0.35%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 2 / 24 | 8.3% | 15,039 rows | 🔴 **Critical Missing** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 146,590 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 2 / 32 | 6.2% | 36,827 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 20 | 5.0% | 52 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 1 / 36 | 2.8% | 23,019 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 44 | 2.3% | 8,186 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 28,439 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 0 / 9 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 114,260 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (2/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) | ❌ MISSING |
| `Arden` | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) | ❌ MISSING |
| `Basdas` | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ❌ MISSING |
| `BizimMarket` | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) | ❌ MISSING |
| `Cagri` | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) | ❌ MISSING |
| `CarrefourSA` | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) | ✅ (4,149) |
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
| `Pazarama` | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) | ✅ (10,890) |
| `Sariyer` | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (416) | ✅ (416) | ✅ (389) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING |
| `sehzade` | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) | ❌ MISSING |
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

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (68) | ❌ MISSING | ❌ MISSING | ✅ (68) | ✅ (68) | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `EPDK` | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (52,980) | ✅ (17,974) | ❌ MISSING | ✅ (70,332) | ✅ (52,834) | ✅ (17,763) | ❌ MISSING |
| `IGDAS` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `ISKI` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `IZSU` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ❌ MISSING |
| `Odunal` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `Tetik` | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (2/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,506) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,340) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,314) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (301) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (249) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (251) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,692) | ❌ MISSING | ❌ MISSING | ✅ (6,654) | ✅ (6,677) | ❌ MISSING | ❌ MISSING |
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

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (1/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) | ✅ (23,019) |
| `PublicTransportation/Boat` | ✅ (131) | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (43) | ❌ MISSING | ❌ MISSING | ✅ (39) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (42) | ❌ MISSING | ❌ MISSING | ✅ (34) | ✅ (36) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (49) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (95) | ❌ MISSING | ❌ MISSING | ✅ (94) | ✅ (93) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (32) | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Apple` | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ❌ MISSING |
| `AppleTR` | ✅ (1,166) | ❌ MISSING | ❌ MISSING | ✅ (1,165) | ✅ (1,166) | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Arcelik` | ✅ (519) | ❌ MISSING | ❌ MISSING | ✅ (468) | ✅ (441) | ❌ MISSING | ❌ MISSING |
| `Beko` | ✅ (482) | ❌ MISSING | ❌ MISSING | ✅ (476) | ✅ (469) | ❌ MISSING | ❌ MISSING |
| `Beymen` | ✅ (12,302) | ❌ MISSING | ❌ MISSING | ✅ (12,278) | ✅ (12,281) | ❌ MISSING | ❌ MISSING |
| `Casper` | ✅ (230) | ❌ MISSING | ❌ MISSING | ✅ (237) | ✅ (220) | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (1,671) | ❌ MISSING | ❌ MISSING | ✅ (1,645) | ✅ (1,664) | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `GAIN` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Huawei` | ✅ (587) | ❌ MISSING | ❌ MISSING | ✅ (590) | ✅ (590) | ❌ MISSING | ❌ MISSING |
| `Itopya` | ✅ (2,154) | ❌ MISSING | ❌ MISSING | ✅ (2,118) | ✅ (2,218) | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `MUBI` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Milleni` | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `MonsterNotebook` | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Netflix` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) | ✅ (8,186) |
| `PozitifTeknoloji` | ✅ (1,289) | ❌ MISSING | ❌ MISSING | ✅ (1,288) | ✅ (1,312) | ❌ MISSING | ❌ MISSING |
| `Samsung` | ✅ (307) | ❌ MISSING | ❌ MISSING | ✅ (307) | ✅ (307) | ❌ MISSING | ❌ MISSING |
| `Spotify` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Superonline` | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (143) | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Tabii` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Teknosa` | ✅ (370,318) | ❌ MISSING | ❌ MISSING | ✅ (368,889) | ✅ (369,873) | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ✅ (421) | ❌ MISSING | ❌ MISSING | ✅ (421) | ✅ (421) | ❌ MISSING | ❌ MISSING |
| `TurkTelekomEmagaza` | ✅ (118) | ❌ MISSING | ❌ MISSING | ✅ (124) | ✅ (129) | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ✅ (221) | ❌ MISSING | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING | ❌ MISSING |
| `TurkcellPasaj` | ✅ (625) | ❌ MISSING | ❌ MISSING | ✅ (686) | ✅ (766) | ❌ MISSING | ❌ MISSING |
| `Vestel` | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ✅ (109) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (109) | ❌ MISSING | ❌ MISSING |
| `VodafoneMagaza` | ✅ (2,751) | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ✅ (2,125) | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ✅ (572) | ❌ MISSING | ❌ MISSING | ✅ (574) | ✅ (572) | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (2/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Avansas` | ✅ (500) | ❌ MISSING | ❌ MISSING | ✅ (500) | ✅ (499) | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ✅ (1,205) | ❌ MISSING | ❌ MISSING | ✅ (1,211) | ✅ (2,078) | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (115,100) | ❌ MISSING | ❌ MISSING | ✅ (120,352) | ✅ (109,152) | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ✅ (3,112) | ❌ MISSING | ❌ MISSING | ✅ (3,158) | ✅ (3,159) | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ✅ (48) | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ✅ (1,681) | ❌ MISSING | ❌ MISSING | ✅ (1,729) | ✅ (1,710) | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ✅ (283) | ❌ MISSING | ❌ MISSING | ✅ (282) | ✅ (292) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ✅ (62) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (66) | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ✅ (806) | ❌ MISSING | ❌ MISSING | ✅ (773) | ✅ (771) | ❌ MISSING | ❌ MISSING |
| `IVHO` | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING |
| `Jolly` | ✅ (445) | ❌ MISSING | ❌ MISSING | ✅ (431) | ✅ (427) | ❌ MISSING | ❌ MISSING |
| `KidZania` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `MACFit` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `Nezih` | ✅ (12,170) | ❌ MISSING | ❌ MISSING | ✅ (12,136) | ✅ (12,125) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) | ✅ (28,327) |
| `Petchef` | ✅ (353) | ❌ MISSING | ❌ MISSING | ✅ (353) | ✅ (353) | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ✅ (8,842) | ❌ MISSING | ❌ MISSING | ✅ (8,705) | ✅ (8,721) | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ✅ (2,993) | ❌ MISSING | ❌ MISSING | ✅ (3,007) | ✅ (3,003) | ❌ MISSING | ❌ MISSING |
| `SPX` | ✅ (1,585) | ❌ MISSING | ❌ MISSING | ✅ (1,569) | ✅ (1,607) | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `Sportive` | ✅ (1,367) | ❌ MISSING | ❌ MISSING | ✅ (1,357) | ✅ (1,343) | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ✅ (209) | ❌ MISSING | ❌ MISSING | ✅ (210) | ✅ (218) | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ✅ (10,111) | ❌ MISSING | ❌ MISSING | ✅ (10,115) | ✅ (10,116) | ❌ MISSING | ❌ MISSING |
| `VetArt` | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,687) | ❌ MISSING | ❌ MISSING | ✅ (4,705) | ✅ (4,712) | ❌ MISSING | ❌ MISSING |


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

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (185) | ❌ MISSING | ❌ MISSING | ✅ (181) | ✅ (180) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (157) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (29) | ❌ MISSING | ❌ MISSING | ✅ (29) | ✅ (29) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (61) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (497) | ✅ (497) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (497) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (46) | ❌ MISSING | ❌ MISSING | ✅ (47) | ✅ (47) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (139) | ✅ (142) | ❌ MISSING | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (103) | ❌ MISSING | ❌ MISSING | ✅ (102) | ✅ (103) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (60) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (61) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (103) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (88) | ❌ MISSING | ❌ MISSING | ✅ (87) | ✅ (87) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 12_Insurance — 7-Day CSV Matrix (0/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-24)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Getir` | 6,352 | 4,149 | -2,203 | **-34.7%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (28 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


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
| `03_Clothing` | `DryCenter` | 2026-10-29 | **58** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **58** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **58** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **58** | 15 |
| `10_Education` | `Private_University` | 2026-10-31 | **56** | 2,306 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **56** | 182 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **56** | 112 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **56** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **56** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **56** | 40 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **56** | 25 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **42** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **41** | 116 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **31** | 60 |
| `10_Education` | `Kolejo` | 2026-12-13 | **13** | 620 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **9** | 2,898 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-23 | **3** | 470 |
| `09_Recreation` | `Getir` | 2026-12-23 | **3** | 112 |

</details>
