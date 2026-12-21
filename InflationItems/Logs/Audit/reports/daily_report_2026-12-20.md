# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-20` | **Updated At:** `2026-12-21 02:03:49` | **Overall Success:** `263/342` (**76.9%**) | **Total Items Collected:** `1,137,497`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-20) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-20`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.05%** today (`1d`), **+0.16%** this week (`7d`), **+0.82%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.65` (base `2026-11-24=100`) | **Cumulative:** `+0.65%` | **Month-to-Date (`2026-12`):** `+0.58%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-19` | Weekly (7d)<br>`vs 2026-12-13` | Monthly (30d)<br>`vs 2026-11-20` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.05%** | **+0.16%** | **+0.82%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.06% | +0.18% | +0.68% |
| **Simple Average** *(Carli — equal product weight)* | +0.10% | +0.25% | +0.99% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.03% | +0.11% | +0.11% |
| **Rent Only** *(Housing `0411`)* | +0.07% | -0.45% | +2.19% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.05%** | **+0.44%** | N/A |
| **Matched Products** *(same item on both dates)* | 933,854 | 532,763 | 441,327 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 96.1% | 96.1% | 95.0% |
| **Subcategory Coverage** *(COICOP subcategories)* | 410/428 (95.8%) | 409/428 (95.6%) | 402/428 (93.9%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.9% Up · 🔻 0.6% Down · ➖ 97.5% Same | 🔺 6.2% Up · 🔻 5.0% Down · ➖ 88.7% Same | 🔺 15.5% Up · 🔻 11.3% Down · ➖ 73.2% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **+0.02%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.92%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.98%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.08%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.26%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.60%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 17/21 | **+0.03%**<br><sub>93.9% wt · 8/14 subcats</sub> | **-0.31%**<br><sub>93.9% wt · 8/14 subcats</sub> | **+1.39%**<br><sub>93.9% wt · 8/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 4/32 | **-0.00%**<br><sub>94.3% wt · 48/54 subcats</sub> | **-0.01%**<br><sub>94.3% wt · 48/54 subcats</sub> | **+0.00%**<br><sub>94.3% wt · 48/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/20 | **-0.22%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.14%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.27%**<br><sub>100.0% wt · 19/19 subcats</sub> |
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
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 138,023 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 17 / 21 | 81.0% | 53,671 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 4 / 32 | 12.5% | 75,621 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 20 | 5.0% | 52 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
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


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,608) | ❌ MISSING | ✅ (8,618) | ✅ (8,618) | ✅ (8,595) | ✅ (8,618) | ✅ (8,618) |
| `Arden` | ✅ (3,571) | ❌ MISSING | ✅ (3,571) | ✅ (3,571) | ✅ (3,574) | ✅ (3,588) | ✅ (3,588) |
| `Basdas` | ✅ (2,680) | ❌ MISSING | ✅ (2,690) | ✅ (2,691) | ✅ (2,691) | ✅ (2,689) | ✅ (2,688) |
| `Baskent` | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,578) | ❌ MISSING | ✅ (1,596) | ✅ (1,588) | ✅ (1,579) | ✅ (1,575) | ✅ (1,624) |
| `Cagri` | ✅ (7,066) | ❌ MISSING | ✅ (7,079) | ✅ (7,076) | ✅ (7,083) | ✅ (7,112) | ✅ (7,112) |
| `CarrefourSA` | ✅ (4,903) | ❌ MISSING | ✅ (5,047) | ✅ (5,095) | ✅ (5,070) | ✅ (4,955) | ✅ (4,987) |
| `Getir` | ✅ (6,230) | ✅ (4,203) | ✅ (3,845) | ✅ (6,253) | ✅ (4,206) | ✅ (6,242) | ✅ (4,193) |
| `Gurmar` | ✅ (3,323) | ❌ MISSING | ✅ (3,315) | ✅ (3,394) | ✅ (3,413) | ✅ (3,405) | ✅ (3,433) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,161) | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,823) | ❌ MISSING | ✅ (4,919) | ✅ (4,948) | ✅ (4,938) | ✅ (4,893) | ✅ (4,883) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,006) | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,675) | ❌ MISSING | ✅ (2,672) | ✅ (2,674) | ✅ (2,665) | ✅ (2,660) | ✅ (2,655) |
| `Kale` | ✅ (3,306) | ❌ MISSING | ✅ (3,307) | ✅ (3,314) | ✅ (3,314) | ✅ (3,310) | ✅ (3,302) |
| `Kim` | ✅ (2,165) | ❌ MISSING | ✅ (2,175) | ✅ (2,190) | ✅ (2,236) | ✅ (2,232) | ✅ (2,221) |
| `Macrocenter` | ✅ (7,739) | ❌ MISSING | ✅ (7,809) | ✅ (7,720) | ✅ (7,558) | ✅ (8,007) | ✅ (8,347) |
| `Marketzade` | ✅ (2,770) | ❌ MISSING | ✅ (2,744) | ✅ (2,744) | ✅ (2,744) | ✅ (2,738) | ✅ (2,738) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,134) | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,370) | ❌ MISSING | ✅ (5,273) | ✅ (5,345) | ✅ (5,438) | ✅ (5,394) | ✅ (5,394) |
| `Pazarama` | ✅ (11,159) | ✅ (11,154) | ✅ (11,155) | ✅ (11,155) | ✅ (11,153) | ✅ (11,170) | ✅ (11,161) |
| `Sariyer` | ✅ (6,261) | ❌ MISSING | ✅ (6,260) | ✅ (6,275) | ✅ (6,269) | ✅ (6,274) | ✅ (6,306) |
| `Tarım Kredi Kooperatif` | ✅ (82) | ❌ MISSING | ✅ (65) | ✅ (65) | ✅ (65) | ✅ (416) | ✅ (416) |
| `sehzade` | ✅ (8,024) | ❌ MISSING | ✅ (8,019) | ✅ (8,186) | ✅ (8,182) | ✅ (8,259) | ✅ (8,225) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,721) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING |
| `BirGun` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) | ✅ (144) | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING |
| `TekelList` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (848) | ✅ (848) | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,475) | ✅ (3,488) | ✅ (3,510) | ✅ (3,517) | ✅ (3,528) | ✅ (3,529) | ✅ (3,532) |
| `Avva` | ✅ (1,604) | ✅ (1,604) | ✅ (1,604) | ✅ (1,614) | ✅ (1,605) | ✅ (1,593) | ✅ (1,603) |
| `Bershka/ProductData` | ✅ (5,632) | ✅ (5,640) | ✅ (5,649) | ✅ (5,479) | ✅ (5,526) | ✅ (5,311) | ✅ (5,216) |
| `Civil` | ✅ (10,225) | ✅ (10,307) | ✅ (10,281) | ✅ (9,251) | ✅ (9,259) | ✅ (9,248) | ✅ (9,225) |
| `Colins` | ✅ (5,734) | ✅ (5,771) | ✅ (5,743) | ✅ (5,798) | ✅ (5,791) | ✅ (5,784) | ✅ (5,761) |
| `Defacto` | ✅ (8,448) | ✅ (8,609) | ✅ (8,755) | ✅ (8,922) | ✅ (8,771) | ✅ (8,868) | ✅ (8,849) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,786) | ✅ (18,642) | ✅ (16,703) | ✅ (16,707) | ✅ (16,578) | ✅ (16,573) | ✅ (16,582) |
| `Koton` | ✅ (28,274) | ✅ (28,346) | ✅ (28,224) | ✅ (28,237) | ✅ (27,992) | ✅ (28,211) | ✅ (27,825) |
| `LCWaikiki` | ✅ (18,126) | ✅ (18,389) | ✅ (18,340) | ✅ (18,455) | ✅ (18,417) | ✅ (18,540) | ✅ (15,651) |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,944) |
| `Lufian` | ✅ (2,536) | ✅ (2,591) | ✅ (2,614) | ✅ (2,605) | ✅ (2,576) | ✅ (2,612) | ✅ (2,629) |
| `Mudo` | ✅ (1,627) | ✅ (1,954) | ✅ (2,112) | ✅ (2,161) | ✅ (2,103) | ✅ (2,133) | ✅ (2,130) |
| `Pazarama` | ✅ (6,624) | ✅ (6,590) | ✅ (6,634) | ✅ (6,631) | ✅ (6,648) | ✅ (6,624) | ✅ (6,613) |
| `PullandBear` | ✅ (2,444) | ✅ (2,500) | ✅ (2,534) | ✅ (2,538) | ✅ (2,543) | ✅ (2,541) | ✅ (2,538) |
| `Stradivarius` | ✅ (3,813) | ✅ (4,002) | ✅ (3,980) | ✅ (4,029) | ✅ (4,007) | ✅ (4,026) | ✅ (3,920) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,261) | ✅ (7,256) | ✅ (7,274) | ✅ (7,345) | ✅ (7,307) | ✅ (7,406) | ✅ (7,380) |
| `Zara` | ✅ (7,245) | ✅ (7,286) | ✅ (7,274) | ✅ (7,334) | ✅ (7,352) | ✅ (7,378) | ✅ (7,305) |
| `adL` | ✅ (2,756) | ✅ (2,776) | ✅ (2,791) | ✅ (2,814) | ✅ (2,790) | ✅ (2,907) | ✅ (2,816) |
| `addax` | ✅ (1,663) | ✅ (1,650) | ✅ (1,636) | ✅ (1,640) | ✅ (1,635) | ✅ (1,600) | ✅ (1,600) |
| `beymenclub` | ✅ (1,843) | ✅ (1,842) | ✅ (1,841) | ✅ (1,835) | ✅ (1,839) | ✅ (1,839) | ✅ (1,830) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (17/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (68) | ✅ (68) |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `EPDK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (52,980) | ✅ (53,121) |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `ISKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `IZSU` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (81) | ✅ (81) |
| `Odunal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (4/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,506) | ✅ (31,406) |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,341) | ✅ (1,340) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (300) | ✅ (300) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ✅ (1,084) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,328) | ✅ (6,692) | ✅ (6,634) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ✅ (1,651) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,317) | ✅ (2,317) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,060) | ✅ (19,061) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,188) | ✅ (5,187) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,006) | ✅ (1,996) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (672) | ✅ (674) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,299) | ✅ (8,297) | ❌ MISSING |
| `Getir` | ✅ (904) | ✅ (905) | ✅ (905) | ✅ (904) | ✅ (901) | ✅ (900) | ✅ (900) |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,447) | ✅ (1,448) | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,011) | ✅ (1,023) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,639) | ✅ (4,558) | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,209) | ✅ (20,203) | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ✅ (1,253) | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,630) | ✅ (20,339) | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,813) | ✅ (1,830) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,642) | ✅ (3,652) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (488) | ✅ (484) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (520) | ✅ (532) | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (311) | ✅ (312) | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28,431) | ✅ (29,216) | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,409) | ✅ (3,411) | ❌ MISSING |
| `Pazarama` | ✅ (36,650) | ✅ (36,670) | ✅ (36,705) | ✅ (36,700) | ✅ (36,713) | ✅ (36,704) | ✅ (36,681) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Getir` | ✅ (48) | ✅ (51) | ✅ (51) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (30) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) | ✅ (179) | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ❌ MISSING |
| `Lensci` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (793) | ✅ (793) | ❌ MISSING |
| `Poylin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (158) | ✅ (158) | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `ido_org` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,287) | ✅ (23,297) | ✅ (23,226) | ✅ (23,218) | ✅ (23,228) | ✅ (23,224) | ✅ (23,217) |
| `PublicTransportation/Boat` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (50) | ✅ (43) | ✅ (48) |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (17) | ✅ (15) | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (40) | ✅ (42) | ✅ (39) |
| `PublicTransportation/Minibus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) |
| `Services/EnuygunWindyCar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (4) | ✅ (3) |
| `Services/EtasNakliyat` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) |
| `VehiclePrices/Arabam` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (49) | ✅ (49) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (95) | ✅ (95) | ✅ (95) |
| `VehiclePrices/Euromaster` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) |
| `VehiclePrices/Renault` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (194) | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (42/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Apple` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (545) | ✅ (545) |
| `AppleTR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,166) | ✅ (1,166) |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Arcelik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (519) | ✅ (477) |
| `Beko` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (482) | ✅ (466) |
| `Beymen` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,302) | ✅ (12,247) |
| `Casper` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (230) | ✅ (230) |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,671) | ✅ (1,653) |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `GAIN` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,159) | ✅ (4,159) |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) |
| `Huawei` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (587) | ✅ (587) |
| `Itopya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,154) | ✅ (2,157) |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `MUBI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Milleni` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) |
| `MonsterNotebook` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (245) | ✅ (245) |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) |
| `Netflix` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,302) | ✅ (8,317) | ✅ (8,323) | ✅ (8,325) | ✅ (8,320) | ✅ (8,330) | ✅ (8,331) |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,289) | ✅ (1,289) |
| `Samsung` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (307) | ✅ (307) |
| `Spotify` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Superonline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (143) | ✅ (143) |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ✅ (3) |
| `Tabii` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) |
| `Teknosa` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (370,318) | ✅ (369,961) |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (421) | ✅ (421) |
| `TurkTelekomEmagaza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (118) | ✅ (118) |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (221) | ✅ (221) |
| `TurkcellPasaj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (625) | ✅ (641) |
| `Vestel` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (109) | ✅ (109) |
| `VodafoneMagaza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,751) | ✅ (2,751) |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (572) | ✅ (578) |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) |
| `Avansas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (500) | ✅ (500) |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,205) | ✅ (1,308) |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (115,100) | ✅ (118,748) |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,112) | ✅ (3,141) |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,681) | ✅ (1,727) |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (283) | ✅ (284) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (62) | ✅ (62) |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (806) | ✅ (780) |
| `IVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26) | ✅ (26) |
| `Jolly` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (445) | ✅ (443) |
| `KidZania` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ✅ (6) |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8) | ✅ (8) |
| `MACFit` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ✅ (59) |
| `Nezih` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,170) | ✅ (12,168) |
| `Pazarama` | ✅ (28,573) | ✅ (28,582) | ✅ (28,583) | ✅ (28,583) | ✅ (28,598) | ✅ (28,612) | ✅ (28,496) |
| `Petchef` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (353) | ✅ (353) |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,842) | ✅ (8,885) |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,993) | ✅ (3,045) |
| `SPX` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,585) | ✅ (1,579) |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (82) | ✅ (82) |
| `Sportive` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,367) | ✅ (1,361) |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (209) | ✅ (209) |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (10,111) | ✅ (10,113) |
| `VetArt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,687) | ✅ (4,687) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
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


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (184) | ✅ (185) | ✅ (184) |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (496) | ✅ (498) | ✅ (496) |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (166) | ✅ (164) | ✅ (165) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) | ✅ (29) | ✅ (29) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) | ✅ (22) | ✅ (22) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (60) | ✅ (61) | ✅ (59) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (498) | ✅ (498) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (46) | ✅ (48) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (150) | ✅ (143) | ✅ (149) |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (25) |
| `Restaurants/Burger King` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (103) | ✅ (103) | ✅ (103) |
| `Restaurants/Domino's` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (60) | ✅ (60) | ✅ (57) |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (19) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (53) | ✅ (56) | ✅ (48) |
| `Restaurants/Starbucks` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (110) | ✅ (105) | ✅ (105) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (89) | ✅ (88) | ✅ (88) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` | `2026-12-19` | `2026-12-20` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (490) | ✅ (464) | ✅ (492) | ✅ (497) | ✅ (459) | ✅ (471) | ✅ (479) |
| `Cosmetics/BeymenBeauty` | ✅ (19,225) | ✅ (19,382) | ✅ (19,382) | ✅ (19,361) | ✅ (19,355) | ✅ (19,190) | ✅ (19,091) |
| `Cosmetics/Dermoeczanem` | ✅ (11,295) | ✅ (11,306) | ✅ (11,305) | ✅ (11,303) | ✅ (11,302) | ✅ (11,300) | ✅ (11,300) |
| `Cosmetics/Dermomarket` | ✅ (12,298) | ✅ (12,317) | ✅ (12,230) | ✅ (12,190) | ✅ (12,282) | ✅ (12,244) | ✅ (12,240) |
| `Cosmetics/Eveshop` | ✅ (8,343) | ✅ (8,343) | ✅ (8,389) | ✅ (8,394) | ✅ (8,402) | ✅ (8,411) | ✅ (8,411) |
| `Cosmetics/Flormar` | ✅ (356) | ✅ (357) | ✅ (357) | ✅ (357) | ✅ (369) | ✅ (370) | ✅ (370) |
| `Cosmetics/GoldenRose` | ✅ (1,927) | ✅ (1,926) | ✅ (1,926) | ✅ (1,924) | ✅ (1,923) | ✅ (1,445) | ✅ (1,445) |
| `Cosmetics/Gratis` | ✅ (12,289) | ✅ (12,475) | ✅ (12,106) | ✅ (12,180) | ✅ (12,250) | ✅ (12,356) | ✅ (12,354) |
| `Cosmetics/Kozmela` | ✅ (8,193) | ✅ (8,157) | ✅ (8,176) | ✅ (8,152) | ✅ (8,180) | ✅ (8,183) | ✅ (8,183) |
| `Cosmetics/LOccitane` | ✅ (467) | ✅ (467) | ✅ (468) | ✅ (470) | ✅ (469) | ✅ (469) | ✅ (469) |
| `Cosmetics/M&S` | ✅ (85) | ✅ (88) | ✅ (88) | ✅ (89) | ✅ (89) | ✅ (89) | ✅ (86) |
| `Cosmetics/Pazarium` | ✅ (419) | ✅ (416) | ✅ (412) | ✅ (410) | ✅ (404) | ✅ (402) | ✅ (402) |
| `Cosmetics/Rossmann` | ✅ (9,332) | ✅ (9,365) | ✅ (9,372) | ✅ (9,365) | ✅ (9,359) | ✅ (9,341) | ✅ (9,587) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (8,266) | ✅ (8,266) | ✅ (8,266) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,261) | ✅ (1,262) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) | ✅ (1,264) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (69) | ✅ (74) | ✅ (76) | ✅ (76) | ✅ (68) | ✅ (68) | ✅ (75) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,364) | ✅ (15,370) | ✅ (15,420) | ✅ (15,429) | ✅ (15,458) | ✅ (15,418) | ✅ (15,444) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (222) | ✅ (226) | ✅ (223) | ✅ (210) | ✅ (215) | ✅ (221) | ✅ (219) |
| `PersonalEffects/Derimod` | ✅ (521) | ✅ (534) | ✅ (531) | ✅ (531) | ✅ (539) | ✅ (541) | ✅ (546) |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-19)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `Getir` | 6,242 | 4,193 | -2,049 | **-32.8%** | ⚠️ Partial Loss |
| `03_Clothing` | `LCWaikiki` | 18,540 | 15,651 | -2,889 | **-15.6%** | ⚠️ Partial Loss |
| `11_Restaurants` | `Restaurants/Simit Sarayı` | 56 | 48 | -8 | **-14.3%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (70 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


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
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **56** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **56** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **56** | 120 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **55** | 72 |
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
| `09_Recreation` | `VetArt` | 2026-11-06 | **45** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **43** | 131 |
| `07_Transport` | `PublicTransportation/Train` | 2026-11-09 | **41** | 13 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-11-11 | **39** | 25 |
| `07_Transport` | `VehiclePrices/Salcano` | 2026-11-11 | **38** | 194 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-11-11 | **38** | 91 |
| `10_Education` | `Private_Primary_School` | 2026-11-14 | **37** | 133 |
| `10_Education` | `Open_Education` | 2026-11-15 | **36** | 116 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **30** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **29** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **29** | 18 |
| `10_Education` | `Primary_Education` | 2026-11-24 | **26** | 60 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-11-26 | **23** | 35 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **20** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **19** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **19** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **19** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **19** | 35 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **17** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **17** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **17** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **17** | 13 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-05 | **16** | 56 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **13** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **13** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **13** | 15 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **11** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **11** | 80 |
| `10_Education` | `Kolejo` | 2026-12-13 | **8** | 620 |
| `07_Transport` | `VehiclePrices/Renault` | 2026-12-14 | **7** | 25 |
| `13_Personal_Care` | `PersonalEffects/Bagmori` | 2026-12-17 | **4** | 2,898 |
| `11_Restaurants` | `Restaurants/Burger King` | 2026-12-17 | **4** | 103 |
| `13_Personal_Care` | `Cosmetics/LOccitane` | 2026-12-18 | **3** | 469 |
| `09_Recreation` | `Petchef` | 2026-12-18 | **3** | 353 |
| `07_Transport` | `FuelAndTariffs/Opet` | 2026-12-18 | **3** | 164 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-18 | **3** | 164 |
| `07_Transport` | `VehiclePrices/Decathlon` | 2026-12-18 | **3** | 95 |

</details>
