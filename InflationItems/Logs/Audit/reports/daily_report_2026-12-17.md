# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-17` | **Updated At:** `2026-12-18 02:20:57` | **Overall Success:** `239/328` (**72.9%**) | **Total Items Collected:** `682,950`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-17) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-17`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.05%** today (`1d`), **+0.19%** this week (`7d`), **+0.42%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.84` (base `2026-11-24=100`) | **Cumulative:** `+0.84%` | **Month-to-Date (`2026-12`):** `+0.78%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-16` | Weekly (7d)<br>`vs 2026-12-10` | Monthly (30d)<br>`vs 2026-11-17` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.05%** | **+0.19%** | **+0.42%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.09% | +0.33% | +0.58% |
| **Simple Average** *(Carli — equal product weight)* | +0.01% | +0.07% | +0.63% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.02% | -0.05% | -0.20% |
| **Rent Only** *(Housing `0411`)* | -0.21% | -0.68% | -0.71% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.05%** | **+0.35%** | N/A |
| **Matched Products** *(same item on both dates)* | 513,049 | 487,709 | 407,916 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 93.9% | 93.9% | 83.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 396/428 (92.5%) | 396/428 (92.5%) | 360/428 (84.1%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.4% Up · 🔻 1.4% Down · ➖ 97.3% Same | 🔺 6.2% Up · 🔻 4.6% Down · ➖ 89.2% Same | 🔺 14.0% Up · 🔻 9.1% Down · ➖ 76.9% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **+0.18%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.76%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.75%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.60%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.13%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.35%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.56%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-3.25%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **-0.08%**<br><sub>80.0% wt · 3/14 subcats</sub> | **-0.12%**<br><sub>80.0% wt · 3/14 subcats</sub> | **-0.71%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 32/32 | **+0.05%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.70%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.53%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.10%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.50%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **+0.02%**<br><sub>100.0% wt · 34/34 subcats</sub> | **+0.16%**<br><sub>100.0% wt · 34/34 subcats</sub> | **-0.61%**<br><sub>74.4% wt · 23/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/30 | **+0.69%**<br><sub>42.9% wt · 5/11 subcats</sub> | **+1.00%**<br><sub>42.9% wt · 5/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | **+0.14%**<br><sub>52.9% wt · 15/30 subcats</sub> | **+0.38%**<br><sub>52.9% wt · 15/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.13%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.16%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.79%**<br><sub>100.0% wt · 17/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 7/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.08%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.19%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.39%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 20 / 24 | 83.3% | 92,993 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,053 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 141,771 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 32 / 32 | 100.0% | 216,005 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 24,036 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,897 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 30 | 3.3% | 8,325 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 28,695 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,079 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 115,359 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,606) | ✅ (8,608) | ✅ (8,608) | ✅ (8,608) | ❌ MISSING | ✅ (8,618) | ✅ (8,618) |
| `Arden` | ✅ (3,572) | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ❌ MISSING | ✅ (3,571) | ✅ (3,571) |
| `Basdas` | ✅ (2,684) | ✅ (2,698) | ✅ (2,682) | ✅ (2,680) | ❌ MISSING | ✅ (2,690) | ✅ (2,691) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) |
| `BizimMarket` | ✅ (1,577) | ✅ (1,560) | ✅ (1,595) | ✅ (1,578) | ❌ MISSING | ✅ (1,596) | ✅ (1,588) |
| `Cagri` | ✅ (7,073) | ✅ (7,069) | ✅ (7,074) | ✅ (7,066) | ❌ MISSING | ✅ (7,079) | ✅ (7,076) |
| `CarrefourSA` | ✅ (4,987) | ✅ (3,937) | ✅ (4,808) | ✅ (4,903) | ❌ MISSING | ✅ (5,047) | ✅ (5,095) |
| `Getir` | ✅ (6,371) | ✅ (6,213) | ✅ (6,227) | ✅ (6,230) | ✅ (4,203) | ✅ (3,845) | ✅ (6,253) |
| `Gurmar` | ✅ (3,389) | ✅ (3,396) | ✅ (3,396) | ✅ (3,323) | ❌ MISSING | ✅ (3,315) | ✅ (3,394) |
| `Hakmar` | ✅ (1,153) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,782) | ✅ (4,848) | ✅ (4,863) | ✅ (4,823) | ❌ MISSING | ✅ (4,919) | ✅ (4,948) |
| `HappyCenter` | ✅ (5,967) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,692) | ✅ (2,690) | ✅ (2,681) | ✅ (2,675) | ❌ MISSING | ✅ (2,672) | ✅ (2,674) |
| `Kale` | ✅ (3,299) | ✅ (3,304) | ✅ (3,305) | ✅ (3,306) | ❌ MISSING | ✅ (3,307) | ✅ (3,314) |
| `Kim` | ✅ (2,196) | ✅ (2,200) | ✅ (2,201) | ✅ (2,165) | ❌ MISSING | ✅ (2,175) | ✅ (2,190) |
| `Macrocenter` | ✅ (7,853) | ✅ (8,089) | ✅ (8,242) | ✅ (7,739) | ❌ MISSING | ✅ (7,809) | ✅ (7,720) |
| `Marketzade` | ✅ (2,774) | ✅ (2,774) | ✅ (2,774) | ✅ (2,770) | ❌ MISSING | ✅ (2,744) | ✅ (2,744) |
| `Migros` | ✅ (7,913) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,342) | ✅ (5,386) | ✅ (5,416) | ✅ (5,370) | ❌ MISSING | ✅ (5,273) | ✅ (5,345) |
| `Pazarama` | ✅ (11,157) | ✅ (11,143) | ✅ (11,150) | ✅ (11,159) | ✅ (11,154) | ✅ (11,155) | ✅ (11,155) |
| `Sariyer` | ✅ (6,220) | ✅ (6,332) | ✅ (6,308) | ✅ (6,261) | ❌ MISSING | ✅ (6,260) | ✅ (6,275) |
| `Tarım Kredi Kooperatif` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (65) | ✅ (65) |
| `sehzade` | ✅ (8,083) | ✅ (8,115) | ✅ (8,069) | ✅ (8,024) | ❌ MISSING | ✅ (8,019) | ✅ (8,186) |
| `sok_market` | ✅ (1,698) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) |
| `AydinHavadisleri` | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (322) |
| `BirGun` | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (566) |
| `Butikicki` | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (96) |
| `EnUcuzFiyatlari` | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (507) |
| `KarekodMetro` | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ✅ (590) | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (659) |
| `KarekodSigara` | ❌ MISSING | ✅ (142) | ✅ (142) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (144) |
| `MilliGazete` | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (132) |
| `RizeTakip` | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) |
| `TekelList` | ❌ MISSING | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (848) |
| `WOWTURKEY` | ❌ MISSING | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,452) | ✅ (3,457) | ✅ (3,482) | ✅ (3,475) | ✅ (3,488) | ✅ (3,510) | ✅ (3,517) |
| `Avva` | ✅ (1,606) | ✅ (1,609) | ✅ (1,630) | ✅ (1,604) | ✅ (1,604) | ✅ (1,604) | ✅ (1,614) |
| `Bershka/ProductData` | ✅ (5,660) | ✅ (5,633) | ✅ (5,640) | ✅ (5,632) | ✅ (5,640) | ✅ (5,649) | ✅ (5,479) |
| `Civil` | ✅ (10,323) | ✅ (10,288) | ✅ (10,319) | ✅ (10,225) | ✅ (10,307) | ✅ (10,281) | ✅ (9,251) |
| `Colins` | ✅ (5,753) | ✅ (5,798) | ✅ (5,771) | ✅ (5,734) | ✅ (5,771) | ✅ (5,743) | ✅ (5,798) |
| `Defacto` | ✅ (8,353) | ✅ (8,588) | ✅ (8,606) | ✅ (8,448) | ✅ (8,609) | ✅ (8,755) | ✅ (8,922) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,443) | ✅ (18,590) | ✅ (18,673) | ✅ (18,786) | ✅ (18,642) | ✅ (16,703) | ✅ (16,707) |
| `Koton` | ✅ (28,519) | ✅ (28,715) | ✅ (28,691) | ✅ (28,274) | ✅ (28,346) | ✅ (28,224) | ✅ (28,237) |
| `LCWaikiki` | ✅ (18,345) | ✅ (18,303) | ✅ (18,187) | ✅ (18,126) | ✅ (18,389) | ✅ (18,340) | ✅ (18,455) |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) |
| `Lufian` | ✅ (2,477) | ✅ (2,537) | ✅ (2,564) | ✅ (2,536) | ✅ (2,591) | ✅ (2,614) | ✅ (2,605) |
| `Mudo` | ✅ (1,841) | ✅ (1,636) | ✅ (1,839) | ✅ (1,627) | ✅ (1,954) | ✅ (2,112) | ✅ (2,161) |
| `Pazarama` | ✅ (6,579) | ✅ (6,588) | ✅ (6,604) | ✅ (6,624) | ✅ (6,590) | ✅ (6,634) | ✅ (6,631) |
| `PullandBear` | ✅ (2,474) | ✅ (2,463) | ✅ (2,470) | ✅ (2,444) | ✅ (2,500) | ✅ (2,534) | ✅ (2,538) |
| `Stradivarius` | ✅ (3,966) | ✅ (3,995) | ✅ (3,806) | ✅ (3,813) | ✅ (4,002) | ✅ (3,980) | ✅ (4,029) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,298) | ✅ (7,296) | ✅ (7,279) | ✅ (7,261) | ✅ (7,256) | ✅ (7,274) | ✅ (7,345) |
| `Zara` | ✅ (7,262) | ✅ (7,276) | ✅ (7,243) | ✅ (7,245) | ✅ (7,286) | ✅ (7,274) | ✅ (7,334) |
| `adL` | ✅ (2,800) | ✅ (2,864) | ✅ (2,780) | ✅ (2,756) | ✅ (2,776) | ✅ (2,791) | ✅ (2,814) |
| `addax` | ✅ (1,713) | ✅ (1,663) | ✅ (1,663) | ✅ (1,663) | ✅ (1,650) | ✅ (1,636) | ✅ (1,640) |
| `beymenclub` | ✅ (1,873) | ✅ (1,865) | ✅ (1,859) | ✅ (1,843) | ✅ (1,842) | ✅ (1,841) | ✅ (1,835) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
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


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (30,849) |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ✅ (1,340) | ✅ (1,337) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,341) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ✅ (299) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (300) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ✅ (1,082) | ✅ (1,082) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,084) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ✅ (245) | ✅ (244) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (249) |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6,311) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ✅ (1,639) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,651) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ✅ (2,309) | ✅ (2,309) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,314) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ✅ (19,057) | ✅ (19,060) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,062) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ✅ (5,169) | ✅ (5,169) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,169) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ✅ (1,926) | ✅ (1,939) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,992) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ✅ (674) | ✅ (673) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (672) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ✅ (8,294) | ✅ (8,285) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,304) |
| `Getir` | ✅ (910) | ✅ (909) | ✅ (907) | ✅ (904) | ✅ (905) | ✅ (905) | ✅ (904) |
| `HomeGoods/Armut` | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ✅ (1,447) | ✅ (1,447) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,458) |
| `HomeGoods/Chakra` | ❌ MISSING | ✅ (981) | ✅ (1,013) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,020) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ✅ (4,791) | ✅ (4,842) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,618) |
| `HomeGoods/Ikea` | ❌ MISSING | ✅ (19,938) | ✅ (19,938) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20,053) |
| `HomeGoods/Istikbal` | ❌ MISSING | ✅ (1,302) | ✅ (1,302) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,289) |
| `HomeGoods/Karaca` | ❌ MISSING | ✅ (19,923) | ✅ (19,442) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19,667) |
| `HomeGoods/LCW Home` | ❌ MISSING | ✅ (1,956) | ✅ (1,733) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,863) |
| `HomeGoods/MadameCoco` | ❌ MISSING | ✅ (3,799) | ✅ (3,768) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,657) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ✅ (491) | ✅ (486) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (485) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ✅ (549) | ✅ (543) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (527) |
| `HomeGoods/Vestel` | ❌ MISSING | ✅ (315) | ✅ (315) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (311) |
| `HomeGoods/Vivense` | ❌ MISSING | ✅ (26,576) | ✅ (26,576) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (26,614) |
| `HomeGoods/jysk` | ❌ MISSING | ✅ (3,394) | ✅ (3,395) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,402) |
| `Pazarama` | ✅ (36,561) | ✅ (36,591) | ✅ (36,609) | ✅ (36,650) | ✅ (36,670) | ✅ (36,705) | ✅ (36,700) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Armut` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ✅ (560) | ✅ (560) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (557) |
| `Fizyoterapistimiz` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Getir` | ✅ (47) | ✅ (47) | ✅ (48) | ✅ (48) | ✅ (51) | ✅ (51) | ✅ (52) |
| `GozumOptik` | ❌ MISSING | ✅ (31) | ✅ (31) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `KSHFT` | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (8,046) |
| `KasTipMerkezi` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,761) |
| `LensMarket` | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (135) |
| `LensOptik` | ❌ MISSING | ✅ (177) | ✅ (177) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (179) |
| `LensOptikal` | ❌ MISSING | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (103) |
| `Lensci` | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ✅ (799) | ✅ (799) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (793) |
| `Poylin` | ❌ MISSING | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (158) |
| `Selcukecza` | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,679) |
| `SgkKatilimPayi` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `ido_org` | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (120) |
| `FuelAndTariffs/IETT` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) |
| `FuelAndTariffs/KGM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `FuelAndTariffs/ZES` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (23,243) | ✅ (23,220) | ✅ (23,218) | ✅ (23,287) | ✅ (23,297) | ✅ (23,226) | ✅ (23,218) |
| `PublicTransportation/Boat` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (131) |
| `PublicTransportation/Ferry` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (45) |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (38) |
| `PublicTransportation/Minibus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) |
| `PublicTransportation/Train` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) |
| `Services/EnuygunWindyCar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Services/EtasNakliyat` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3) |
| `Services/IKEA` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) |
| `Services/IsikSurucu` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (6) |
| `Services/TUVTURK` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5) |
| `Services/YurticiKargo` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (80) |
| `VehiclePrices/Akakce` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (63) |
| `VehiclePrices/Arabam` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (47) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (95) |
| `VehiclePrices/Euromaster` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (90) |
| `VehiclePrices/Honda` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (32) |
| `VehiclePrices/Mondial` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (56) |
| `VehiclePrices/Renault` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) |
| `VehiclePrices/Salcano` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (194) |
| `VehiclePrices/Toyota` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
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
| `Pazarama` | ✅ (8,317) | ✅ (8,314) | ✅ (8,304) | ✅ (8,302) | ✅ (8,317) | ✅ (8,323) | ✅ (8,325) |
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


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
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
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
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
| `Pazarama` | ✅ (28,460) | ✅ (28,564) | ✅ (28,547) | ✅ (28,573) | ✅ (28,582) | ✅ (28,583) | ✅ (28,583) |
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

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) |
| `Preschool_Education` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Primary_Education` | ✅ (60) | ❌ MISSING | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (183) |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (499) |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (154) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (27) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (19) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (59) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (45) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (143) |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Restaurants/Anzelha` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (25) |
| `Restaurants/Burger King` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (103) |
| `Restaurants/Domino's` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (73) |
| `Restaurants/Komagene` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (60) |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (91) |
| `Restaurants/Publin` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (50) |
| `Restaurants/Starbucks` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (107) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (88) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (454) | ✅ (495) | ✅ (507) | ✅ (490) | ✅ (464) | ✅ (492) | ✅ (497) |
| `Cosmetics/BeymenBeauty` | ✅ (19,467) | ✅ (19,329) | ✅ (19,311) | ✅ (19,225) | ✅ (19,382) | ✅ (19,382) | ✅ (19,361) |
| `Cosmetics/Dermoeczanem` | ✅ (11,295) | ✅ (11,295) | ✅ (11,295) | ✅ (11,295) | ✅ (11,306) | ✅ (11,305) | ✅ (11,303) |
| `Cosmetics/Dermomarket` | ✅ (12,460) | ✅ (12,481) | ✅ (12,431) | ✅ (12,298) | ✅ (12,317) | ✅ (12,230) | ✅ (12,190) |
| `Cosmetics/Eveshop` | ✅ (8,331) | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,389) | ✅ (8,394) |
| `Cosmetics/Flormar` | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (357) | ✅ (357) | ✅ (357) |
| `Cosmetics/GoldenRose` | ✅ (1,930) | ✅ (1,927) | ✅ (1,927) | ✅ (1,927) | ✅ (1,926) | ✅ (1,926) | ✅ (1,924) |
| `Cosmetics/Gratis` | ✅ (12,203) | ✅ (12,296) | ✅ (12,291) | ✅ (12,289) | ✅ (12,475) | ✅ (12,106) | ✅ (12,180) |
| `Cosmetics/Kozmela` | ✅ (8,194) | ✅ (8,194) | ✅ (8,194) | ✅ (8,193) | ✅ (8,157) | ✅ (8,176) | ✅ (8,152) |
| `Cosmetics/LOccitane` | ✅ (465) | ✅ (465) | ✅ (467) | ✅ (467) | ✅ (467) | ✅ (468) | ✅ (470) |
| `Cosmetics/M&S` | ✅ (80) | ✅ (85) | ✅ (83) | ✅ (85) | ✅ (88) | ✅ (88) | ✅ (89) |
| `Cosmetics/Pazarium` | ✅ (424) | ✅ (421) | ✅ (423) | ✅ (419) | ✅ (416) | ✅ (412) | ✅ (410) |
| `Cosmetics/Rossmann` | ✅ (9,375) | ✅ (9,366) | ✅ (9,344) | ✅ (9,332) | ✅ (9,365) | ✅ (9,372) | ✅ (9,365) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,265) | ✅ (1,260) | ✅ (1,260) | ✅ (1,261) | ✅ (1,262) | ✅ (1,264) | ✅ (1,264) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (75) | ✅ (74) | ✅ (74) | ✅ (69) | ✅ (74) | ✅ (76) | ✅ (76) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,327) | ✅ (15,358) | ✅ (15,370) | ✅ (15,364) | ✅ (15,370) | ✅ (15,420) | ✅ (15,429) |
| `PersonalEffects/AtasunOptik` | ✅ (167) | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (170) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (222) | ✅ (224) | ✅ (223) | ✅ (222) | ✅ (226) | ✅ (223) | ✅ (210) |
| `PersonalEffects/Derimod` | ✅ (536) | ✅ (531) | ✅ (530) | ✅ (521) | ✅ (534) | ✅ (531) | ✅ (531) |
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
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-16)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `03_Clothing` | `Civil` | 10,281 | 9,251 | -1,030 | **-10.0%** | ⚠️ Partial Loss |

</details>
