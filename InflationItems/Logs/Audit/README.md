# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-22` | **Updated At:** `2026-12-22 05:01:59` | **Overall Success:** `18/342` (**5.3%**) | **Total Items Collected:** `61,623`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-22) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-22`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.37%** today (`1d`), **+0.64%** this week (`7d`), **+3.37%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.11` (base `2026-11-24=100`) | **Cumulative:** `+1.11%` | **Month-to-Date (`2026-12`):** `+1.04%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-21` | Weekly (7d)<br>`vs 2026-12-15` | Monthly (30d)<br>`vs 2026-11-22` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.37%** | **+0.64%** | **+3.37%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.37% | +0.64% | +3.37% |
| **Simple Average** *(Carli — equal product weight)* | +0.35% | +0.59% | +1.69% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.01% | -0.04% | +0.04% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.37%** | **+0.49%** | N/A |
| **Matched Products** *(same item on both dates)* | 80,650 | 78,283 | 69,008 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 27.7% | 27.7% | 27.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 153/428 (35.7%) | 153/428 (35.7%) | 153/428 (35.7%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.4% Up · 🔻 0.2% Down · ➖ 98.4% Same | 🔺 4.5% Up · 🔻 2.7% Down · ➖ 92.8% Same | 🔺 11.8% Up · 🔻 3.8% Down · ➖ 84.4% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 14/24 | **+0.43%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.76%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.86%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 0/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 0/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.21%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 0/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/44 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.00%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.90%**<br><sub>39.9% wt · 4/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 14 / 24 | 58.3% | 61,595 rows | 🔴 **Critical Missing** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 0 / 32 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 0 / 20 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 0 / 36 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 44 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 0 / 31 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (14/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,618) | ✅ (8,595) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) |
| `Arden` | ✅ (3,571) | ✅ (3,571) | ✅ (3,574) | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) |
| `Basdas` | ✅ (2,690) | ✅ (2,691) | ✅ (2,691) | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) | ❌ MISSING |
| `Baskent` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,596) | ✅ (1,588) | ✅ (1,579) | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) |
| `Cagri` | ✅ (7,079) | ✅ (7,076) | ✅ (7,083) | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) |
| `CarrefourSA` | ✅ (5,047) | ✅ (5,095) | ✅ (5,070) | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) | ❌ MISSING |
| `Getir` | ✅ (3,845) | ✅ (6,253) | ✅ (4,206) | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) | ❌ MISSING |
| `Gurmar` | ✅ (3,315) | ✅ (3,394) | ✅ (3,413) | ✅ (3,405) | ✅ (3,433) | ✅ (3,370) | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ✅ (1,161) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,919) | ✅ (4,948) | ✅ (4,938) | ✅ (4,893) | ✅ (4,883) | ✅ (4,898) | ✅ (4,919) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ✅ (6,006) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,672) | ✅ (2,674) | ✅ (2,665) | ✅ (2,660) | ✅ (2,655) | ✅ (2,647) | ✅ (2,648) |
| `Kale` | ✅ (3,307) | ✅ (3,314) | ✅ (3,314) | ✅ (3,310) | ✅ (3,302) | ✅ (3,298) | ❌ MISSING |
| `Kim` | ✅ (2,175) | ✅ (2,190) | ✅ (2,236) | ✅ (2,232) | ✅ (2,221) | ✅ (2,214) | ✅ (2,241) |
| `Macrocenter` | ✅ (7,809) | ✅ (7,720) | ✅ (7,558) | ✅ (8,007) | ✅ (8,347) | ✅ (8,103) | ✅ (8,232) |
| `Marketzade` | ✅ (2,744) | ✅ (2,744) | ✅ (2,744) | ✅ (2,738) | ✅ (2,738) | ✅ (2,738) | ✅ (2,748) |
| `Migros` | ❌ MISSING | ❌ MISSING | ✅ (8,134) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,273) | ✅ (5,345) | ✅ (5,438) | ✅ (5,394) | ✅ (5,394) | ✅ (5,354) | ✅ (5,374) |
| `Pazarama` | ✅ (11,155) | ✅ (11,155) | ✅ (11,153) | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) | ❌ MISSING |
| `Sariyer` | ✅ (6,260) | ✅ (6,275) | ✅ (6,269) | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) |
| `Tarım Kredi Kooperatif` | ✅ (65) | ✅ (65) | ✅ (65) | ✅ (416) | ✅ (416) | ✅ (389) | ✅ (330) |
| `sehzade` | ✅ (8,019) | ✅ (8,186) | ✅ (8,182) | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ✅ (1,721) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `BirGun` | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (144) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TekelList` | ❌ MISSING | ❌ MISSING | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,510) | ✅ (3,517) | ✅ (3,528) | ✅ (3,529) | ✅ (3,532) | ✅ (3,513) | ❌ MISSING |
| `Avva` | ✅ (1,604) | ✅ (1,614) | ✅ (1,605) | ✅ (1,593) | ✅ (1,603) | ✅ (1,575) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,649) | ✅ (5,479) | ✅ (5,526) | ✅ (5,311) | ✅ (5,216) | ✅ (5,195) | ❌ MISSING |
| `Civil` | ✅ (10,281) | ✅ (9,251) | ✅ (9,259) | ✅ (9,248) | ✅ (9,225) | ✅ (9,166) | ❌ MISSING |
| `Colins` | ✅ (5,743) | ✅ (5,798) | ✅ (5,791) | ✅ (5,784) | ✅ (5,761) | ✅ (5,738) | ❌ MISSING |
| `Defacto` | ✅ (8,755) | ✅ (8,922) | ✅ (8,771) | ✅ (8,868) | ✅ (8,849) | ✅ (8,630) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (16,703) | ✅ (16,707) | ✅ (16,578) | ✅ (16,573) | ✅ (16,582) | ✅ (16,687) | ❌ MISSING |
| `Koton` | ✅ (28,224) | ✅ (28,237) | ✅ (27,992) | ✅ (28,211) | ✅ (27,825) | ✅ (27,475) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,340) | ✅ (18,455) | ✅ (18,417) | ✅ (18,540) | ✅ (15,651) | ✅ (18,292) | ❌ MISSING |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,944) | ✅ (4,918) | ❌ MISSING |
| `Lufian` | ✅ (2,614) | ✅ (2,605) | ✅ (2,576) | ✅ (2,612) | ✅ (2,629) | ✅ (2,602) | ❌ MISSING |
| `Mudo` | ✅ (2,112) | ✅ (2,161) | ✅ (2,103) | ✅ (2,133) | ✅ (2,130) | ✅ (2,117) | ❌ MISSING |
| `Pazarama` | ✅ (6,634) | ✅ (6,631) | ✅ (6,648) | ✅ (6,624) | ✅ (6,613) | ✅ (6,633) | ❌ MISSING |
| `PullandBear` | ✅ (2,534) | ✅ (2,538) | ✅ (2,543) | ✅ (2,541) | ✅ (2,538) | ✅ (2,533) | ❌ MISSING |
| `Stradivarius` | ✅ (3,980) | ✅ (4,029) | ✅ (4,007) | ✅ (4,026) | ✅ (3,920) | ✅ (3,876) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,274) | ✅ (7,345) | ✅ (7,307) | ✅ (7,406) | ✅ (7,380) | ✅ (7,354) | ❌ MISSING |
| `Zara` | ✅ (7,274) | ✅ (7,334) | ✅ (7,352) | ✅ (7,378) | ✅ (7,305) | ✅ (7,220) | ❌ MISSING |
| `adL` | ✅ (2,791) | ✅ (2,814) | ✅ (2,790) | ✅ (2,907) | ✅ (2,816) | ✅ (2,754) | ❌ MISSING |
| `addax` | ✅ (1,636) | ✅ (1,640) | ✅ (1,635) | ✅ (1,600) | ✅ (1,600) | ✅ (1,600) | ❌ MISSING |
| `beymenclub` | ✅ (1,841) | ✅ (1,835) | ✅ (1,839) | ✅ (1,839) | ✅ (1,830) | ✅ (1,823) | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (68) | ❌ MISSING | ✅ (68) | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `EPDK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (52,980) | ✅ (17,974) | ✅ (70,371) | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `ISKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `IZSU` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (84) | ❌ MISSING | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING | ✅ (164) | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (81) | ❌ MISSING | ✅ (81) | ❌ MISSING |
| `Odunal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ✅ (11) | ❌ MISSING |


