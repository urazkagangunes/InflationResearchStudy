# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-23` | **Updated At:** `2026-12-24 02:59:11` | **Overall Success:** `234/342` (**68.4%**) | **Total Items Collected:** `890,240`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-23) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-23`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.36%** today (`1d`), **+0.44%** this week (`7d`), **+1.75%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.25` (base `2026-11-24=100`) | **Cumulative:** `+1.25%` | **Month-to-Date (`2026-12`):** `+1.18%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-22` | Weekly (7d)<br>`vs 2026-12-16` | Monthly (30d)<br>`vs 2026-11-23` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.36%** | **+0.44%** | **+1.75%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.08% | +0.18% | +1.47% |
| **Simple Average** *(Carli — equal product weight)* | +0.13% | -0.01% | +1.35% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.14% | +0.26% | +0.84% |
| **Rent Only** *(Housing `0411`)* | +3.54% | +3.26% | +4.02% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.36%** | **+0.45%** | N/A |
| **Matched Products** *(same item on both dates)* | 778,288 | 393,959 | 347,758 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 85.2% | 85.2% | 84.4% |
| **Subcategory Coverage** *(COICOP subcategories)* | 320/428 (74.8%) | 320/428 (74.8%) | 314/428 (73.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 8.5% Up · 🔻 1.5% Down · ➖ 90.0% Same | 🔺 5.3% Up · 🔻 4.4% Down · ➖ 90.3% Same | 🔺 18.7% Up · 🔻 11.6% Down · ➖ 69.7% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 17/24 | **-0.08%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.60%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.34%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.73%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.92%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 15/21 | **+2.10%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+1.93%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+2.55%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 29/32 | **+0.95%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.54%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.78%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 18/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.23%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 35/36 | **+0.01%**<br><sub>100.0% wt · 34/34 subcats</sub> | **-0.20%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.21%**<br><sub>98.3% wt · 33/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 41/44 | **+0.03%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.13%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.16%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 27/31 | **-0.45%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.85%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.17%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.24%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.10%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+1.01%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 17 / 24 | 70.8% | 70,868 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,066 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 15 / 21 | 71.4% | 53,391 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 29 / 32 | 90.6% | 148,043 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 18 / 20 | 90.0% | 23,193 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 35 / 36 | 97.2% | 21,641 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 41 / 44 | 93.2% | 404,622 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 27 / 31 | 87.1% | 161,301 rows | 🟡 **Partial Success** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,087 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (17/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,595) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) |
| `Arden` | ✅ (3,571) | ✅ (3,574) | ✅ (3,588) | ✅ (3,588) | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) |
| `Basdas` | ✅ (2,691) | ✅ (2,691) | ✅ (2,689) | ✅ (2,688) | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) |
| `Baskent` | ✅ (91) | ✅ (91) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,588) | ✅ (1,579) | ✅ (1,575) | ✅ (1,624) | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) |
| `Cagri` | ✅ (7,076) | ✅ (7,083) | ✅ (7,112) | ✅ (7,112) | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) |
| `CarrefourSA` | ✅ (5,095) | ✅ (5,070) | ✅ (4,955) | ✅ (4,987) | ✅ (4,785) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (6,253) | ✅ (4,206) | ✅ (6,242) | ✅ (4,193) | ✅ (4,184) | ✅ (4,190) | ❌ MISSING |
| `Gurmar` | ✅ (3,394) | ✅ (3,413) | ✅ (3,405) | ✅ (3,433) | ✅ (3,370) | ✅ (3,342) | ✅ (3,342) |
| `Hakmar` | ❌ MISSING | ✅ (1,161) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,948) | ✅ (4,938) | ✅ (4,893) | ✅ (4,883) | ✅ (4,898) | ✅ (4,919) | ✅ (4,968) |
| `HappyCenter` | ❌ MISSING | ✅ (6,006) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,674) | ✅ (2,665) | ✅ (2,660) | ✅ (2,655) | ✅ (2,647) | ✅ (2,648) | ✅ (2,631) |
| `Kale` | ✅ (3,314) | ✅ (3,314) | ✅ (3,310) | ✅ (3,302) | ✅ (3,298) | ✅ (3,300) | ✅ (3,298) |
| `Kim` | ✅ (2,190) | ✅ (2,236) | ✅ (2,232) | ✅ (2,221) | ✅ (2,214) | ✅ (2,241) | ✅ (2,237) |
| `Macrocenter` | ✅ (7,720) | ✅ (7,558) | ✅ (8,007) | ✅ (8,347) | ✅ (8,103) | ✅ (8,232) | ✅ (8,049) |
| `Marketzade` | ✅ (2,744) | ✅ (2,744) | ✅ (2,738) | ✅ (2,738) | ✅ (2,738) | ✅ (2,748) | ✅ (2,748) |
| `Migros` | ❌ MISSING | ✅ (8,134) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,345) | ✅ (5,438) | ✅ (5,394) | ✅ (5,394) | ✅ (5,354) | ✅ (5,374) | ✅ (5,347) |
| `Pazarama` | ✅ (11,155) | ✅ (11,153) | ✅ (11,170) | ✅ (11,161) | ✅ (11,174) | ✅ (10,902) | ❌ MISSING |
| `Sariyer` | ✅ (6,275) | ✅ (6,269) | ✅ (6,274) | ✅ (6,306) | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) |
| `Tarım Kredi Kooperatif` | ✅ (65) | ✅ (65) | ✅ (416) | ✅ (416) | ✅ (389) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,186) | ✅ (8,182) | ✅ (8,259) | ✅ (8,225) | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) |
| `sok_market` | ❌ MISSING | ✅ (1,721) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) |
| `AydinHavadisleri` | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) |
| `BirGun` | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) |
| `Butikicki` | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) |
| `EnUcuzFiyatlari` | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) |
| `KarekodMetro` | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ✅ (659) | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) |
| `KarekodSigara` | ❌ MISSING | ✅ (144) | ✅ (144) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) |
| `MilliGazete` | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) |
| `RizeTakip` | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) |
| `TekelList` | ❌ MISSING | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (857) |
| `WOWTURKEY` | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,517) | ✅ (3,528) | ✅ (3,529) | ✅ (3,532) | ✅ (3,513) | ✅ (3,508) | ❌ MISSING |
| `Avva` | ✅ (1,614) | ✅ (1,605) | ✅ (1,593) | ✅ (1,603) | ✅ (1,575) | ✅ (1,556) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,479) | ✅ (5,526) | ✅ (5,311) | ✅ (5,216) | ✅ (5,195) | ✅ (5,169) | ❌ MISSING |
| `Civil` | ✅ (9,251) | ✅ (9,259) | ✅ (9,248) | ✅ (9,225) | ✅ (9,166) | ✅ (9,159) | ❌ MISSING |
| `Colins` | ✅ (5,798) | ✅ (5,791) | ✅ (5,784) | ✅ (5,761) | ✅ (5,738) | ✅ (5,735) | ❌ MISSING |
| `Defacto` | ✅ (8,922) | ✅ (8,771) | ✅ (8,868) | ✅ (8,849) | ✅ (8,630) | ✅ (9,516) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (16,707) | ✅ (16,578) | ✅ (16,573) | ✅ (16,582) | ✅ (16,687) | ✅ (16,769) | ❌ MISSING |
| `Koton` | ✅ (28,237) | ✅ (27,992) | ✅ (28,211) | ✅ (27,825) | ✅ (27,475) | ✅ (26,036) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,455) | ✅ (18,417) | ✅ (18,540) | ✅ (15,651) | ✅ (18,292) | ✅ (18,359) | ❌ MISSING |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,944) | ✅ (4,918) | ✅ (4,899) | ❌ MISSING |
| `Lufian` | ✅ (2,605) | ✅ (2,576) | ✅ (2,612) | ✅ (2,629) | ✅ (2,602) | ✅ (2,604) | ❌ MISSING |
| `Mudo` | ✅ (2,161) | ✅ (2,103) | ✅ (2,133) | ✅ (2,130) | ✅ (2,117) | ✅ (2,037) | ❌ MISSING |
| `Pazarama` | ✅ (6,631) | ✅ (6,648) | ✅ (6,624) | ✅ (6,613) | ✅ (6,633) | ✅ (6,642) | ❌ MISSING |
| `PullandBear` | ✅ (2,538) | ✅ (2,543) | ✅ (2,541) | ✅ (2,538) | ✅ (2,533) | ✅ (2,543) | ❌ MISSING |
| `Stradivarius` | ✅ (4,029) | ✅ (4,007) | ✅ (4,026) | ✅ (3,920) | ✅ (3,876) | ✅ (4,008) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,345) | ✅ (7,307) | ✅ (7,406) | ✅ (7,380) | ✅ (7,354) | ✅ (7,375) | ❌ MISSING |
| `Zara` | ✅ (7,334) | ✅ (7,352) | ✅ (7,378) | ✅ (7,305) | ✅ (7,220) | ✅ (7,266) | ❌ MISSING |
| `adL` | ✅ (2,814) | ✅ (2,790) | ✅ (2,907) | ✅ (2,816) | ✅ (2,754) | ✅ (2,803) | ❌ MISSING |
| `addax` | ✅ (1,640) | ✅ (1,635) | ✅ (1,600) | ✅ (1,600) | ✅ (1,600) | ✅ (1,577) | ❌ MISSING |
| `beymenclub` | ✅ (1,835) | ✅ (1,839) | ✅ (1,839) | ✅ (1,830) | ✅ (1,823) | ✅ (1,816) | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (15/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (68) | ❌ MISSING | ❌ MISSING | ✅ (68) | ✅ (68) |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `EPDK` | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ✅ (52,980) | ✅ (17,974) | ❌ MISSING | ✅ (70,332) | ✅ (52,834) |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `ISKI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `IZSU` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) |
| `Odunal` | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) |
| `Tetik` | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (29/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ✅ (31,506) | ❌ MISSING | ❌ MISSING | ✅ (31,372) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ✅ (1,341) | ✅ (1,340) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,314) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ✅ (1,084) | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ✅ (249) | ✅ (249) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (251) |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ✅ (5,328) | ✅ (6,692) | ❌ MISSING | ❌ MISSING | ✅ (6,654) | ✅ (6,677) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ✅ (1,651) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ✅ (2,317) | ✅ (2,317) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,321) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ✅ (19,060) | ✅ (19,061) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,057) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ✅ (5,188) | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,187) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ✅ (2,006) | ✅ (1,996) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,003) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,489) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ✅ (672) | ✅ (674) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (165) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ✅ (8,299) | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,297) |
| `Getir` | ✅ (904) | ✅ (901) | ✅ (900) | ✅ (900) | ✅ (900) | ✅ (902) | ❌ MISSING |
| `HomeGoods/Armut` | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ✅ (1,447) | ✅ (1,448) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,446) |
| `HomeGoods/Chakra` | ❌ MISSING | ✅ (1,011) | ✅ (1,023) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,001) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ✅ (4,639) | ✅ (4,558) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,473) |
| `HomeGoods/Ikea` | ❌ MISSING | ✅ (20,209) | ✅ (20,203) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,149) |
| `HomeGoods/Istikbal` | ❌ MISSING | ✅ (1,253) | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,253) |
| `HomeGoods/Karaca` | ❌ MISSING | ✅ (19,630) | ✅ (20,339) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,467) |
| `HomeGoods/LCW Home` | ❌ MISSING | ✅ (1,813) | ✅ (1,830) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,584) |
| `HomeGoods/MadameCoco` | ❌ MISSING | ✅ (3,642) | ✅ (3,652) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,721) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ✅ (488) | ✅ (484) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (472) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ✅ (520) | ✅ (532) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (521) |
| `HomeGoods/Vestel` | ❌ MISSING | ✅ (311) | ✅ (312) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (312) |
| `HomeGoods/Vivense` | ❌ MISSING | ✅ (28,431) | ✅ (29,216) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26,814) |
| `HomeGoods/jysk` | ❌ MISSING | ✅ (3,409) | ✅ (3,411) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,396) |
| `Pazarama` | ✅ (36,700) | ✅ (36,713) | ✅ (36,704) | ✅ (36,681) | ✅ (36,711) | ✅ (35,945) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (18/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Armut` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ✅ (557) | ✅ (557) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) |
| `Fizyoterapistimiz` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ❌ MISSING | ✅ (31) | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `KSHFT` | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) |
| `KasTipMerkezi` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) |
| `LensMarket` | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) |
| `LensOptik` | ❌ MISSING | ✅ (179) | ✅ (179) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) |
| `LensOptikal` | ❌ MISSING | ✅ (105) | ✅ (105) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) |
| `Lensci` | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ✅ (793) | ✅ (793) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Poylin` | ❌ MISSING | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (159) |
| `Selcukecza` | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) |
| `SgkKatilimPayi` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `ido_org` | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (35/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,218) | ✅ (23,228) | ✅ (23,224) | ✅ (23,217) | ✅ (23,212) | ✅ (23,043) | ❌ MISSING |
| `PublicTransportation/Boat` | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ✅ (50) | ✅ (43) | ❌ MISSING | ❌ MISSING | ✅ (39) | ✅ (48) |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ✅ (17) | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ✅ (40) | ✅ (42) | ❌ MISSING | ❌ MISSING | ✅ (34) | ✅ (36) |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (1) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (3) |
| `Services/EtasNakliyat` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (48) | ✅ (49) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (48) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (95) | ✅ (95) | ❌ MISSING | ❌ MISSING | ✅ (94) | ✅ (93) |
| `VehiclePrices/Euromaster` | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (19) |
| `VehiclePrices/Renault` | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (41/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Apple` | ❌ MISSING | ❌ MISSING | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) |
| `AppleTR` | ❌ MISSING | ❌ MISSING | ✅ (1,166) | ❌ MISSING | ❌ MISSING | ✅ (1,165) | ✅ (1,166) |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Arcelik` | ❌ MISSING | ❌ MISSING | ✅ (519) | ❌ MISSING | ❌ MISSING | ✅ (468) | ✅ (441) |
| `Beko` | ❌ MISSING | ❌ MISSING | ✅ (482) | ❌ MISSING | ❌ MISSING | ✅ (476) | ✅ (469) |
| `Beymen` | ❌ MISSING | ❌ MISSING | ✅ (12,302) | ❌ MISSING | ❌ MISSING | ✅ (12,278) | ✅ (12,281) |
| `Casper` | ❌ MISSING | ❌ MISSING | ✅ (230) | ❌ MISSING | ❌ MISSING | ✅ (237) | ✅ (220) |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (1,671) | ❌ MISSING | ❌ MISSING | ✅ (1,645) | ✅ (1,664) |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `GAIN` | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ✅ (4,159) |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `Huawei` | ❌ MISSING | ❌ MISSING | ✅ (587) | ❌ MISSING | ❌ MISSING | ✅ (590) | ✅ (590) |
| `Itopya` | ❌ MISSING | ❌ MISSING | ✅ (2,154) | ❌ MISSING | ❌ MISSING | ✅ (2,118) | ✅ (2,218) |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `MUBI` | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Milleni` | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) |
| `MonsterNotebook` | ❌ MISSING | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) |
| `Netflix` | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,325) | ✅ (8,320) | ✅ (8,330) | ✅ (8,331) | ✅ (8,335) | ✅ (8,160) | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ✅ (1,289) | ❌ MISSING | ❌ MISSING | ✅ (1,288) | ✅ (1,312) |
| `Samsung` | ❌ MISSING | ❌ MISSING | ✅ (307) | ❌ MISSING | ❌ MISSING | ✅ (307) | ✅ (307) |
| `Spotify` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Superonline` | ❌ MISSING | ❌ MISSING | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (143) |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Tabii` | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Teknosa` | ❌ MISSING | ❌ MISSING | ✅ (370,318) | ❌ MISSING | ❌ MISSING | ✅ (368,889) | ✅ (369,873) |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ✅ (421) | ❌ MISSING | ❌ MISSING | ✅ (421) | ✅ (421) |
| `TurkTelekomEmagaza` | ❌ MISSING | ❌ MISSING | ✅ (118) | ❌ MISSING | ❌ MISSING | ✅ (124) | ✅ (129) |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ✅ (221) | ❌ MISSING | ❌ MISSING | ✅ (221) | ✅ (221) |
| `TurkcellPasaj` | ❌ MISSING | ❌ MISSING | ✅ (625) | ❌ MISSING | ❌ MISSING | ✅ (686) | ✅ (766) |
| `Vestel` | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ✅ (109) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (109) |
| `VodafoneMagaza` | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ✅ (2,125) |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ✅ (572) | ❌ MISSING | ❌ MISSING | ✅ (574) | ✅ (572) |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (27/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Avansas` | ❌ MISSING | ❌ MISSING | ✅ (500) | ❌ MISSING | ❌ MISSING | ✅ (500) | ✅ (499) |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ✅ (1,205) | ❌ MISSING | ❌ MISSING | ✅ (1,211) | ✅ (2,078) |
| `DR` | ❌ MISSING | ❌ MISSING | ✅ (115,100) | ❌ MISSING | ❌ MISSING | ✅ (120,352) | ✅ (109,152) |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ✅ (3,112) | ❌ MISSING | ❌ MISSING | ✅ (3,158) | ✅ (3,159) |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ✅ (48) | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ✅ (1,681) | ❌ MISSING | ❌ MISSING | ✅ (1,729) | ✅ (1,710) |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ✅ (283) | ❌ MISSING | ❌ MISSING | ✅ (282) | ✅ (292) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ✅ (62) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (66) |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ✅ (806) | ❌ MISSING | ❌ MISSING | ✅ (773) | ✅ (771) |
| `IVHO` | ❌ MISSING | ❌ MISSING | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) |
| `Jolly` | ❌ MISSING | ❌ MISSING | ✅ (445) | ❌ MISSING | ❌ MISSING | ✅ (431) | ✅ (427) |
| `KidZania` | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) |
| `MACFit` | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) |
| `Nezih` | ❌ MISSING | ❌ MISSING | ✅ (12,170) | ❌ MISSING | ❌ MISSING | ✅ (12,136) | ✅ (12,125) |
| `Pazarama` | ✅ (28,583) | ✅ (28,598) | ✅ (28,612) | ✅ (28,496) | ✅ (28,402) | ✅ (28,221) | ❌ MISSING |
| `Petchef` | ❌ MISSING | ❌ MISSING | ✅ (353) | ❌ MISSING | ❌ MISSING | ✅ (353) | ✅ (353) |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ✅ (8,842) | ❌ MISSING | ❌ MISSING | ✅ (8,705) | ✅ (8,721) |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ✅ (2,993) | ❌ MISSING | ❌ MISSING | ✅ (3,007) | ✅ (3,003) |
| `SPX` | ❌ MISSING | ❌ MISSING | ✅ (1,585) | ❌ MISSING | ❌ MISSING | ✅ (1,569) | ✅ (1,607) |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Sportive` | ❌ MISSING | ❌ MISSING | ✅ (1,367) | ❌ MISSING | ❌ MISSING | ✅ (1,357) | ✅ (1,343) |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ✅ (209) | ❌ MISSING | ❌ MISSING | ✅ (210) | ✅ (218) |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ✅ (10,111) | ❌ MISSING | ❌ MISSING | ✅ (10,115) | ✅ (10,116) |
| `VetArt` | ❌ MISSING | ❌ MISSING | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ✅ (4,687) | ❌ MISSING | ❌ MISSING | ✅ (4,705) | ✅ (4,712) |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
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


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ✅ (184) | ✅ (185) | ❌ MISSING | ❌ MISSING | ✅ (181) | ✅ (180) |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ✅ (496) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ✅ (166) | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (165) | ✅ (157) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ✅ (28) | ✅ (29) | ❌ MISSING | ❌ MISSING | ✅ (29) | ✅ (29) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ✅ (23) | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (21) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ✅ (60) | ✅ (61) | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (497) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ✅ (498) | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ✅ (48) | ✅ (46) | ❌ MISSING | ❌ MISSING | ✅ (47) | ✅ (47) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ✅ (150) | ✅ (143) | ❌ MISSING | ❌ MISSING | ✅ (139) | ✅ (142) |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) |
| `Restaurants/Burger King` | ❌ MISSING | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ✅ (102) | ✅ (103) |
| `Restaurants/Domino's` | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ❌ MISSING | ✅ (60) | ✅ (60) | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (110) | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (103) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (89) | ✅ (88) | ❌ MISSING | ❌ MISSING | ✅ (87) | ✅ (87) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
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


