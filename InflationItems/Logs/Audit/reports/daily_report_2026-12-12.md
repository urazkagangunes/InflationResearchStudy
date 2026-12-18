# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-12` | **Updated At:** `2026-12-18 19:30:35` | **Overall Success:** `242/328` (**73.8%**) | **Total Items Collected:** `701,896`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-12) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-12`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.11%** today (`1d`), **-0.12%** this week (`7d`), **+0.46%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.31` (base `2026-11-24=100`) | **Cumulative:** `+0.31%` | **Month-to-Date (`2026-12`):** `+0.24%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-11` | Weekly (7d)<br>`vs 2026-12-05` | Monthly (30d)<br>`vs 2026-11-12` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.11%** | **-0.12%** | **+0.46%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.10% | -0.22% | +0.48% |
| **Simple Average** *(Carli — equal product weight)* | -0.02% | -0.16% | +1.10% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.01% | -0.11% | -0.10% |
| **Rent Only** *(Housing `0411`)* | +0.07% | +0.85% | +0.29% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.11%** | **-0.26%** | N/A |
| **Matched Products** *(same item on both dates)* | 522,477 | 492,101 | 418,218 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 93.2% | 93.5% | 83.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 394/428 (92.1%) | 394/428 (92.1%) | 360/428 (84.1%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.1% Up · 🔻 1.3% Down · ➖ 97.5% Same | 🔺 5.4% Up · 🔻 5.0% Down · ➖ 89.6% Same | 🔺 15.5% Up · 🔻 8.4% Down · ➖ 76.1% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 24/24 | **-0.36%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.79%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.38%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.58%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.10%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.08%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.82%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **+0.13%**<br><sub>80.0% wt · 3/14 subcats</sub> | **+0.43%**<br><sub>80.0% wt · 3/14 subcats</sub> | **+0.29%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 32/32 | **+0.12%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.45%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.16%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.46%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **-0.16%**<br><sub>96.0% wt · 32/34 subcats</sub> | **-0.76%**<br><sub>97.8% wt · 32/34 subcats</sub> | **-0.60%**<br><sub>74.4% wt · 23/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/30 | **+0.01%**<br><sub>42.9% wt · 5/11 subcats</sub> | **-0.33%**<br><sub>42.9% wt · 5/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | **-0.29%**<br><sub>52.9% wt · 15/30 subcats</sub> | **-0.38%**<br><sub>52.9% wt · 15/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 10/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **-0.04%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.80%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.48%**<br><sub>100.0% wt · 17/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 5/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 7/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **+0.03%**<br><sub>100.0% wt · 35/35 subcats</sub> | **-0.03%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.33%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 24 / 24 | 100.0% | 108,844 rows | 🟢 **Complete (100%)** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,981 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 144,023 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 32 / 32 | 100.0% | 216,685 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 24,039 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,970 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 30 | 3.3% | 8,314 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 28,676 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 10 / 12 | 83.3% | 3,647 rows | 🟡 **Partial Success** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,020 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 5 / 9 | 55.6% | 40 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 115,657 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,608) | ✅ (8,608) | ✅ (8,608) | ❌ MISSING | ✅ (8,618) | ✅ (8,618) | ❌ MISSING |
| `Arden` | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ❌ MISSING | ✅ (3,571) | ✅ (3,571) | ❌ MISSING |
| `Basdas` | ✅ (2,698) | ✅ (2,682) | ✅ (2,680) | ❌ MISSING | ✅ (2,690) | ✅ (2,691) | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING |
| `BizimMarket` | ✅ (1,560) | ✅ (1,595) | ✅ (1,578) | ❌ MISSING | ✅ (1,596) | ✅ (1,588) | ❌ MISSING |
| `Cagri` | ✅ (7,069) | ✅ (7,074) | ✅ (7,066) | ❌ MISSING | ✅ (7,079) | ✅ (7,076) | ❌ MISSING |
| `CarrefourSA` | ✅ (3,937) | ✅ (4,808) | ✅ (4,903) | ❌ MISSING | ✅ (5,047) | ✅ (5,095) | ❌ MISSING |
| `Getir` | ✅ (6,213) | ✅ (6,227) | ✅ (6,230) | ✅ (4,203) | ✅ (3,845) | ✅ (6,253) | ❌ MISSING |
| `Gurmar` | ✅ (3,396) | ✅ (3,396) | ✅ (3,323) | ❌ MISSING | ✅ (3,315) | ✅ (3,394) | ❌ MISSING |
| `Hakmar` | ✅ (1,153) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,848) | ✅ (4,863) | ✅ (4,823) | ❌ MISSING | ✅ (4,919) | ✅ (4,948) | ❌ MISSING |
| `HappyCenter` | ✅ (5,967) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,690) | ✅ (2,681) | ✅ (2,675) | ❌ MISSING | ✅ (2,672) | ✅ (2,674) | ❌ MISSING |
| `Kale` | ✅ (3,304) | ✅ (3,305) | ✅ (3,306) | ❌ MISSING | ✅ (3,307) | ✅ (3,314) | ❌ MISSING |
| `Kim` | ✅ (2,200) | ✅ (2,201) | ✅ (2,165) | ❌ MISSING | ✅ (2,175) | ✅ (2,190) | ❌ MISSING |
| `Macrocenter` | ✅ (8,089) | ✅ (8,242) | ✅ (7,739) | ❌ MISSING | ✅ (7,809) | ✅ (7,720) | ❌ MISSING |
| `Marketzade` | ✅ (2,774) | ✅ (2,774) | ✅ (2,770) | ❌ MISSING | ✅ (2,744) | ✅ (2,744) | ❌ MISSING |
| `Migros` | ✅ (7,913) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,386) | ✅ (5,416) | ✅ (5,370) | ❌ MISSING | ✅ (5,273) | ✅ (5,345) | ❌ MISSING |
| `Pazarama` | ✅ (11,143) | ✅ (11,150) | ✅ (11,159) | ✅ (11,154) | ✅ (11,155) | ✅ (11,155) | ❌ MISSING |
| `Sariyer` | ✅ (6,332) | ✅ (6,308) | ✅ (6,261) | ❌ MISSING | ✅ (6,260) | ✅ (6,275) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (65) | ✅ (65) | ❌ MISSING |
| `sehzade` | ✅ (8,115) | ✅ (8,069) | ✅ (8,024) | ❌ MISSING | ✅ (8,019) | ✅ (8,186) | ❌ MISSING |
| `sok_market` | ✅ (1,704) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) | ❌ MISSING |
| `BirGun` | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) | ❌ MISSING |
| `Butikicki` | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ✅ (590) | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) | ❌ MISSING |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ❌ MISSING |
| `TekelList` | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (848) | ❌ MISSING |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (52) | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,457) | ✅ (3,482) | ✅ (3,475) | ✅ (3,488) | ✅ (3,510) | ✅ (3,517) | ❌ MISSING |
| `Avva` | ✅ (1,609) | ✅ (1,630) | ✅ (1,604) | ✅ (1,604) | ✅ (1,604) | ✅ (1,614) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,633) | ✅ (5,640) | ✅ (5,632) | ✅ (5,640) | ✅ (5,649) | ✅ (5,479) | ❌ MISSING |
| `Civil` | ✅ (10,288) | ✅ (10,319) | ✅ (10,225) | ✅ (10,307) | ✅ (10,281) | ✅ (9,251) | ❌ MISSING |
| `Colins` | ✅ (5,798) | ✅ (5,771) | ✅ (5,734) | ✅ (5,771) | ✅ (5,743) | ✅ (5,798) | ❌ MISSING |
| `Defacto` | ✅ (8,588) | ✅ (8,606) | ✅ (8,448) | ✅ (8,609) | ✅ (8,755) | ✅ (8,922) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (18,590) | ✅ (18,673) | ✅ (18,786) | ✅ (18,642) | ✅ (16,703) | ✅ (16,707) | ❌ MISSING |
| `Koton` | ✅ (28,715) | ✅ (28,691) | ✅ (28,274) | ✅ (28,346) | ✅ (28,224) | ✅ (28,237) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,303) | ✅ (18,187) | ✅ (18,126) | ✅ (18,389) | ✅ (18,340) | ✅ (18,455) | ❌ MISSING |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ❌ MISSING |
| `Lufian` | ✅ (2,537) | ✅ (2,564) | ✅ (2,536) | ✅ (2,591) | ✅ (2,614) | ✅ (2,605) | ❌ MISSING |
| `Mudo` | ✅ (1,636) | ✅ (1,839) | ✅ (1,627) | ✅ (1,954) | ✅ (2,112) | ✅ (2,161) | ❌ MISSING |
| `Pazarama` | ✅ (6,588) | ✅ (6,604) | ✅ (6,624) | ✅ (6,590) | ✅ (6,634) | ✅ (6,631) | ❌ MISSING |
| `PullandBear` | ✅ (2,463) | ✅ (2,470) | ✅ (2,444) | ✅ (2,500) | ✅ (2,534) | ✅ (2,538) | ❌ MISSING |
| `Stradivarius` | ✅ (3,995) | ✅ (3,806) | ✅ (3,813) | ✅ (4,002) | ✅ (3,980) | ✅ (4,029) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,296) | ✅ (7,279) | ✅ (7,261) | ✅ (7,256) | ✅ (7,274) | ✅ (7,345) | ❌ MISSING |
| `Zara` | ✅ (7,276) | ✅ (7,243) | ✅ (7,245) | ✅ (7,286) | ✅ (7,274) | ✅ (7,334) | ❌ MISSING |
| `adL` | ✅ (2,864) | ✅ (2,780) | ✅ (2,756) | ✅ (2,776) | ✅ (2,791) | ✅ (2,814) | ❌ MISSING |
| `addax` | ✅ (1,663) | ✅ (1,663) | ✅ (1,663) | ✅ (1,650) | ✅ (1,636) | ✅ (1,640) | ❌ MISSING |
| `beymenclub` | ✅ (1,865) | ✅ (1,859) | ✅ (1,843) | ✅ (1,842) | ✅ (1,841) | ✅ (1,835) | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EPDK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ISKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IZSU` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (32/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,063) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30,849) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,340) | ✅ (1,337) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,341) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (300) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,082) | ✅ (1,082) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (245) | ✅ (244) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (249) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,484) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,311) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,639) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,309) | ✅ (2,309) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,314) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,057) | ✅ (19,060) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,062) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,169) | ✅ (5,169) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,169) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,926) | ✅ (1,939) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,992) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (674) | ✅ (673) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (672) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,294) | ✅ (8,285) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,304) | ❌ MISSING |
| `Getir` | ✅ (909) | ✅ (907) | ✅ (904) | ✅ (905) | ✅ (905) | ✅ (904) | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,447) | ✅ (1,447) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,458) | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (981) | ✅ (1,013) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,020) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,791) | ✅ (4,842) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,618) | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (19,938) | ✅ (19,938) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,053) | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,289) | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (19,923) | ✅ (19,442) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,667) | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,956) | ✅ (1,733) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,863) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,799) | ✅ (3,768) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,657) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (491) | ✅ (486) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (485) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (549) | ✅ (543) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (527) | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (315) | ✅ (315) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (311) | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (26,576) | ✅ (26,576) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26,614) | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,394) | ✅ (3,395) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,402) | ❌ MISSING |
| `Pazarama` | ✅ (36,591) | ✅ (36,609) | ✅ (36,650) | ✅ (36,670) | ✅ (36,705) | ✅ (36,700) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Armut` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ✅ (560) | ✅ (560) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `Getir` | ✅ (47) | ✅ (48) | ✅ (48) | ✅ (51) | ✅ (51) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ✅ (31) | ✅ (31) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ❌ MISSING |
| `LensMarket` | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) | ❌ MISSING |
| `LensOptik` | ✅ (177) | ✅ (177) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) | ❌ MISSING |
| `LensOptikal` | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (103) | ❌ MISSING |
| `Lensci` | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ✅ (799) | ✅ (799) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (793) | ❌ MISSING |
| `Poylin` | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (158) | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `ido_org` | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (23,220) | ✅ (23,218) | ✅ (23,287) | ✅ (23,297) | ✅ (23,226) | ✅ (23,218) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (36) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (45) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (42) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (38) | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (46) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (47) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (95) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (95) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (32) | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (24) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Apple` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Beymen` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GAIN` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Huawei` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MUBI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milleni` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Netflix` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (8,314) | ✅ (8,304) | ✅ (8,302) | ✅ (8,317) | ✅ (8,323) | ✅ (8,325) | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Samsung` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Spotify` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Superonline` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tabii` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (2/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Avansas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IVHO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jolly` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KidZania` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MACFit` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Nezih` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (28,564) | ✅ (28,547) | ✅ (28,573) | ✅ (28,582) | ✅ (28,583) | ✅ (28,583) | ❌ MISSING |
| `Petchef` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SPX` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Sportive` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VetArt` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (10/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ❌ MISSING |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ❌ MISSING |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ❌ MISSING |
| `Preschool_Education` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Primary_Education` | ❌ MISSING | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ❌ MISSING |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ❌ MISSING |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (173) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (183) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (486) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (499) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (156) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (154) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (26) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (57) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (491) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (498) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (484) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (498) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (42) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (45) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (146) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (143) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (94) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (103) | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (60) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (18) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (51) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (50) | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (103) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (107) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (89) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (88) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (5/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (495) | ✅ (507) | ✅ (490) | ✅ (464) | ✅ (492) | ✅ (497) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,329) | ✅ (19,311) | ✅ (19,225) | ✅ (19,382) | ✅ (19,382) | ✅ (19,361) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,295) | ✅ (11,295) | ✅ (11,295) | ✅ (11,306) | ✅ (11,305) | ✅ (11,303) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,481) | ✅ (12,431) | ✅ (12,298) | ✅ (12,317) | ✅ (12,230) | ✅ (12,190) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,389) | ✅ (8,394) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (357) | ✅ (357) | ✅ (357) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,927) | ✅ (1,927) | ✅ (1,927) | ✅ (1,926) | ✅ (1,926) | ✅ (1,924) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,296) | ✅ (12,291) | ✅ (12,289) | ✅ (12,475) | ✅ (12,106) | ✅ (12,180) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,194) | ✅ (8,194) | ✅ (8,193) | ✅ (8,157) | ✅ (8,176) | ✅ (8,152) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (465) | ✅ (467) | ✅ (467) | ✅ (467) | ✅ (468) | ✅ (470) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (85) | ✅ (83) | ✅ (85) | ✅ (88) | ✅ (88) | ✅ (89) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (421) | ✅ (423) | ✅ (419) | ✅ (416) | ✅ (412) | ✅ (410) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,366) | ✅ (9,344) | ✅ (9,332) | ✅ (9,365) | ✅ (9,372) | ✅ (9,365) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,260) | ✅ (1,260) | ✅ (1,261) | ✅ (1,262) | ✅ (1,264) | ✅ (1,264) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (74) | ✅ (74) | ✅ (69) | ✅ (74) | ✅ (76) | ✅ (76) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,358) | ✅ (15,370) | ✅ (15,364) | ✅ (15,370) | ✅ (15,420) | ✅ (15,429) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (170) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (224) | ✅ (223) | ✅ (222) | ✅ (226) | ✅ (223) | ✅ (210) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (531) | ✅ (530) | ✅ (521) | ✅ (534) | ✅ (531) | ✅ (531) | ❌ MISSING |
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
| `08_Communication` | `AmazonPrime` | ❌ MISSING |
| `08_Communication` | `Apple` | ❌ MISSING |
| `08_Communication` | `AppleTVPlus` | ❌ MISSING |
| `08_Communication` | `Beymen` | ❌ MISSING |
| `08_Communication` | `DR` | ❌ MISSING |
| `08_Communication` | `DisneyPlus` | ❌ MISSING |
| `08_Communication` | `GAIN` | ❌ MISSING |
| `08_Communication` | `GIBIRNet` | ❌ MISSING |
| `08_Communication` | `GSMIletisim` | ❌ MISSING |
| `08_Communication` | `HBOMax` | ❌ MISSING |
| `08_Communication` | `Huawei` | ❌ MISSING |
| `08_Communication` | `Kablonet` | ❌ MISSING |
| `08_Communication` | `MUBI` | ❌ MISSING |
| `08_Communication` | `Milleni` | ❌ MISSING |
| `08_Communication` | `NetGSM` | ❌ MISSING |
| `08_Communication` | `Netflix` | ❌ MISSING |
| `08_Communication` | `PozitifTeknoloji` | ❌ MISSING |
| `08_Communication` | `Samsung` | ❌ MISSING |
| `08_Communication` | `Spotify` | ❌ MISSING |
| `08_Communication` | `Superonline` | ❌ MISSING |
| `08_Communication` | `TVPlus` | ❌ MISSING |
| `08_Communication` | `Tabii` | ❌ MISSING |
| `08_Communication` | `Tivibu` | ❌ MISSING |
| `08_Communication` | `TurkNet` | ❌ MISSING |
| `08_Communication` | `TurkTelekom` | ❌ MISSING |
| `08_Communication` | `Turkcell` | ❌ MISSING |
| `08_Communication` | `Vodafone` | ❌ MISSING |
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
| `10_Education` | `Preschool_Education` | ❌ MISSING |
| `10_Education` | `Primary_Education` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-11)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `CarrefourSA` | 4,987 | 3,937 | -1,050 | **-21.1%** | ⚠️ Partial Loss |
| `03_Clothing` | `Mudo` | 1,841 | 1,636 | -205 | **-11.1%** | ⚠️ Partial Loss |

</details>