</details>

<details><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (0/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,506) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ✅ (1,341) | ✅ (1,340) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ❌ MISSING | ✅ (5,328) | ✅ (6,692) | ❌ MISSING | ✅ (6,458) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ✅ (2,317) | ✅ (2,317) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ✅ (19,060) | ✅ (19,061) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ✅ (5,188) | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ✅ (2,006) | ✅ (1,996) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ✅ (672) | ✅ (674) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ✅ (8,299) | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (905) | ✅ (904) | ✅ (901) | ✅ (900) | ✅ (900) | ✅ (900) | ❌ MISSING |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ✅ (1,447) | ✅ (1,448) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ✅ (1,011) | ✅ (1,023) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ✅ (4,639) | ✅ (4,558) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ✅ (20,209) | ✅ (20,203) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ✅ (19,630) | ✅ (20,339) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ✅ (1,813) | ✅ (1,830) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ✅ (3,642) | ✅ (3,652) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ✅ (488) | ✅ (484) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ✅ (520) | ✅ (532) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ✅ (311) | ✅ (312) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ✅ (28,431) | ✅ (29,216) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ✅ (3,409) | ✅ (3,411) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (36,705) | ✅ (36,700) | ✅ (36,713) | ✅ (36,704) | ✅ (36,681) | ✅ (36,711) | ❌ MISSING |


</details>