| Scraper / Source | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` | `2026-12-21` | `2026-12-22` | `2026-12-23` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (497) | ✅ (459) | ✅ (471) | ✅ (479) | ✅ (498) | ✅ (489) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,361) | ✅ (19,355) | ✅ (19,190) | ✅ (19,091) | ✅ (18,960) | ✅ (18,983) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,303) | ✅ (11,302) | ✅ (11,300) | ✅ (11,300) | ✅ (11,300) | ✅ (11,303) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,190) | ✅ (12,282) | ✅ (12,244) | ✅ (12,240) | ✅ (12,138) | ✅ (12,213) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,394) | ✅ (8,402) | ✅ (8,411) | ✅ (8,411) | ✅ (8,411) | ✅ (8,452) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (357) | ✅ (369) | ✅ (370) | ✅ (370) | ✅ (370) | ✅ (371) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,924) | ✅ (1,923) | ✅ (1,445) | ✅ (1,445) | ✅ (1,444) | ✅ (1,447) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,180) | ✅ (12,250) | ✅ (12,356) | ✅ (12,354) | ✅ (12,353) | ✅ (12,186) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,152) | ✅ (8,180) | ✅ (8,183) | ✅ (8,183) | ✅ (8,183) | ✅ (8,097) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (470) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ✅ (469) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (89) | ✅ (89) | ✅ (89) | ✅ (86) | ✅ (85) | ✅ (82) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (410) | ✅ (404) | ✅ (402) | ✅ (402) | ✅ (398) | ✅ (400) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,365) | ✅ (9,359) | ✅ (9,341) | ✅ (9,587) | ✅ (9,497) | ✅ (7,157) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) | ✅ (8,185) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (76) | ✅ (68) | ✅ (68) | ✅ (75) | ✅ (70) | ✅ (70) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,429) | ✅ (15,458) | ✅ (15,418) | ✅ (15,444) | ✅ (15,448) | ✅ (15,446) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (210) | ✅ (215) | ✅ (221) | ✅ (219) | ✅ (219) | ✅ (219) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (531) | ✅ (539) | ✅ (541) | ✅ (546) | ✅ (541) | ✅ (538) | ❌ MISSING |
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
| `01_Food` | `CarrefourSA` | ❌ MISSING |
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
| `04_Housing` | `Komurdeposu` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `04_Housing` | `Ulusoy` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `06_Health` | `Medikalcim` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `09_Recreation` | `AnkaraVHO` | ❌ MISSING |
| `09_Recreation` | `ArnavutkoyBelediyesi` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-22)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `07_Transport` | `VehiclePrices/Mondial` | 56 | 19 | -37 | **-66.1%** | ⚠️ Severe Loss |
| `04_Housing` | `Hepsiemlak` | 70,332 | 52,834 | -17,498 | **-24.9%** | ⚠️ Partial Loss |
| `08_Communication` | `VodafoneMagaza` | 2,751 | 2,125 | -626 | **-22.8%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (66 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **62** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **61** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **60** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **60** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **59** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **59** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **59** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **58** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **58** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **58** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **58** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **58** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **58** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **57** | 59 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **54** | 695 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **54** | 82 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **54** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **54** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **53** | 322 |
| `02_Alcohol_Tobacco` | `MilliGazete` | 2026-11-01 | **53** | 104 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **53** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **48** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **46** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **46** | 16 |
| `07_Transport` | `PublicTransportation/Train` | 2026-11-09 | **44** | 13 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **43** | 44 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **41** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **41** | 91 |
| `06_Health` | `Selcukecza` | 2026-11-14 | **40** | 5,679 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **34** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **33** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **32** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **32** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **28** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **26** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **23** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **22** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **22** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **22** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **22** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **21** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **20** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **20** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **20** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **20** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **16** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **16** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **16** | 15 |
| `06_Health` | `LensMarket` | 2026-12-10 | **14** | 135 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **14** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **14** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **14** | 80 |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 2026-12-13 | **11** | 659 |
| `06_Health` | `Lensci` | 2026-12-13 | **11** | 63 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **10** | 25 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **9** | 7,761 |
| `02_Alcohol_Tobacco` | `PiyasaDetay` | 2026-12-15 | **9** | 132 |
| `06_Health` | `Armut` | 2026-12-15 | **9** | 16 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **6** | 353 |
| `02_Alcohol_Tobacco` | `WOWTURKEY` | 2026-12-18 | **6** | 56 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-19 | **5** | 144 |
| `01_Food` | `Baskent` | 2026-12-19 | **5** | 92 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **5** | 56 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-20 | **4** | 301 |
| `05_Furnishings` | `HomeGoods/Armut` | 2026-12-20 | **4** | 15 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **3** | 26 |

</details>
