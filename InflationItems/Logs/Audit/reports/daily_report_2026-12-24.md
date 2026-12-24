# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-24` | **Updated At:** `2026-12-25 02:56:22` | **Overall Success:** `325/342` (**95.0%**) | **Total Items Collected:** `1,300,156`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-24) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-24`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.18%** today (`1d`), **+0.58%** this week (`7d`), **+1.62%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.35` (base `2026-11-24=100`) | **Cumulative:** `+1.35%` | **Month-to-Date (`2026-12`):** `+1.28%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-23` | Weekly (7d)<br>`vs 2026-12-17` | Monthly (30d)<br>`vs 2026-11-24` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.18%** | **+0.58%** | **+1.62%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.12% | +0.12% | +0.99% |
| **Simple Average** *(Carli — equal product weight)* | +0.05% | +0.16% | +0.99% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.19% | +0.08% | +0.23% |
| **Rent Only** *(Housing `0411`)* | +0.93% | +6.78% | +9.95% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.18%** | **+0.46%** | **+1.35%** |
| **Matched Products** *(same item on both dates)* | 1,013,491 | 654,381 | 544,635 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 99.7% | 99.7% | 98.8% |
| **Subcategory Coverage** *(COICOP subcategories)* | 422/428 (98.6%) | 422/428 (98.6%) | 415/428 (97.0%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 6.5% Up · 🔻 1.9% Down · ➖ 91.6% Same | 🔺 5.8% Up · 🔻 4.4% Down · ➖ 89.8% Same | 🔺 17.0% Up · 🔻 11.3% Down · ➖ 71.7% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 19/24 | **+0.17%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.53%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.02%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.19%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.91%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+2.04%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.35%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.51%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.42%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 17/21 | **+0.58%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+4.00%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+6.12%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 32/32 | **+0.09%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.52%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.65%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.23%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **+0.27%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.06%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.39%**<br><sub>97.8% wt · 32/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 42/44 | **+0.03%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.20%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.12%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **+0.52%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.69%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.05%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.14%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.18%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.62%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **+0.09%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-0.75%**<br><sub>100.0% wt · 34/35 subcats</sub> | **+0.32%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 19 / 24 | 79.2% | 87,941 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,082 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 146,822 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 17 / 21 | 81.0% | 35,524 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 32 / 32 | 100.0% | 222,194 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 23,992 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,614 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 42 / 44 | 95.5% | 413,830 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 200,423 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,084 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 113,913 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (19/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,595) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) |
| `Arden` | ✅ (3,574) | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) |
| `Basdas` | ✅ (2,691) | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) |
| `Baskent` | ✅ (91) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,579) | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) |
| `Cagri` | ✅ (7,083) | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) |
| `CarrefourSA` | ✅ (5,070) | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (4,206) | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) |
| `Gurmar` | ✅ (3,413) | ✅ (3,405) | ✅ (3,433) | ✅ (3,370) | ✅ (3,342) | ✅ (3,342) | ✅ (3,429) |
| `Hakmar` | ✅ (1,161) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,938) | ✅ (4,893) | ✅ (4,883) | ✅ (4,898) | ✅ (4,919) | ✅ (4,968) | ✅ (4,968) |
| `HappyCenter` | ✅ (6,006) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,665) | ✅ (2,660) | ✅ (2,655) | ✅ (2,647) | ✅ (2,648) | ✅ (2,631) | ✅ (2,625) |
| `Kale` | ✅ (3,314) | ✅ (3,310) | ✅ (3,302) | ✅ (3,298) | ✅ (3,300) | ✅ (3,298) | ✅ (3,304) |
| `Kim` | ✅ (2,236) | ✅ (2,232) | ✅ (2,221) | ✅ (2,214) | ✅ (2,241) | ✅ (2,237) | ✅ (2,242) |
| `Macrocenter` | ✅ (7,558) | ✅ (8,007) | ✅ (8,347) | ✅ (8,103) | ✅ (8,232) | ✅ (8,049) | ✅ (7,787) |
| `Marketzade` | ✅ (2,744) | ✅ (2,738) | ✅ (2,738) | ✅ (2,738) | ✅ (2,748) | ✅ (2,748) | ✅ (2,732) |
| `Migros` | ✅ (8,134) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,438) | ✅ (5,394) | ✅ (5,394) | ✅ (5,354) | ✅ (5,374) | ✅ (5,347) | ✅ (5,257) |
| `Pazarama` | ✅ (11,153) | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) |
| `Sariyer` | ✅ (6,269) | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) |
| `Tarım Kredi Kooperatif` | ✅ (65) | ✅ (416) | ✅ (416) | ✅ (389) | ✅ (330) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,182) | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) |
| `sok_market` | ✅ (1,721) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) |
| `IyiSarap` | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (659) | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) |
| `KarekodSigara` | ✅ (144) | ✅ (144) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (144) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (857) | ✅ (873) |
| `WOWTURKEY` | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,528) | ✅ (3,529) | ✅ (3,532) | ✅ (3,513) | ✅ (3,508) | ✅ (3,500) | ✅ (3,546) |
| `Avva` | ✅ (1,605) | ✅ (1,593) | ✅ (1,603) | ✅ (1,575) | ✅ (1,556) | ✅ (1,577) | ✅ (1,561) |
| `Bershka/ProductData` | ✅ (5,526) | ✅ (5,311) | ✅ (5,216) | ✅ (5,195) | ✅ (5,169) | ✅ (5,175) | ✅ (5,109) |
| `Civil` | ✅ (9,259) | ✅ (9,248) | ✅ (9,225) | ✅ (9,166) | ✅ (9,159) | ✅ (9,113) | ✅ (9,127) |
| `Colins` | ✅ (5,791) | ✅ (5,784) | ✅ (5,761) | ✅ (5,738) | ✅ (5,735) | ✅ (5,767) | ✅ (5,764) |
| `Defacto` | ✅ (8,771) | ✅ (8,868) | ✅ (8,849) | ✅ (8,630) | ✅ (9,516) | ✅ (9,260) | ✅ (9,200) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (16,578) | ✅ (16,573) | ✅ (16,582) | ✅ (16,687) | ✅ (16,769) | ✅ (16,506) | ✅ (16,569) |
| `Koton` | ✅ (27,992) | ✅ (28,211) | ✅ (27,825) | ✅ (27,475) | ✅ (26,036) | ✅ (28,466) | ✅ (33,105) |
| `LCWaikiki` | ✅ (18,417) | ✅ (18,540) | ✅ (15,651) | ✅ (18,292) | ✅ (18,359) | ✅ (18,557) | ✅ (19,059) |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,944) | ✅ (4,918) | ✅ (4,899) | ✅ (4,862) | ✅ (4,845) |
| `Lufian` | ✅ (2,576) | ✅ (2,612) | ✅ (2,629) | ✅ (2,602) | ✅ (2,604) | ✅ (2,599) | ✅ (2,643) |
| `Mudo` | ✅ (2,103) | ✅ (2,133) | ✅ (2,130) | ✅ (2,117) | ✅ (2,037) | ✅ (2,089) | ✅ (2,115) |
| `Pazarama` | ✅ (6,648) | ✅ (6,624) | ✅ (6,613) | ✅ (6,633) | ✅ (6,642) | ✅ (6,638) | ✅ (6,616) |
| `PullandBear` | ✅ (2,543) | ✅ (2,541) | ✅ (2,538) | ✅ (2,533) | ✅ (2,543) | ✅ (2,557) | ✅ (2,674) |
| `Stradivarius` | ✅ (4,007) | ✅ (4,026) | ✅ (3,920) | ✅ (3,876) | ✅ (4,008) | ✅ (4,000) | ✅ (3,987) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,307) | ✅ (7,406) | ✅ (7,380) | ✅ (7,354) | ✅ (7,375) | ✅ (7,358) | ✅ (7,405) |
| `Zara` | ✅ (7,352) | ✅ (7,378) | ✅ (7,305) | ✅ (7,220) | ✅ (7,266) | ✅ (7,274) | ✅ (7,286) |
| `adL` | ✅ (2,790) | ✅ (2,907) | ✅ (2,816) | ✅ (2,754) | ✅ (2,803) | ✅ (2,802) | ✅ (2,739) |
| `addax` | ✅ (1,635) | ✅ (1,600) | ✅ (1,600) | ✅ (1,600) | ✅ (1,577) | ✅ (1,571) | ✅ (1,582) |
| `beymenclub` | ✅ (1,839) | ✅ (1,839) | ✅ (1,830) | ✅ (1,823) | ✅ (1,816) | ✅ (1,809) | ✅ (1,816) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (17/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ✅ (68) | ❌ MISSING | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) |
| `Aygaz` | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) |
| `EPDK` | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ✅ (52,980) | ✅ (17,974) | ❌ MISSING | ✅ (70,332) | ✅ (52,834) | ✅ (34,962) |
| `IGDAS` | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) |
| `ISKI` | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `IZSU` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Milangaz` | ❌ MISSING | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) |
| `Mogaz` | ❌ MISSING | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (80) |
| `Odunal` | ❌ MISSING | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) |
| `Tetik` | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (32/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,537) | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ✅ (31,506) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,272) |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,341) | ✅ (1,340) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,314) | ✅ (1,322) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,084) | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ✅ (1,084) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (249) | ✅ (249) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (251) | ✅ (250) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (5,328) | ✅ (6,692) | ❌ MISSING | ❌ MISSING | ✅ (6,654) | ✅ (6,677) | ✅ (6,303) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,651) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ✅ (1,659) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,317) | ✅ (2,317) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,321) | ✅ (2,322) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,060) | ✅ (19,061) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,057) | ✅ (19,061) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,188) | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,187) | ✅ (5,188) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (2,006) | ✅ (1,996) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,003) | ✅ (2,015) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,489) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (672) | ✅ (674) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (169) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,299) | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,297) | ✅ (8,302) |
| `Getir` | ✅ (901) | ✅ (900) | ✅ (900) | ✅ (900) | ✅ (902) | ✅ (903) | ✅ (903) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,447) | ✅ (1,448) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) |
| `HomeGoods/Chakra` | ✅ (1,011) | ✅ (1,023) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,001) | ✅ (1,126) |
| `HomeGoods/EnglishHome` | ✅ (4,639) | ✅ (4,558) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,473) | ✅ (4,469) |
| `HomeGoods/Ikea` | ✅ (20,209) | ✅ (20,203) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,149) | ✅ (20,288) |
| `HomeGoods/Istikbal` | ✅ (1,253) | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ✅ (1,265) |
| `HomeGoods/Karaca` | ✅ (19,630) | ✅ (20,339) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,467) | ✅ (20,351) |
| `HomeGoods/LCW Home` | ✅ (1,813) | ✅ (1,830) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,584) | ✅ (1,504) |
| `HomeGoods/MadameCoco` | ✅ (3,642) | ✅ (3,652) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,721) | ✅ (3,665) |
| `HomeGoods/MediaMarkt` | ✅ (488) | ✅ (484) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (472) | ✅ (483) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (520) | ✅ (532) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (521) | ✅ (522) |
| `HomeGoods/Vestel` | ✅ (311) | ✅ (312) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) |
| `HomeGoods/Vivense` | ✅ (28,431) | ✅ (29,216) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26,814) | ✅ (33,126) |
| `HomeGoods/jysk` | ✅ (3,409) | ✅ (3,411) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,396) | ✅ (3,392) |
| `Pazarama` | ✅ (36,713) | ✅ (36,704) | ✅ (36,681) | ✅ (36,711) | ✅ (35,945) | ✅ (35,975) | ✅ (35,955) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (557) | ✅ (557) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ✅ (31) | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,761) | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) |
| `LensMarket` | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) |
| `LensOptik` | ✅ (179) | ✅ (179) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) | ✅ (179) |
| `LensOptikal` | ✅ (105) | ✅ (105) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) |
| `Lensci` | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) |
| `Medikalcim` | ✅ (793) | ✅ (793) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (746) |
| `Poylin` | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,228) | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (50) | ✅ (43) | ❌ MISSING | ❌ MISSING | ✅ (39) | ✅ (48) | ✅ (44) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (17) | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (40) | ✅ (42) | ❌ MISSING | ❌ MISSING | ✅ (34) | ✅ (36) | ✅ (36) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (12) |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (2) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ✅ (48) | ✅ (49) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (48) | ✅ (43) |
| `VehiclePrices/Decathlon` | ✅ (95) | ✅ (95) | ❌ MISSING | ❌ MISSING | ✅ (94) | ✅ (93) | ✅ (94) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (19) | ✅ (19) |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (42/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) |
| `Apple` | ❌ MISSING | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) |
| `AppleTR` | ❌ MISSING | ✅ (1,166) | ❌ MISSING | ❌ MISSING | ✅ (1,165) | ✅ (1,166) | ✅ (1,167) |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) |
| `Arcelik` | ❌ MISSING | ✅ (519) | ❌ MISSING | ❌ MISSING | ✅ (468) | ✅ (441) | ✅ (456) |
| `Beko` | ❌ MISSING | ✅ (482) | ❌ MISSING | ❌ MISSING | ✅ (476) | ✅ (469) | ✅ (419) |
| `Beymen` | ❌ MISSING | ✅ (12,302) | ❌ MISSING | ❌ MISSING | ✅ (12,278) | ✅ (12,281) | ✅ (12,312) |
| `Casper` | ❌ MISSING | ✅ (230) | ❌ MISSING | ❌ MISSING | ✅ (237) | ✅ (220) | ✅ (205) |
| `DR` | ❌ MISSING | ✅ (1,671) | ❌ MISSING | ❌ MISSING | ✅ (1,645) | ✅ (1,664) | ✅ (1,685) |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `GAIN` | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ✅ (4,159) | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) |
| `HBOMax` | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) |
| `Huawei` | ❌ MISSING | ✅ (587) | ❌ MISSING | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) |
| `Itopya` | ❌ MISSING | ✅ (2,154) | ❌ MISSING | ❌ MISSING | ✅ (2,118) | ✅ (2,218) | ✅ (2,277) |
| `Kablonet` | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) |
| `MUBI` | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Milleni` | ❌ MISSING | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) |
| `MonsterNotebook` | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) | ✅ (245) |
| `NetGSM` | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) |
| `Netflix` | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,320) | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,289) | ❌ MISSING | ❌ MISSING | ✅ (1,288) | ✅ (1,312) | ✅ (1,323) |
| `Samsung` | ❌ MISSING | ✅ (307) | ❌ MISSING | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) |
| `Spotify` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `Superonline` | ❌ MISSING | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (143) | ✅ (141) |
| `TVPlus` | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Tabii` | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) |
| `Teknosa` | ❌ MISSING | ✅ (370,318) | ❌ MISSING | ❌ MISSING | ✅ (368,889) | ✅ (369,873) | ✅ (370,138) |
| `Tivibu` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ✅ (421) | ❌ MISSING | ❌ MISSING | ✅ (421) | ✅ (421) | ✅ (417) |
| `TurkTelekomEmagaza` | ❌ MISSING | ✅ (118) | ❌ MISSING | ❌ MISSING | ✅ (124) | ✅ (129) | ✅ (133) |
| `Turkcell` | ❌ MISSING | ✅ (221) | ❌ MISSING | ❌ MISSING | ✅ (221) | ✅ (221) | ✅ (221) |
| `TurkcellPasaj` | ❌ MISSING | ✅ (625) | ❌ MISSING | ❌ MISSING | ✅ (686) | ✅ (766) | ✅ (833) |
| `Vestel` | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) |
| `Vodafone` | ❌ MISSING | ✅ (109) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) |
| `VodafoneMagaza` | ❌ MISSING | ✅ (2,751) | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ✅ (2,125) | ✅ (2,764) |
| `Xiaomi` | ❌ MISSING | ✅ (572) | ❌ MISSING | ❌ MISSING | ✅ (574) | ✅ (572) | ✅ (574) |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ✅ (27) |
| `Avansas` | ❌ MISSING | ✅ (500) | ❌ MISSING | ❌ MISSING | ✅ (500) | ✅ (499) | ✅ (499) |
| `Biletinial` | ❌ MISSING | ✅ (1,205) | ❌ MISSING | ❌ MISSING | ✅ (1,211) | ✅ (2,078) | ✅ (1,470) |
| `DR` | ❌ MISSING | ✅ (115,100) | ❌ MISSING | ❌ MISSING | ✅ (120,352) | ✅ (109,152) | ✅ (120,303) |
| `Decathlon` | ❌ MISSING | ✅ (3,112) | ❌ MISSING | ❌ MISSING | ✅ (3,158) | ✅ (3,159) | ✅ (3,168) |
| `Diyanet` | ❌ MISSING | ✅ (48) | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) |
| `DugunBuketi` | ❌ MISSING | ✅ (1,681) | ❌ MISSING | ❌ MISSING | ✅ (1,729) | ✅ (1,710) | ✅ (1,700) |
| `DugunCom` | ❌ MISSING | ✅ (283) | ❌ MISSING | ❌ MISSING | ✅ (282) | ✅ (292) | ✅ (289) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ❌ MISSING | ✅ (62) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (66) | ✅ (72) |
| `HisarTurizm` | ❌ MISSING | ✅ (806) | ❌ MISSING | ❌ MISSING | ✅ (773) | ✅ (771) | ✅ (738) |
| `IVHO` | ❌ MISSING | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) |
| `Jolly` | ❌ MISSING | ✅ (445) | ❌ MISSING | ❌ MISSING | ✅ (431) | ✅ (427) | ✅ (456) |
| `KidZania` | ❌ MISSING | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) |
| `Korayspor` | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) |
| `MACFit` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) |
| `Nezih` | ❌ MISSING | ✅ (12,170) | ❌ MISSING | ❌ MISSING | ✅ (12,136) | ✅ (12,125) | ✅ (12,131) |
| `Pazarama` | ✅ (28,598) | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) |
| `Petchef` | ❌ MISSING | ✅ (353) | ❌ MISSING | ❌ MISSING | ✅ (353) | ✅ (353) | ✅ (353) |
| `Petlebi` | ❌ MISSING | ✅ (8,842) | ❌ MISSING | ❌ MISSING | ✅ (8,705) | ✅ (8,721) | ✅ (8,730) |
| `Petzzshop` | ❌ MISSING | ✅ (2,993) | ❌ MISSING | ❌ MISSING | ✅ (3,007) | ✅ (3,003) | ✅ (2,991) |
| `SPX` | ❌ MISSING | ✅ (1,585) | ❌ MISSING | ❌ MISSING | ✅ (1,569) | ✅ (1,607) | ✅ (1,636) |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) |
| `Sportive` | ❌ MISSING | ✅ (1,367) | ❌ MISSING | ❌ MISSING | ✅ (1,357) | ✅ (1,343) | ✅ (1,339) |
| `TemizMama` | ❌ MISSING | ✅ (209) | ❌ MISSING | ❌ MISSING | ✅ (210) | ✅ (218) | ✅ (218) |
| `ToyzzShop` | ❌ MISSING | ✅ (10,111) | ❌ MISSING | ❌ MISSING | ✅ (10,115) | ✅ (10,116) | ✅ (10,121) |
| `VetArt` | ❌ MISSING | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,687) | ❌ MISSING | ❌ MISSING | ✅ (4,705) | ✅ (4,712) | ✅ (4,712) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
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


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (184) | ✅ (185) | ❌ MISSING | ❌ MISSING | ✅ (181) | ✅ (180) | ✅ (184) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (496) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (166) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (157) | ✅ (146) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (28) | ✅ (29) | ❌ MISSING | ❌ MISSING | ✅ (29) | ✅ (29) | ✅ (29) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (23) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (21) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (60) | ✅ (61) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (63) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (499) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (498) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (497) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (46) | ❌ MISSING | ❌ MISSING | ✅ (47) | ✅ (47) | ✅ (46) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (150) | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (139) | ✅ (142) | ✅ (143) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) |
| `Restaurants/Burger King` | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ✅ (102) | ✅ (103) | ✅ (103) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ✅ (60) | ✅ (60) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (61) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (20) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (53) | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ✅ (58) |
| `Restaurants/Starbucks` | ✅ (110) | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (103) | ✅ (105) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (89) | ✅ (88) | ❌ MISSING | ❌ MISSING | ✅ (87) | ✅ (87) | ✅ (87) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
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


| Scraper / Source | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (459) | ✅ (471) | ✅ (479) | ✅ (498) | ✅ (489) | ✅ (505) | ✅ (496) |
| `Cosmetics/BeymenBeauty` | ✅ (19,355) | ✅ (19,190) | ✅ (19,091) | ✅ (18,960) | ✅ (18,983) | ✅ (19,024) | ✅ (18,945) |
| `Cosmetics/Dermoeczanem` | ✅ (11,302) | ✅ (11,300) | ✅ (11,300) | ✅ (11,300) | ✅ (11,303) | ✅ (11,305) | ✅ (11,306) |
| `Cosmetics/Dermomarket` | ✅ (12,282) | ✅ (12,244) | ✅ (12,240) | ✅ (12,138) | ✅ (12,213) | ✅ (12,292) | ✅ (12,300) |
| `Cosmetics/Eveshop` | ✅ (8,402) | ✅ (8,411) | ✅ (8,411) | ✅ (8,411) | ✅ (8,452) | ✅ (8,452) | ✅ (8,452) |
| `Cosmetics/Flormar` | ✅ (369) | ✅ (370) | ✅ (370) | ✅ (370) | ✅ (371) | ✅ (371) | ✅ (371) |
| `Cosmetics/GoldenRose` | ✅ (1,923) | ✅ (1,445) | ✅ (1,445) | ✅ (1,444) | ✅ (1,447) | ✅ (1,445) | ✅ (1,444) |
| `Cosmetics/Gratis` | ✅ (12,250) | ✅ (12,356) | ✅ (12,354) | ✅ (12,353) | ✅ (12,186) | ✅ (12,909) | ✅ (12,998) |
| `Cosmetics/Kozmela` | ✅ (8,180) | ✅ (8,183) | ✅ (8,183) | ✅ (8,183) | ✅ (8,097) | ✅ (7,925) | ✅ (7,925) |
| `Cosmetics/LOccitane` | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (470) | ✅ (470) |
| `Cosmetics/M&S` | ✅ (89) | ✅ (89) | ✅ (86) | ✅ (85) | ✅ (82) | ✅ (88) | ✅ (83) |
| `Cosmetics/Pazarium` | ✅ (404) | ✅ (402) | ✅ (402) | ✅ (398) | ✅ (400) | ✅ (394) | ✅ (394) |
| `Cosmetics/Rossmann` | ✅ (9,359) | ✅ (9,341) | ✅ (9,587) | ✅ (9,497) | ✅ (7,157) | ✅ (9,435) | ✅ (9,496) |
| `Cosmetics/Watsons` | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,185) | ✅ (8,185) | ✅ (8,189) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,271) | ✅ (1,276) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (68) | ✅ (68) | ✅ (75) | ✅ (70) | ✅ (70) | ✅ (66) | ✅ (67) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,458) | ✅ (15,418) | ✅ (15,444) | ✅ (15,448) | ✅ (15,446) | ✅ (15,382) | ✅ (15,334) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (215) | ✅ (221) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (216) |
| `PersonalEffects/Derimod` | ✅ (539) | ✅ (541) | ✅ (546) | ✅ (541) | ✅ (538) | ✅ (569) | ✅ (548) |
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
| `01_Food` | `CarrefourSA` | ❌ MISSING |
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `sok_market` | ❌ MISSING |
| `04_Housing` | `ASKI` | ❌ MISSING |
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-23)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `04_Housing` | `Hepsiemlak` | 52,834 | 34,962 | -17,872 | **-33.8%** | ⚠️ Partial Loss |
| `09_Recreation` | `Biletinial` | 2,078 | 1,470 | -608 | **-29.3%** | ⚠️ Partial Loss |
| `08_Communication` | `Beko` | 469 | 419 | -50 | **-10.7%** | ⚠️ Partial Loss |
| `07_Transport` | `VehiclePrices/Arabam` | 48 | 43 | -5 | **-10.4%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (94 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **81** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **81** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **81** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **81** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **80** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **80** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **80** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **80** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **80** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **72** | 12 |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **63** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **62** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **61** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **61** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **60** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **60** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **60** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **59** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **59** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **59** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **59** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **59** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **59** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **58** | 59 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **57** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **57** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **57** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **57** | 15 |
| `10_Education` | `Private_University` | 2026-10-31 | **55** | 2,306 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **55** | 695 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **55** | 182 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **55** | 155 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **55** | 112 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **55** | 82 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **55** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **55** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **55** | 40 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **55** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **55** | 26 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **55** | 25 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **55** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **54** | 322 |
| `02_Alcohol_Tobacco` | `MilliGazete` | 2026-11-01 | **54** | 104 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **54** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **49** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **47** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **47** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **44** | 44 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **42** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **42** | 91 |
| `06_Health` | `Selcukecza` | 2026-11-14 | **41** | 5,679 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **41** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **40** | 116 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **35** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **34** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **33** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **33** | 18 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **30** | 60 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **29** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **27** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **24** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **23** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **23** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **23** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **23** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **22** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **21** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **21** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **21** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **21** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **17** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **17** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **17** | 15 |
| `06_Health` | `LensMarket` | 2026-12-10 | **15** | 135 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **15** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **15** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **15** | 80 |
| `10_Education` | `Kolejo` | 2026-12-13 | **12** | 620 |
| `06_Health` | `Lensci` | 2026-12-13 | **12** | 63 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **11** | 25 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **10** | 7,761 |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | 2026-12-15 | **10** | 132 |
| `06_Health` | `Armut` | 2026-12-15 | **10** | 16 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **8** | 2,898 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **7** | 353 |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | 2026-12-18 | **7** | 56 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-19 | **6** | 144 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **6** | 56 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-20 | **5** | 301 |
| `05_Furnishings` | `HomeGoods/Armut` | 2026-12-20 | **5** | 15 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **4** | 26 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/HanCivata` | 2026-12-22 | **3** | 1,084 |
| `01_Food` | `Tarım Kredi Kooperatif` | 2026-12-22 | **3** | 330 |
| `11_Restaurants` | `Restaurants/Terra Pizza` | 2026-12-22 | **3** | 87 |

</details>
