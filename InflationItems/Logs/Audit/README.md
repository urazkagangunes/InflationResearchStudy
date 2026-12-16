# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-16` | **Updated At:** `2026-12-16 14:36:35` | **Overall Success:** `85/328` (**25.9%**) | **Total Items Collected:** `374,346`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-16) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-16`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.39%** today (`1d`), **+0.69%** this week (`7d`), **-0.92%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.00` (base `2026-11-24=100`) | **Cumulative:** `+1.00%` | **Month-to-Date (`2026-12`):** `+0.93%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-15` | Weekly (7d)<br>`vs 2026-12-09` | Monthly (30d)<br>`vs 2026-11-16` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.39%** | **+0.69%** | **-0.92%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.39% | +0.69% | -0.92% |
| **Simple Average** *(Carli — equal product weight)* | +0.17% | +0.29% | +0.64% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.00% | -0.00% | -0.20% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.39%** | **+0.49%** | N/A |
| **Matched Products** *(same item on both dates)* | 263,169 | 249,150 | 185,468 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 43.8% | 40.1% | 17.2% |
| **Subcategory Coverage** *(COICOP subcategories)* | 216/428 (50.5%) | 215/428 (50.2%) | 122/428 (28.5%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 2.2% Up · 🔻 1.6% Down · ➖ 96.2% Same | 🔺 7.3% Up · 🔻 4.7% Down · ➖ 88.0% Same | 🔺 12.1% Up · 🔻 8.4% Down · ➖ 79.5% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 2/24 | **+0.01%**<br><sub>84.3% wt · 72/130 subcats</sub> | **+1.31%**<br><sub>69.3% wt · 71/130 subcats</sub> | N/A<br><sub>0.0% wt · 0/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **+0.16%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.44%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.88%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **+1.72%**<br><sub>20.7% wt · 2/14 subcats</sub> | **+1.03%**<br><sub>20.7% wt · 2/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 2/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.11%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.28%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 1/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/30 | **+0.03%**<br><sub>42.9% wt · 5/11 subcats</sub> | **+0.08%**<br><sub>42.9% wt · 5/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | **+0.56%**<br><sub>52.9% wt · 15/30 subcats</sub> | **+0.16%**<br><sub>52.9% wt · 15/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 0/9 | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.05%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.16%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.36%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 2 / 24 | 8.3% | 15,000 rows | 🔴 **Critical Missing** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 142,358 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 2 / 32 | 6.2% | 37,610 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 20 | 5.0% | 51 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 1 / 36 | 2.8% | 23,226 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 30 | 3.3% | 8,323 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 28,695 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 0 / 9 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 115,374 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (2/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,595) | ✅ (8,606) | ✅ (8,608) | ✅ (8,608) | ✅ (8,608) | ❌ MISSING | ❌ MISSING |
| `Arden` | ✅ (3,571) | ✅ (3,572) | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ❌ MISSING | ❌ MISSING |
| `Basdas` | ✅ (2,695) | ✅ (2,684) | ✅ (2,698) | ✅ (2,682) | ✅ (2,680) | ❌ MISSING | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING |
| `BizimMarket` | ✅ (1,591) | ✅ (1,577) | ✅ (1,560) | ✅ (1,595) | ✅ (1,578) | ❌ MISSING | ❌ MISSING |
| `Cagri` | ✅ (7,025) | ✅ (7,073) | ✅ (7,069) | ✅ (7,074) | ✅ (7,066) | ❌ MISSING | ❌ MISSING |
| `CarrefourSA` | ✅ (5,010) | ✅ (4,987) | ✅ (3,937) | ✅ (4,808) | ✅ (4,903) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (6,285) | ✅ (6,371) | ✅ (6,213) | ✅ (6,227) | ✅ (6,230) | ✅ (4,203) | ✅ (3,845) |
| `Gurmar` | ✅ (3,388) | ✅ (3,389) | ✅ (3,396) | ✅ (3,396) | ✅ (3,323) | ❌ MISSING | ❌ MISSING |
| `Hakmar` | ✅ (1,152) | ✅ (1,153) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,783) | ✅ (4,782) | ✅ (4,848) | ✅ (4,863) | ✅ (4,823) | ❌ MISSING | ❌ MISSING |
| `HappyCenter` | ✅ (5,967) | ✅ (5,967) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,686) | ✅ (2,692) | ✅ (2,690) | ✅ (2,681) | ✅ (2,675) | ❌ MISSING | ❌ MISSING |
| `Kale` | ✅ (3,296) | ✅ (3,299) | ✅ (3,304) | ✅ (3,305) | ✅ (3,306) | ❌ MISSING | ❌ MISSING |
| `Kim` | ✅ (2,177) | ✅ (2,196) | ✅ (2,200) | ✅ (2,201) | ✅ (2,165) | ❌ MISSING | ❌ MISSING |
| `Macrocenter` | ✅ (7,939) | ✅ (7,853) | ✅ (8,089) | ✅ (8,242) | ✅ (7,739) | ❌ MISSING | ❌ MISSING |
| `Marketzade` | ✅ (2,785) | ✅ (2,774) | ✅ (2,774) | ✅ (2,774) | ✅ (2,770) | ❌ MISSING | ❌ MISSING |
| `Migros` | ✅ (7,849) | ✅ (7,913) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,320) | ✅ (5,342) | ✅ (5,386) | ✅ (5,416) | ✅ (5,370) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (11,140) | ✅ (11,157) | ✅ (11,143) | ✅ (11,150) | ✅ (11,159) | ✅ (11,154) | ✅ (11,155) |
| `Sariyer` | ✅ (6,242) | ✅ (6,220) | ✅ (6,332) | ✅ (6,308) | ✅ (6,261) | ❌ MISSING | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ❌ MISSING |
| `sehzade` | ✅ (8,054) | ✅ (8,083) | ✅ (8,115) | ✅ (8,069) | ✅ (8,024) | ❌ MISSING | ❌ MISSING |
| `sok_market` | ✅ (1,698) | ✅ (1,698) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ❌ MISSING | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ❌ MISSING | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `BirGun` | ✅ (566) | ❌ MISSING | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ✅ (96) | ❌ MISSING | ✅ (96) | ✅ (96) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ✅ (507) | ❌ MISSING | ✅ (507) | ✅ (507) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ✅ (590) | ❌ MISSING | ✅ (590) | ✅ (659) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ✅ (142) | ❌ MISSING | ✅ (142) | ✅ (142) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ❌ MISSING | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ❌ MISSING | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TekelList` | ✅ (848) | ❌ MISSING | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ✅ (52) | ❌ MISSING | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,404) | ✅ (3,452) | ✅ (3,457) | ✅ (3,482) | ✅ (3,475) | ✅ (3,488) | ✅ (3,510) |
| `Avva` | ✅ (1,607) | ✅ (1,606) | ✅ (1,609) | ✅ (1,630) | ✅ (1,604) | ✅ (1,604) | ✅ (1,604) |
| `Bershka/ProductData` | ✅ (5,595) | ✅ (5,660) | ✅ (5,633) | ✅ (5,640) | ✅ (5,632) | ✅ (5,640) | ✅ (5,649) |
| `Civil` | ✅ (10,333) | ✅ (10,323) | ✅ (10,288) | ✅ (10,319) | ✅ (10,225) | ✅ (10,307) | ✅ (10,281) |
| `Colins` | ✅ (5,691) | ✅ (5,753) | ✅ (5,798) | ✅ (5,771) | ✅ (5,734) | ✅ (5,771) | ✅ (5,743) |
| `Defacto` | ✅ (8,622) | ✅ (8,353) | ✅ (8,588) | ✅ (8,606) | ✅ (8,448) | ✅ (8,609) | ✅ (8,755) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,514) | ✅ (18,443) | ✅ (18,590) | ✅ (18,673) | ✅ (18,786) | ✅ (18,642) | ✅ (16,703) |
| `Koton` | ✅ (28,560) | ✅ (28,519) | ✅ (28,715) | ✅ (28,691) | ✅ (28,274) | ✅ (28,346) | ✅ (28,224) |
| `LCWaikiki` | ✅ (18,265) | ✅ (18,345) | ✅ (18,303) | ✅ (18,187) | ✅ (18,126) | ✅ (18,389) | ✅ (18,340) |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) |
| `Lufian` | ✅ (2,478) | ✅ (2,477) | ✅ (2,537) | ✅ (2,564) | ✅ (2,536) | ✅ (2,591) | ✅ (2,614) |
| `Mudo` | ✅ (1,668) | ✅ (1,841) | ✅ (1,636) | ✅ (1,839) | ✅ (1,627) | ✅ (1,954) | ✅ (2,112) |
| `Pazarama` | ✅ (6,547) | ✅ (6,579) | ✅ (6,588) | ✅ (6,604) | ✅ (6,624) | ✅ (6,590) | ✅ (6,634) |
| `PullandBear` | ✅ (2,457) | ✅ (2,474) | ✅ (2,463) | ✅ (2,470) | ✅ (2,444) | ✅ (2,500) | ✅ (2,534) |
| `Stradivarius` | ✅ (3,930) | ✅ (3,966) | ✅ (3,995) | ✅ (3,806) | ✅ (3,813) | ✅ (4,002) | ✅ (3,980) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,294) | ✅ (7,298) | ✅ (7,296) | ✅ (7,279) | ✅ (7,261) | ✅ (7,256) | ✅ (7,274) |
| `Zara` | ✅ (7,263) | ✅ (7,262) | ✅ (7,276) | ✅ (7,243) | ✅ (7,245) | ✅ (7,286) | ✅ (7,274) |
| `adL` | ✅ (2,801) | ✅ (2,800) | ✅ (2,864) | ✅ (2,780) | ✅ (2,756) | ✅ (2,776) | ✅ (2,791) |
| `addax` | ✅ (1,609) | ✅ (1,713) | ✅ (1,663) | ✅ (1,663) | ✅ (1,663) | ✅ (1,650) | ✅ (1,636) |
| `beymenclub` | ✅ (1,868) | ✅ (1,873) | ✅ (1,865) | ✅ (1,859) | ✅ (1,843) | ✅ (1,842) | ✅ (1,841) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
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

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (2/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ❌ MISSING | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,560) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,347) | ❌ MISSING | ✅ (1,340) | ✅ (1,337) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ❌ MISSING | ✅ (299) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,079) | ❌ MISSING | ✅ (1,082) | ✅ (1,082) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (245) | ❌ MISSING | ✅ (245) | ✅ (244) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,356) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,638) | ❌ MISSING | ✅ (1,639) | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,311) | ❌ MISSING | ✅ (2,309) | ✅ (2,309) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,055) | ❌ MISSING | ✅ (19,057) | ✅ (19,060) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,159) | ❌ MISSING | ✅ (5,169) | ✅ (5,169) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,823) | ❌ MISSING | ✅ (1,926) | ✅ (1,939) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (674) | ❌ MISSING | ✅ (674) | ✅ (673) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,290) | ❌ MISSING | ✅ (8,294) | ✅ (8,285) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (909) | ✅ (910) | ✅ (909) | ✅ (907) | ✅ (904) | ✅ (905) | ✅ (905) |
| `HomeGoods/Armut` | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,445) | ❌ MISSING | ✅ (1,447) | ✅ (1,447) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (993) | ❌ MISSING | ✅ (981) | ✅ (1,013) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,723) | ❌ MISSING | ✅ (4,791) | ✅ (4,842) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (19,828) | ❌ MISSING | ✅ (19,938) | ✅ (19,938) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,302) | ❌ MISSING | ✅ (1,302) | ✅ (1,302) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (19,553) | ❌ MISSING | ✅ (19,923) | ✅ (19,442) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (2,133) | ❌ MISSING | ✅ (1,956) | ✅ (1,733) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,799) | ❌ MISSING | ✅ (3,799) | ✅ (3,768) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (488) | ❌ MISSING | ✅ (491) | ✅ (486) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ❌ MISSING | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (546) | ❌ MISSING | ✅ (549) | ✅ (543) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (310) | ❌ MISSING | ✅ (315) | ✅ (315) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (25,996) | ❌ MISSING | ✅ (26,576) | ✅ (26,576) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,395) | ❌ MISSING | ✅ (3,394) | ✅ (3,395) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (36,571) | ✅ (36,561) | ✅ (36,591) | ✅ (36,609) | ✅ (36,650) | ✅ (36,670) | ✅ (36,705) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ❌ MISSING | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ✅ (560) | ❌ MISSING | ✅ (560) | ✅ (560) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (47) | ✅ (47) | ✅ (47) | ✅ (48) | ✅ (48) | ✅ (51) | ✅ (51) |
| `GozumOptik` | ✅ (31) | ❌ MISSING | ✅ (31) | ✅ (31) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,762) | ❌ MISSING | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ✅ (135) | ❌ MISSING | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ✅ (177) | ❌ MISSING | ✅ (177) | ✅ (177) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ✅ (103) | ❌ MISSING | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Lensci` | ✅ (63) | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ✅ (683) | ❌ MISSING | ✅ (799) | ✅ (799) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Poylin` | ✅ (157) | ❌ MISSING | ✅ (158) | ✅ (158) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ido_org` | ✅ (294) | ❌ MISSING | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (1/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (23,201) | ✅ (23,243) | ✅ (23,220) | ✅ (23,218) | ✅ (23,287) | ✅ (23,297) | ✅ (23,226) |
| `PublicTransportation/Boat` | ✅ (131) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (48) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (94) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (30) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (56) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (24) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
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
| `Pazarama` | ✅ (8,299) | ✅ (8,317) | ✅ (8,314) | ✅ (8,304) | ✅ (8,302) | ✅ (8,317) | ✅ (8,323) |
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


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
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
| `Pazarama` | ✅ (28,376) | ✅ (28,460) | ✅ (28,564) | ✅ (28,547) | ✅ (28,573) | ✅ (28,582) | ✅ (28,583) |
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


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Primary_Education` | ✅ (60) | ✅ (60) | ❌ MISSING | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |


</details>

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (165) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (484) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (144) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (23) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (53) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (492) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (453) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (41) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (134) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (101) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (54) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (106) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (89) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 12_Insurance — 7-Day CSV Matrix (0/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-10` | `2026-12-11` | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (494) | ✅ (454) | ✅ (495) | ✅ (507) | ✅ (490) | ✅ (464) | ✅ (492) |
| `Cosmetics/BeymenBeauty` | ✅ (19,529) | ✅ (19,467) | ✅ (19,329) | ✅ (19,311) | ✅ (19,225) | ✅ (19,382) | ✅ (19,382) |
| `Cosmetics/Dermoeczanem` | ✅ (11,290) | ✅ (11,295) | ✅ (11,295) | ✅ (11,295) | ✅ (11,295) | ✅ (11,306) | ✅ (11,305) |
| `Cosmetics/Dermomarket` | ✅ (12,475) | ✅ (12,460) | ✅ (12,481) | ✅ (12,431) | ✅ (12,298) | ✅ (12,317) | ✅ (12,230) |
| `Cosmetics/Eveshop` | ✅ (8,331) | ✅ (8,331) | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,389) |
| `Cosmetics/Flormar` | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (357) | ✅ (357) |
| `Cosmetics/GoldenRose` | ✅ (1,930) | ✅ (1,930) | ✅ (1,927) | ✅ (1,927) | ✅ (1,927) | ✅ (1,926) | ✅ (1,926) |
| `Cosmetics/Gratis` | ✅ (12,105) | ✅ (12,203) | ✅ (12,296) | ✅ (12,291) | ✅ (12,289) | ✅ (12,475) | ✅ (12,106) |
| `Cosmetics/Kozmela` | ✅ (8,171) | ✅ (8,194) | ✅ (8,194) | ✅ (8,194) | ✅ (8,193) | ✅ (8,157) | ✅ (8,176) |
| `Cosmetics/LOccitane` | ✅ (463) | ✅ (465) | ✅ (465) | ✅ (467) | ✅ (467) | ✅ (467) | ✅ (468) |
| `Cosmetics/M&S` | ✅ (81) | ✅ (80) | ✅ (85) | ✅ (83) | ✅ (85) | ✅ (88) | ✅ (88) |
| `Cosmetics/Pazarium` | ✅ (427) | ✅ (424) | ✅ (421) | ✅ (423) | ✅ (419) | ✅ (416) | ✅ (412) |
| `Cosmetics/Rossmann` | ✅ (9,349) | ✅ (9,375) | ✅ (9,366) | ✅ (9,344) | ✅ (9,332) | ✅ (9,365) | ✅ (9,372) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,265) | ✅ (1,265) | ✅ (1,260) | ✅ (1,260) | ✅ (1,261) | ✅ (1,262) | ✅ (1,264) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (75) | ✅ (75) | ✅ (74) | ✅ (74) | ✅ (69) | ✅ (74) | ✅ (76) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,241) | ✅ (15,327) | ✅ (15,358) | ✅ (15,370) | ✅ (15,364) | ✅ (15,370) | ✅ (15,420) |
| `PersonalEffects/AtasunOptik` | ✅ (168) | ✅ (167) | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (223) | ✅ (222) | ✅ (224) | ✅ (223) | ✅ (222) | ✅ (226) | ✅ (223) |
| `PersonalEffects/Derimod` | ✅ (536) | ✅ (536) | ✅ (531) | ✅ (530) | ✅ (521) | ✅ (534) | ✅ (531) |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-15)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `03_Clothing` | `H&M` | 18,642 | 16,703 | -1,939 | **-10.4%** | ⚠️ Partial Loss |

</details>