<details><summary><b>📂 06_Health — 7-Day CSV Matrix (0/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (51) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ✅ (179) | ✅ (179) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Lensci` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ✅ (793) | ✅ (793) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Poylin` | ❌ MISSING | ❌ MISSING | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ido_org` | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 07_Transport — 7-Day CSV Matrix (0/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (23,226) | ✅ (23,218) | ✅ (23,228) | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) | ❌ MISSING |
| `PublicTransportation/Boat` | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ❌ MISSING | ✅ (50) | ✅ (43) | ❌ MISSING | ✅ (47) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ❌ MISSING | ✅ (17) | ✅ (15) | ❌ MISSING | ✅ (15) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ❌ MISSING | ✅ (40) | ✅ (42) | ❌ MISSING | ✅ (34) | ❌ MISSING |
| `PublicTransportation/Minibus` | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Services/EtasNakliyat` | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (62) | ❌ MISSING |
| `VehiclePrices/Arabam` | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (49) | ❌ MISSING | ✅ (43) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ❌ MISSING | ✅ (95) | ✅ (95) | ❌ MISSING | ✅ (95) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) | ❌ MISSING |
| `VehiclePrices/Mondial` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) | ❌ MISSING |
| `VehiclePrices/Renault` | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ❌ MISSING |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Apple` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (545) | ❌ MISSING | ✅ (545) | ❌ MISSING |
| `AppleTR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,166) | ❌ MISSING | ✅ (1,165) | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Arcelik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (519) | ❌ MISSING | ✅ (477) | ❌ MISSING |
| `Beko` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (482) | ❌ MISSING | ✅ (466) | ❌ MISSING |
| `Beymen` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,302) | ❌ MISSING | ✅ (12,215) | ❌ MISSING |
| `Casper` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (230) | ❌ MISSING | ✅ (230) | ❌ MISSING |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,671) | ❌ MISSING | ✅ (1,646) | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `GAIN` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ✅ (4,472) | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ❌ MISSING | ✅ (4,159) | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Huawei` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (587) | ❌ MISSING | ✅ (587) | ❌ MISSING |
| `Itopya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,154) | ❌ MISSING | ✅ (2,146) | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `MUBI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Milleni` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ✅ (7) | ❌ MISSING |
| `MonsterNotebook` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (245) | ❌ MISSING | ✅ (245) | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ✅ (8) | ❌ MISSING |
| `Netflix` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (8,323) | ✅ (8,325) | ✅ (8,320) | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,289) | ❌ MISSING | ✅ (1,288) | ❌ MISSING |
| `Samsung` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (307) | ❌ MISSING | ✅ (307) | ❌ MISSING |
| `Spotify` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Superonline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (143) | ❌ MISSING | ✅ (143) | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Tabii` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Teknosa` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (370,318) | ❌ MISSING | ✅ (368,805) | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (421) | ❌ MISSING | ✅ (421) | ❌ MISSING |
| `TurkTelekomEmagaza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (118) | ❌ MISSING | ✅ (116) | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) | ❌ MISSING |
| `TurkcellPasaj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (625) | ❌ MISSING | ✅ (578) | ❌ MISSING |
| `Vestel` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ✅ (63) | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (109) | ❌ MISSING | ✅ (109) | ❌ MISSING |
| `VodafoneMagaza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ❌ MISSING | ✅ (2,751) | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (572) | ❌ MISSING | ✅ (578) | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ✅ (5) | ❌ MISSING |


</details>

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Avansas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (500) | ❌ MISSING | ✅ (500) | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,205) | ❌ MISSING | ✅ (1,281) | ❌ MISSING |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (115,100) | ❌ MISSING | ✅ (117,940) | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,112) | ❌ MISSING | ✅ (3,133) | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ❌ MISSING | ✅ (48) | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,681) | ❌ MISSING | ✅ (1,679) | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (283) | ❌ MISSING | ✅ (283) | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (62) | ❌ MISSING | ✅ (62) | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (806) | ❌ MISSING | ✅ (773) | ❌ MISSING |
| `IVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (695) | ❌ MISSING | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26) | ❌ MISSING | ✅ (26) | ❌ MISSING |
| `Jolly` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (445) | ❌ MISSING | ✅ (432) | ❌ MISSING |
| `KidZania` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING | ✅ (6) | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ✅ (8) | ❌ MISSING |
| `MACFit` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `Nezih` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,170) | ❌ MISSING | ✅ (12,168) | ❌ MISSING |
| `Pazarama` | ✅ (28,583) | ✅ (28,583) | ✅ (28,598) | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) | ❌ MISSING |
| `Petchef` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (353) | ❌ MISSING | ✅ (353) | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,842) | ❌ MISSING | ✅ (8,766) | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,993) | ❌ MISSING | ✅ (3,026) | ❌ MISSING |
| `SPX` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,585) | ❌ MISSING | ✅ (1,572) | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ✅ (82) | ❌ MISSING |
| `Sportive` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,367) | ❌ MISSING | ✅ (1,358) | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (209) | ❌ MISSING | ✅ (211) | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (10,111) | ❌ MISSING | ✅ (10,113) | ❌ MISSING |
| `VetArt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (21) | ❌ MISSING | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,687) | ❌ MISSING | ✅ (4,687) | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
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

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ❌ MISSING | ✅ (184) | ✅ (185) | ❌ MISSING | ✅ (166) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ❌ MISSING | ✅ (496) | ✅ (498) | ❌ MISSING | ✅ (499) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ❌ MISSING | ✅ (166) | ✅ (164) | ❌ MISSING | ✅ (163) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (29) | ❌ MISSING | ✅ (29) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (22) | ❌ MISSING | ✅ (22) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ❌ MISSING | ✅ (60) | ✅ (61) | ❌ MISSING | ✅ (62) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (498) | ❌ MISSING | ✅ (498) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (46) | ❌ MISSING | ✅ (47) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ❌ MISSING | ✅ (150) | ✅ (143) | ❌ MISSING | ✅ (141) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (26) | ❌ MISSING |
| `Restaurants/Burger King` | ❌ MISSING | ❌ MISSING | ✅ (103) | ✅ (103) | ❌ MISSING | ✅ (103) | ❌ MISSING |
| `Restaurants/Domino's` | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ❌ MISSING | ❌ MISSING | ✅ (60) | ✅ (60) | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (19) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ✅ (49) | ❌ MISSING |
| `Restaurants/Starbucks` | ❌ MISSING | ❌ MISSING | ✅ (110) | ✅ (105) | ❌ MISSING | ✅ (110) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ❌ MISSING | ❌ MISSING | ✅ (89) | ✅ (88) | ❌ MISSING | ✅ (88) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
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


