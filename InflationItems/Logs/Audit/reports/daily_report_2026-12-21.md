# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-21` | **Updated At:** `2026-12-22 05:00:31` | **Overall Success:** `262/342` (**76.6%**) | **Total Items Collected:** `1,121,464`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-21) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-21`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.07%** today (`1d`), **+0.20%** this week (`7d`), **+0.81%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.73` (base `2026-11-24=100`) | **Cumulative:** `+0.73%` | **Month-to-Date (`2026-12`):** `+0.66%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-20` | Weekly (7d)<br>`vs 2026-12-14` | Monthly (30d)<br>`vs 2026-11-21` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.07%** | **+0.20%** | **+0.81%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.07% | +0.06% | +0.69% |
| **Simple Average** *(Carli — equal product weight)* | +0.01% | -0.22% | +0.86% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.05% | -0.05% | +0.01% |
| **Rent Only** *(Housing `0411`)* | +0.05% | +2.00% | +1.89% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.07%** | **+0.28%** | N/A |
| **Matched Products** *(same item on both dates)* | 906,080 | 502,227 | 402,959 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 89.1% | 89.1% | 88.2% |
| **Subcategory Coverage** *(COICOP subcategories)* | 364/428 (85.0%) | 364/428 (85.0%) | 357/428 (83.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.7% Up · 🔻 1.5% Down · ➖ 96.9% Same | 🔺 5.4% Up · 🔻 6.4% Down · ➖ 88.2% Same | 🔺 15.9% Up · 🔻 12.6% Down · ➖ 71.5% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **+0.24%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.70%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.64%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **+0.21%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.12%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.60%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 17/21 | **+0.05%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+1.15%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+1.21%**<br><sub>93.9% wt · 8/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 3/32 | **+0.00%**<br><sub>6.1% wt · 3/54 subcats</sub> | **+0.00%**<br><sub>6.1% wt · 3/54 subcats</sub> | **+0.00%**<br><sub>6.1% wt · 3/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.15%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **-0.11%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.05%**<br><sub>100.0% wt · 34/34 subcats</sub> | **-0.88%**<br><sub>97.8% wt · 32/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 42/44 | **-0.03%**<br><sub>100.0% wt · 11/11 subcats</sub> | **-0.22%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.92%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **-0.79%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.92%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.10%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.58%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.02%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.55%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.49%**<br><sub>100.0% wt · 34/35 subcats</sub> | **-1.18%**<br><sub>100.0% wt · 34/35 subcats</sub> | **+0.46%**<br><sub>100.0% wt · 34/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 20 / 24 | 83.3% | 91,269 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 139,775 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 17 / 21 | 81.0% | 70,921 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 3 / 32 | 9.4% | 44,069 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 20 | 5.0% | 52 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,884 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 42 / 44 | 95.5% | 412,179 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 197,982 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,079 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 113,517 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ❌ MISSING | ✅ (8,618) | ✅ (8,618) | ✅ (8,595) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) |
| `Arden` | ❌ MISSING | ✅ (3,571) | ✅ (3,571) | ✅ (3,574) | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) |
| `Basdas` | ❌ MISSING | ✅ (2,690) | ✅ (2,691) | ✅ (2,691) | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) |
| `Baskent` | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ❌ MISSING | ✅ (1,596) | ✅ (1,588) | ✅ (1,579) | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) |
| `Cagri` | ❌ MISSING | ✅ (7,079) | ✅ (7,076) | ✅ (7,083) | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) |
| `CarrefourSA` | ❌ MISSING | ✅ (5,047) | ✅ (5,095) | ✅ (5,070) | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) |
| `Getir` | ✅ (4,203) | ✅ (3,845) | ✅ (6,253) | ✅ (4,206) | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) |
| `Gurmar` | ❌ MISSING | ✅ (3,315) | ✅ (3,394) | ✅ (3,413) | ✅ (3,405) | ✅ (3,433) | ✅ (3,370) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,161) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ❌ MISSING | ✅ (4,919) | ✅ (4,948) | ✅ (4,938) | ✅ (4,893) | ✅ (4,883) | ✅ (4,898) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,006) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ❌ MISSING | ✅ (2,672) | ✅ (2,674) | ✅ (2,665) | ✅ (2,660) | ✅ (2,655) | ✅ (2,647) |
| `Kale` | ❌ MISSING | ✅ (3,307) | ✅ (3,314) | ✅ (3,314) | ✅ (3,310) | ✅ (3,302) | ✅ (3,298) |
| `Kim` | ❌ MISSING | ✅ (2,175) | ✅ (2,190) | ✅ (2,236) | ✅ (2,232) | ✅ (2,221) | ✅ (2,214) |
| `Macrocenter` | ❌ MISSING | ✅ (7,809) | ✅ (7,720) | ✅ (7,558) | ✅ (8,007) | ✅ (8,347) | ✅ (8,103) |
| `Marketzade` | ❌ MISSING | ✅ (2,744) | ✅ (2,744) | ✅ (2,744) | ✅ (2,738) | ✅ (2,738) | ✅ (2,738) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,134) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ❌ MISSING | ✅ (5,273) | ✅ (5,345) | ✅ (5,438) | ✅ (5,394) | ✅ (5,394) | ✅ (5,354) |
| `Pazarama` | ✅ (11,154) | ✅ (11,155) | ✅ (11,155) | ✅ (11,153) | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) |
| `Sariyer` | ❌ MISSING | ✅ (6,260) | ✅ (6,275) | ✅ (6,269) | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) |
| `Tarım Kredi Kooperatif` | ❌ MISSING | ✅ (65) | ✅ (65) | ✅ (65) | ✅ (416) | ✅ (416) | ✅ (389) |
| `sehzade` | ❌ MISSING | ✅ (8,019) | ✅ (8,186) | ✅ (8,182) | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,721) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING |
| `BirGun` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (144) | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `TekelList` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,488) | ✅ (3,510) | ✅ (3,517) | ✅ (3,528) | ✅ (3,529) | ✅ (3,532) | ✅ (3,513) |
| `Avva` | ✅ (1,604) | ✅ (1,604) | ✅ (1,614) | ✅ (1,605) | ✅ (1,593) | ✅ (1,603) | ✅ (1,575) |
| `Bershka/ProductData` | ✅ (5,640) | ✅ (5,649) | ✅ (5,479) | ✅ (5,526) | ✅ (5,311) | ✅ (5,216) | ✅ (5,195) |
| `Civil` | ✅ (10,307) | ✅ (10,281) | ✅ (9,251) | ✅ (9,259) | ✅ (9,248) | ✅ (9,225) | ✅ (9,166) |
| `Colins` | ✅ (5,771) | ✅ (5,743) | ✅ (5,798) | ✅ (5,791) | ✅ (5,784) | ✅ (5,761) | ✅ (5,738) |
| `Defacto` | ✅ (8,609) | ✅ (8,755) | ✅ (8,922) | ✅ (8,771) | ✅ (8,868) | ✅ (8,849) | ✅ (8,630) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,642) | ✅ (16,703) | ✅ (16,707) | ✅ (16,578) | ✅ (16,573) | ✅ (16,582) | ✅ (16,687) |
| `Koton` | ✅ (28,346) | ✅ (28,224) | ✅ (28,237) | ✅ (27,992) | ✅ (28,211) | ✅ (27,825) | ✅ (27,475) |
| `LCWaikiki` | ✅ (18,389) | ✅ (18,340) | ✅ (18,455) | ✅ (18,417) | ✅ (18,540) | ✅ (15,651) | ✅ (18,292) |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,944) | ✅ (4,918) |
| `Lufian` | ✅ (2,591) | ✅ (2,614) | ✅ (2,605) | ✅ (2,576) | ✅ (2,612) | ✅ (2,629) | ✅ (2,602) |
| `Mudo` | ✅ (1,954) | ✅ (2,112) | ✅ (2,161) | ✅ (2,103) | ✅ (2,133) | ✅ (2,130) | ✅ (2,117) |
| `Pazarama` | ✅ (6,590) | ✅ (6,634) | ✅ (6,631) | ✅ (6,648) | ✅ (6,624) | ✅ (6,613) | ✅ (6,633) |
| `PullandBear` | ✅ (2,500) | ✅ (2,534) | ✅ (2,538) | ✅ (2,543) | ✅ (2,541) | ✅ (2,538) | ✅ (2,533) |
| `Stradivarius` | ✅ (4,002) | ✅ (3,980) | ✅ (4,029) | ✅ (4,007) | ✅ (4,026) | ✅ (3,920) | ✅ (3,876) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,256) | ✅ (7,274) | ✅ (7,345) | ✅ (7,307) | ✅ (7,406) | ✅ (7,380) | ✅ (7,354) |
| `Zara` | ✅ (7,286) | ✅ (7,274) | ✅ (7,334) | ✅ (7,352) | ✅ (7,378) | ✅ (7,305) | ✅ (7,220) |
| `adL` | ✅ (2,776) | ✅ (2,791) | ✅ (2,814) | ✅ (2,790) | ✅ (2,907) | ✅ (2,816) | ✅ (2,754) |
| `addax` | ✅ (1,650) | ✅ (1,636) | ✅ (1,640) | ✅ (1,635) | ✅ (1,600) | ✅ (1,600) | ✅ (1,600) |
| `beymenclub` | ✅ (1,842) | ✅ (1,841) | ✅ (1,835) | ✅ (1,839) | ✅ (1,839) | ✅ (1,830) | ✅ (1,823) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (17/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (68) | ❌ MISSING | ✅ (68) |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) |
| `EPDK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (52,980) | ✅ (17,974) | ✅ (70,371) |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) |
| `ISKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) |
| `IZSU` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (84) | ❌ MISSING | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING | ✅ (164) |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (81) | ❌ MISSING | ✅ (81) |
| `Odunal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (3/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,506) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,341) | ✅ (1,340) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ✅ (1,084) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,328) | ✅ (6,692) | ❌ MISSING | ✅ (6,458) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ✅ (1,651) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,317) | ✅ (2,317) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,060) | ✅ (19,061) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,188) | ✅ (5,187) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,006) | ✅ (1,996) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (672) | ✅ (674) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,299) | ✅ (8,297) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (905) | ✅ (905) | ✅ (904) | ✅ (901) | ✅ (900) | ✅ (900) | ✅ (900) |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,447) | ✅ (1,448) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,011) | ✅ (1,023) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,639) | ✅ (4,558) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,209) | ✅ (20,203) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ✅ (1,253) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,630) | ✅ (20,339) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,813) | ✅ (1,830) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,642) | ✅ (3,652) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (488) | ✅ (484) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (520) | ✅ (532) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (311) | ✅ (312) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28,431) | ✅ (29,216) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,409) | ✅ (3,411) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (36,670) | ✅ (36,705) | ✅ (36,700) | ✅ (36,713) | ✅ (36,704) | ✅ (36,681) | ✅ (36,711) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (51) | ✅ (51) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (30) | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) | ✅ (179) | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ❌ MISSING | ❌ MISSING |
| `Lensci` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (793) | ✅ (793) | ❌ MISSING | ❌ MISSING |
| `Poylin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `ido_org` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) |
| `FuelAndTariffs/IETT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `FuelAndTariffs/KGM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `FuelAndTariffs/ZES` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (23,297) | ✅ (23,226) | ✅ (23,218) | ✅ (23,228) | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) |
| `PublicTransportation/Boat` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) |
| `PublicTransportation/Ferry` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (50) | ✅ (43) | ❌ MISSING | ✅ (47) |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (17) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (40) | ✅ (42) | ❌ MISSING | ✅ (34) |
| `PublicTransportation/Minibus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `PublicTransportation/Train` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Services/EnuygunWindyCar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Services/EtasNakliyat` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Services/IKEA` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/IsikSurucu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/TUVTURK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) |
| `Services/YurticiKargo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) |
| `VehiclePrices/Akakce` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (62) |
| `VehiclePrices/Arabam` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (49) | ❌ MISSING | ✅ (43) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (95) | ✅ (95) | ❌ MISSING | ✅ (95) |
| `VehiclePrices/Euromaster` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) |
| `VehiclePrices/Honda` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) |
| `VehiclePrices/Mondial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) |
| `VehiclePrices/Renault` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) |
| `VehiclePrices/Salcano` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) |
| `VehiclePrices/Toyota` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (42/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Apple` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (545) | ❌ MISSING | ✅ (545) |
| `AppleTR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,166) | ❌ MISSING | ✅ (1,165) |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Arcelik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (519) | ❌ MISSING | ✅ (477) |
| `Beko` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (482) | ❌ MISSING | ✅ (466) |
| `Beymen` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,302) | ❌ MISSING | ✅ (12,215) |
| `Casper` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (230) | ❌ MISSING | ✅ (230) |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,671) | ❌ MISSING | ✅ (1,646) |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `GAIN` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ❌ MISSING | ✅ (4,159) |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) |
| `Huawei` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (587) | ❌ MISSING | ✅ (587) |
| `Itopya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,154) | ❌ MISSING | ✅ (2,146) |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ✅ (27) |
| `MUBI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Milleni` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ✅ (7) |
| `MonsterNotebook` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (245) | ❌ MISSING | ✅ (245) |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ✅ (8) |
| `Netflix` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (8,317) | ✅ (8,323) | ✅ (8,325) | ✅ (8,320) | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,289) | ❌ MISSING | ✅ (1,288) |
| `Samsung` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (307) | ❌ MISSING | ✅ (307) |
| `Spotify` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Superonline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (143) | ❌ MISSING | ✅ (143) |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Tabii` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Teknosa` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (370,318) | ❌ MISSING | ✅ (368,805) |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (421) | ❌ MISSING | ✅ (421) |
| `TurkTelekomEmagaza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (118) | ❌ MISSING | ✅ (116) |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) |
| `TurkcellPasaj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (625) | ❌ MISSING | ✅ (578) |
| `Vestel` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ✅ (63) |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (109) | ❌ MISSING | ✅ (109) |
| `VodafoneMagaza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ❌ MISSING | ✅ (2,751) |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (572) | ❌ MISSING | ✅ (578) |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ✅ (27) |
| `Avansas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (500) | ❌ MISSING | ✅ (500) |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,205) | ❌ MISSING | ✅ (1,281) |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (115,100) | ❌ MISSING | ✅ (117,940) |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,112) | ❌ MISSING | ✅ (3,133) |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ❌ MISSING | ✅ (48) |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,681) | ❌ MISSING | ✅ (1,679) |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (283) | ❌ MISSING | ✅ (283) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (62) | ❌ MISSING | ✅ (62) |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (806) | ❌ MISSING | ✅ (773) |
| `IVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (695) | ❌ MISSING | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26) | ❌ MISSING | ✅ (26) |
| `Jolly` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (445) | ❌ MISSING | ✅ (432) |
| `KidZania` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ✅ (8) |
| `MACFit` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) |
| `Nezih` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,170) | ❌ MISSING | ✅ (12,168) |
| `Pazarama` | ✅ (28,582) | ✅ (28,583) | ✅ (28,583) | ✅ (28,598) | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) |
| `Petchef` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (353) | ❌ MISSING | ✅ (353) |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,842) | ❌ MISSING | ✅ (8,766) |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,993) | ❌ MISSING | ✅ (3,026) |
| `SPX` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,585) | ❌ MISSING | ✅ (1,572) |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ✅ (82) |
| `Sportive` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,367) | ❌ MISSING | ✅ (1,358) |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (209) | ❌ MISSING | ✅ (211) |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (10,111) | ❌ MISSING | ✅ (10,113) |
| `VetArt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (21) | ❌ MISSING | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,687) | ❌ MISSING | ✅ (4,687) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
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


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (184) | ✅ (185) | ❌ MISSING | ✅ (166) |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (496) | ✅ (498) | ❌ MISSING | ✅ (499) |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (166) | ✅ (164) | ❌ MISSING | ✅ (163) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (29) | ❌ MISSING | ✅ (29) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (22) | ❌ MISSING | ✅ (22) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (60) | ✅ (61) | ❌ MISSING | ✅ (62) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (498) | ❌ MISSING | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (46) | ❌ MISSING | ✅ (47) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (150) | ✅ (143) | ❌ MISSING | ✅ (141) |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Restaurants/Anzelha` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (26) |
| `Restaurants/Burger King` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (103) | ✅ (103) | ❌ MISSING | ✅ (103) |
| `Restaurants/Domino's` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) |
| `Restaurants/Komagene` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (60) | ✅ (60) | ❌ MISSING | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (19) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) |
| `Restaurants/Publin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ✅ (49) |
| `Restaurants/Starbucks` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (110) | ✅ (105) | ❌ MISSING | ✅ (110) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (89) | ✅ (88) | ❌ MISSING | ✅ (88) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (464) | ✅ (492) | ✅ (497) | ✅ (459) | ✅ (471) | ✅ (479) | ✅ (498) |
| `Cosmetics/BeymenBeauty` | ✅ (19,382) | ✅ (19,382) | ✅ (19,361) | ✅ (19,355) | ✅ (19,190) | ✅ (19,091) | ✅ (18,960) |
| `Cosmetics/Dermoeczanem` | ✅ (11,306) | ✅ (11,305) | ✅ (11,303) | ✅ (11,302) | ✅ (11,300) | ✅ (11,300) | ✅ (11,300) |
| `Cosmetics/Dermomarket` | ✅ (12,317) | ✅ (12,230) | ✅ (12,190) | ✅ (12,282) | ✅ (12,244) | ✅ (12,240) | ✅ (12,138) |
| `Cosmetics/Eveshop` | ✅ (8,343) | ✅ (8,389) | ✅ (8,394) | ✅ (8,402) | ✅ (8,411) | ✅ (8,411) | ✅ (8,411) |
| `Cosmetics/Flormar` | ✅ (357) | ✅ (357) | ✅ (357) | ✅ (369) | ✅ (370) | ✅ (370) | ✅ (370) |
| `Cosmetics/GoldenRose` | ✅ (1,926) | ✅ (1,926) | ✅ (1,924) | ✅ (1,923) | ✅ (1,445) | ✅ (1,445) | ✅ (1,444) |
| `Cosmetics/Gratis` | ✅ (12,475) | ✅ (12,106) | ✅ (12,180) | ✅ (12,250) | ✅ (12,356) | ✅ (12,354) | ✅ (12,353) |
| `Cosmetics/Kozmela` | ✅ (8,157) | ✅ (8,176) | ✅ (8,152) | ✅ (8,180) | ✅ (8,183) | ✅ (8,183) | ✅ (8,183) |
| `Cosmetics/LOccitane` | ✅ (467) | ✅ (468) | ✅ (470) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) |
| `Cosmetics/M&S` | ✅ (88) | ✅ (88) | ✅ (89) | ✅ (89) | ✅ (89) | ✅ (86) | ✅ (85) |
| `Cosmetics/Pazarium` | ✅ (416) | ✅ (412) | ✅ (410) | ✅ (404) | ✅ (402) | ✅ (402) | ✅ (398) |
| `Cosmetics/Rossmann` | ✅ (9,365) | ✅ (9,372) | ✅ (9,365) | ✅ (9,359) | ✅ (9,341) | ✅ (9,587) | ✅ (9,497) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,262) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (74) | ✅ (76) | ✅ (76) | ✅ (68) | ✅ (68) | ✅ (75) | ✅ (70) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,370) | ✅ (15,420) | ✅ (15,429) | ✅ (15,458) | ✅ (15,418) | ✅ (15,444) | ✅ (15,448) |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (170) | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (226) | ✅ (223) | ✅ (210) | ✅ (215) | ✅ (221) | ✅ (219) | ✅ (219) |
| `PersonalEffects/Derimod` | ✅ (534) | ✅ (531) | ✅ (531) | ✅ (539) | ✅ (541) | ✅ (546) | ✅ (541) |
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
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `TKI` | ❌ MISSING |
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

### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `2026-12-20`.


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (76 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `13_Personal_Care` | `Services/Legal` | 2026-10-05 | **78** | 15 |
| `13_Personal_Care` | `Daycare/Daycare` | 2026-10-05 | **78** | 12 |
| `13_Personal_Care` | `Services/Notary` | 2026-10-05 | **78** | 12 |
| `13_Personal_Care` | `Services/AutoExpertise` | 2026-10-05 | **78** | 11 |
| `13_Personal_Care` | `Hairdresser/KuaforlerOdasi` | 2026-10-06 | **77** | 21 |
| `13_Personal_Care` | `Hairdresser/BerberlerOdasi` | 2026-10-06 | **77** | 18 |
| `13_Personal_Care` | `Services/IstanbulBarosu` | 2026-10-06 | **77** | 15 |
| `13_Personal_Care` | `Daycare/KreslerCom` | 2026-10-06 | **77** | 10 |
| `13_Personal_Care` | `Services/Dynobil` | 2026-10-06 | **77** | 10 |
| `13_Personal_Care` | `Services/ValuablePapers` | 2026-10-14 | **69** | 12 |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **60** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **59** | 5,626 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **57** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **57** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **57** | 120 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **56** | 72 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **55** | 59 |
| `03_Clothing` | `DryCenter` | 2026-10-29 | **54** | 22 |
| `03_Clothing` | `Temiz` | 2026-10-29 | **54** | 22 |
| `03_Clothing` | `DryCleanExpress` | 2026-10-29 | **54** | 15 |
| `03_Clothing` | `TerzilerOdasi` | 2026-10-29 | **54** | 15 |
| `10_Education` | `Private_University` | 2026-10-31 | **52** | 2,306 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **52** | 695 |
| `10_Education` | `OkulComTr_Lise` | 2026-10-31 | **52** | 182 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **52** | 155 |
| `10_Education` | `OkulComTr_Ortaokul` | 2026-10-31 | **52** | 112 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **52** | 82 |
| `10_Education` | `OkulComTr_Preschool` | 2026-10-31 | **52** | 73 |
| `10_Education` | `MajorChains_Primary` | 2026-10-31 | **52** | 40 |
| `10_Education` | `Top_Foundation_Universities` | 2026-10-31 | **52** | 40 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **52** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **52** | 26 |
| `10_Education` | `Prestigious_HighSchools` | 2026-10-31 | **52** | 25 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **46** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **44** | 131 |
| `07_Transport` | `PublicTransportation/Train` | 2026-11-09 | **42** | 13 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **39** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **39** | 91 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **38** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **37** | 116 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **31** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **30** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **30** | 18 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **27** | 60 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-11-26 | **24** | 35 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **21** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **20** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **20** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **20** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **20** | 35 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **18** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **18** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **18** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **18** | 13 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-05 | **17** | 56 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **14** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **14** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **14** | 15 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **12** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **12** | 80 |
| `10_Education` | `Kolejo` | 2026-12-13 | **9** | 620 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **8** | 25 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **5** | 2,898 |
| `11_Restaurants` | `Restaurants/Burger King` | 2026-12-17 | **5** | 103 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-18 | **4** | 469 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **4** | 353 |
| `07_Transport` | `FuelAndTariffs/Opet` | 2026-12-18 | **4** | 164 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-18 | **4** | 164 |
| `07_Transport` | `VehiclePrices/Decathlon` | 2026-12-18 | **4** | 95 |
| `01_Food` | `Marketzade` | 2026-12-19 | **3** | 2,738 |
| `09_Recreation` | `Avansas` | 2026-12-19 | **3** | 500 |
| `08_Communication` | `Casper` | 2026-12-19 | **3** | 230 |
| `01_Food` | `Baskent` | 2026-12-19 | **3** | 92 |
| `11_Restaurants` | `Restaurants/Terra Pizza` | 2026-12-19 | **3** | 88 |
| `06_Health` | `Getir` | 2026-12-19 | **3** | 52 |
| `09_Recreation` | `Diyanet` | 2026-12-19 | **3** | 48 |

</details>