| Scraper / Source | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (492) | ✅ (497) | ✅ (459) | ✅ (471) | ✅ (479) | ✅ (498) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,382) | ✅ (19,361) | ✅ (19,355) | ✅ (19,190) | ✅ (19,091) | ✅ (18,960) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,305) | ✅ (11,303) | ✅ (11,302) | ✅ (11,300) | ✅ (11,300) | ✅ (11,300) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,230) | ✅ (12,190) | ✅ (12,282) | ✅ (12,244) | ✅ (12,240) | ✅ (12,138) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,389) | ✅ (8,394) | ✅ (8,402) | ✅ (8,411) | ✅ (8,411) | ✅ (8,411) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (357) | ✅ (357) | ✅ (369) | ✅ (370) | ✅ (370) | ✅ (370) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,926) | ✅ (1,924) | ✅ (1,923) | ✅ (1,445) | ✅ (1,445) | ✅ (1,444) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,106) | ✅ (12,180) | ✅ (12,250) | ✅ (12,356) | ✅ (12,354) | ✅ (12,353) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,176) | ✅ (8,152) | ✅ (8,180) | ✅ (8,183) | ✅ (8,183) | ✅ (8,183) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (468) | ✅ (470) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (88) | ✅ (89) | ✅ (89) | ✅ (89) | ✅ (86) | ✅ (85) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (412) | ✅ (410) | ✅ (404) | ✅ (402) | ✅ (402) | ✅ (398) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,372) | ✅ (9,365) | ✅ (9,359) | ✅ (9,341) | ✅ (9,587) | ✅ (9,497) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (76) | ✅ (76) | ✅ (68) | ✅ (68) | ✅ (75) | ✅ (70) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,420) | ✅ (15,429) | ✅ (15,458) | ✅ (15,418) | ✅ (15,444) | ✅ (15,448) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (223) | ✅ (210) | ✅ (215) | ✅ (221) | ✅ (219) | ✅ (219) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (531) | ✅ (531) | ✅ (539) | ✅ (541) | ✅ (546) | ✅ (541) | ❌ MISSING |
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
| `01_Food` | `Basdas` | ❌ MISSING |
| `01_Food` | `CarrefourSA` | ❌ MISSING |
| `01_Food` | `Getir` | ❌ MISSING |
| `01_Food` | `Gurmar` | ❌ MISSING |
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Kale` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
| `01_Food` | `Pazarama` | ❌ MISSING |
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
| `05_Furnishings` | `Getir` | ❌ MISSING |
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
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `AduHastanesi` | ❌ MISSING |
| `06_Health` | `AntalyaDisKlinik` | ❌ MISSING |
| `06_Health` | `Armut` | ❌ MISSING |
| `06_Health` | `Baymedikal` | ❌ MISSING |
| `06_Health` | `Fizyoterapistimiz` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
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
| `07_Transport` | `Pazarama` | ❌ MISSING |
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
| `08_Communication` | `Pazarama` | ❌ MISSING |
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
| `09_Recreation` | `Getir` | ❌ MISSING |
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
| `09_Recreation` | `Pazarama` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-21)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Tarım Kredi Kooperatif` | 389 | 330 | -59 | **-15.2%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (1 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `01_Food` | `Baskent` | 2026-12-19 | **4** | 92 |

</details>
