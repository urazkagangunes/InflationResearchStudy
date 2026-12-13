# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-12` | **Updated At:** `2026-12-13 11:24:26` | **Overall Success:** `238/328` (**72.6%**) | **Total Items Collected:** `685,159`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-12) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-12`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.14%** today (`1d`), **-0.12%** this week (`7d`), **+0.38%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.28` (base `2026-11-24=100`) | **Cumulative:** `+0.28%` | **Month-to-Date (`2026-12`):** `+0.21%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-11` | Weekly (7d)<br>`vs 2026-12-05` | Monthly (30d)<br>`vs 2026-11-12` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.14%** | **-0.12%** | **+0.38%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.13% | -0.22% | +0.39% |
| **Simple Average** *(Carli — equal product weight)* | -0.02% | -0.16% | +1.06% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.01% | -0.11% | -0.11% |
| **Rent Only** *(Housing `0411`)* | +0.07% | +0.85% | +0.29% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.14%** | **-0.29%** | N/A |
| **Matched Products** *(same item on both dates)* | 509,629 | 479,977 | 406,462 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 93.2% | 93.5% | 83.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 394/428 (92.1%) | 394/428 (92.1%) | 360/428 (84.1%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.2% Up · 🔻 1.4% Down · ➖ 97.5% Same | 🔺 5.4% Up · 🔻 5.0% Down · ➖ 89.6% Same | 🔺 15.1% Up · 🔻 8.4% Down · ➖ 76.5% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 20/24 | **-0.47%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.79%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.09%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.58%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.10%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.08%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.82%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **+0.13%**<br><sub>80.0% wt · 3/14 subcats</sub> | **+0.43%**<br><sub>80.0% wt · 3/14 subcats</sub> | **+0.29%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 32/32 | **+0.12%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.45%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.14%**<br><sub>100.0% wt · 54/54 subcats</sub> |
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
| **`01_Food`** | 20 / 24 | 83.3% | 92,107 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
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

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (20/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) | ✅ (8,592) | ✅ (8,595) | ✅ (8,606) | ✅ (8,608) |
| `Arden` | ✅ (3,564) | ✅ (3,564) | ✅ (3,563) | ✅ (3,563) | ✅ (3,571) | ✅ (3,572) | ✅ (3,571) |
| `Basdas` | ✅ (2,764) | ✅ (2,667) | ✅ (2,668) | ✅ (2,695) | ✅ (2,695) | ✅ (2,684) | ✅ (2,698) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,582) | ✅ (1,566) | ✅ (1,555) | ✅ (1,543) | ✅ (1,591) | ✅ (1,577) | ✅ (1,560) |
| `Cagri` | ✅ (7,028) | ✅ (7,026) | ✅ (7,031) | ✅ (7,033) | ✅ (7,025) | ✅ (7,073) | ✅ (7,069) |
| `CarrefourSA` | ✅ (4,805) | ✅ (4,449) | ✅ (4,739) | ✅ (4,675) | ✅ (5,010) | ✅ (4,987) | ✅ (3,937) |
| `Getir` | ✅ (6,274) | ✅ (6,290) | ✅ (6,312) | ✅ (6,320) | ✅ (6,285) | ✅ (6,371) | ✅ (6,213) |
| `Gurmar` | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ✅ (3,300) | ✅ (3,388) | ✅ (3,389) | ✅ (3,396) |
| `Hakmar` | ✅ (1,142) | ✅ (1,153) | ✅ (1,153) | ✅ (1,153) | ✅ (1,152) | ✅ (1,153) | ❌ MISSING |
| `Hapeloglu` | ✅ (4,850) | ✅ (4,795) | ✅ (4,749) | ✅ (4,732) | ✅ (4,783) | ✅ (4,782) | ✅ (4,848) |
| `HappyCenter` | ✅ (5,945) | ✅ (5,964) | ✅ (5,964) | ✅ (5,964) | ✅ (5,967) | ✅ (5,967) | ❌ MISSING |
| `Ideal` | ❌ MISSING | ❌ MISSING | ✅ (2,704) | ✅ (2,693) | ✅ (2,686) | ✅ (2,692) | ✅ (2,690) |
| `Kale` | ✅ (3,295) | ✅ (3,301) | ✅ (3,300) | ✅ (3,285) | ✅ (3,296) | ✅ (3,299) | ✅ (3,304) |
| `Kim` | ✅ (2,169) | ✅ (2,134) | ✅ (2,155) | ✅ (2,172) | ✅ (2,177) | ✅ (2,196) | ✅ (2,200) |
| `Macrocenter` | ✅ (8,287) | ✅ (8,208) | ✅ (7,669) | ✅ (8,010) | ✅ (7,939) | ✅ (7,853) | ✅ (8,089) |
| `Marketzade` | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,774) | ✅ (2,774) |
| `Migros` | ✅ (7,624) | ✅ (2,903) | ✅ (2,903) | ✅ (2,903) | ✅ (7,849) | ✅ (7,913) | ❌ MISSING |
| `Mopas` | ✅ (5,540) | ✅ (5,466) | ✅ (5,476) | ✅ (5,227) | ✅ (5,320) | ✅ (5,342) | ✅ (5,386) |
| `Pazarama` | ✅ (11,173) | ✅ (11,174) | ✅ (11,151) | ✅ (11,140) | ✅ (11,140) | ✅ (11,157) | ✅ (11,143) |
| `Sariyer` | ✅ (6,271) | ✅ (6,208) | ✅ (6,230) | ✅ (6,282) | ✅ (6,242) | ✅ (6,220) | ✅ (6,332) |
| `Tarım Kredi Kooperatif` | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `sehzade` | ✅ (7,999) | ✅ (7,922) | ✅ (7,978) | ✅ (8,029) | ✅ (8,054) | ✅ (8,083) | ✅ (8,115) |
| `sok_market` | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,698) | ✅ (1,698) | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING | ✅ (566) |
| `Butikicki` | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ❌ MISSING | ✅ (96) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) |
| `IyiSarap` | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ❌ MISSING | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) |
| `KarekodMigros` | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING | ✅ (590) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING | ✅ (142) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) |
| `TekelList` | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ❌ MISSING | ✅ (848) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,397) | ✅ (3,379) | ✅ (3,319) | ✅ (3,310) | ✅ (3,404) | ✅ (3,452) | ✅ (3,457) |
| `Avva` | ✅ (1,564) | ✅ (1,555) | ✅ (1,560) | ✅ (1,564) | ✅ (1,607) | ✅ (1,606) | ✅ (1,609) |
| `Bershka/ProductData` | ✅ (5,619) | ✅ (5,583) | ✅ (5,570) | ✅ (5,579) | ✅ (5,595) | ✅ (5,660) | ✅ (5,633) |
| `Civil` | ✅ (10,326) | ✅ (10,220) | ✅ (10,326) | ✅ (10,312) | ✅ (10,333) | ✅ (10,323) | ✅ (10,288) |
| `Colins` | ✅ (5,734) | ✅ (5,734) | ✅ (5,670) | ✅ (5,591) | ✅ (5,691) | ✅ (5,753) | ✅ (5,798) |
| `Defacto` | ✅ (8,610) | ✅ (10,653) | ✅ (8,511) | ✅ (8,564) | ✅ (8,622) | ✅ (8,353) | ✅ (8,588) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,546) | ✅ (18,686) | ✅ (18,746) | ✅ (18,462) | ✅ (18,514) | ✅ (18,443) | ✅ (18,590) |
| `Koton` | ✅ (28,104) | ✅ (27,418) | ✅ (27,277) | ✅ (27,319) | ✅ (28,560) | ✅ (28,519) | ✅ (28,715) |
| `LCWaikiki` | ✅ (18,316) | ✅ (18,245) | ✅ (18,249) | ✅ (18,288) | ✅ (18,265) | ✅ (18,345) | ✅ (18,303) |
| `Loft` | ✅ (4,820) | ✅ (4,820) | ✅ (4,796) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) |
| `Lufian` | ✅ (2,772) | ✅ (2,747) | ✅ (2,753) | ✅ (2,722) | ✅ (2,478) | ✅ (2,477) | ✅ (2,537) |
| `Mudo` | ✅ (1,898) | ✅ (1,957) | ✅ (1,757) | ✅ (1,922) | ✅ (1,668) | ✅ (1,841) | ✅ (1,636) |
| `Pazarama` | ✅ (6,606) | ✅ (6,585) | ✅ (6,586) | ✅ (6,561) | ✅ (6,547) | ✅ (6,579) | ✅ (6,588) |
| `PullandBear` | ✅ (2,566) | ✅ (2,412) | ✅ (2,410) | ✅ (2,431) | ✅ (2,457) | ✅ (2,474) | ✅ (2,463) |
| `Stradivarius` | ✅ (3,771) | ✅ (3,740) | ✅ (3,804) | ✅ (3,828) | ✅ (3,930) | ✅ (3,966) | ✅ (3,995) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,314) | ✅ (7,287) | ✅ (7,294) | ✅ (7,304) | ✅ (7,294) | ✅ (7,298) | ✅ (7,296) |
| `Zara` | ✅ (7,246) | ✅ (7,262) | ✅ (7,259) | ✅ (7,275) | ✅ (7,263) | ✅ (7,262) | ✅ (7,276) |
| `adL` | ✅ (2,747) | ✅ (2,717) | ✅ (2,758) | ✅ (2,806) | ✅ (2,801) | ✅ (2,800) | ✅ (2,864) |
| `addax` | ✅ (1,639) | ✅ (1,639) | ✅ (1,608) | ✅ (1,618) | ✅ (1,609) | ✅ (1,713) | ✅ (1,663) |
| `beymenclub` | ✅ (1,874) | ✅ (1,869) | ✅ (1,867) | ✅ (1,870) | ✅ (1,868) | ✅ (1,873) | ✅ (1,865) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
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


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ✅ (31,298) | ✅ (31,532) | ✅ (31,560) | ❌ MISSING | ✅ (31,063) |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,344) | ✅ (1,343) | ✅ (1,344) | ✅ (1,342) | ✅ (1,347) | ❌ MISSING | ✅ (1,340) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,078) | ✅ (1,078) | ✅ (1,079) | ✅ (1,079) | ✅ (1,079) | ❌ MISSING | ✅ (1,082) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (243) | ✅ (243) | ✅ (245) | ✅ (244) | ✅ (245) | ❌ MISSING | ✅ (245) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,227) | ✅ (6,295) | ✅ (6,317) | ✅ (6,247) | ✅ (6,356) | ❌ MISSING | ✅ (6,484) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,615) | ✅ (1,615) | ✅ (1,638) | ✅ (1,638) | ✅ (1,638) | ❌ MISSING | ✅ (1,639) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,313) | ✅ (2,313) | ✅ (2,314) | ✅ (2,313) | ✅ (2,311) | ❌ MISSING | ✅ (2,309) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,052) | ✅ (19,052) | ✅ (19,052) | ✅ (19,047) | ✅ (19,055) | ❌ MISSING | ✅ (19,057) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,174) | ✅ (5,174) | ✅ (5,161) | ✅ (5,160) | ✅ (5,159) | ❌ MISSING | ✅ (5,169) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,706) | ✅ (1,706) | ✅ (1,705) | ✅ (1,711) | ✅ (1,823) | ❌ MISSING | ✅ (1,926) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (673) | ✅ (673) | ✅ (674) | ✅ (674) | ✅ (674) | ❌ MISSING | ✅ (674) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,322) | ✅ (8,316) | ✅ (8,307) | ✅ (8,300) | ✅ (8,290) | ❌ MISSING | ✅ (8,294) |
| `Getir` | ✅ (903) | ✅ (900) | ✅ (906) | ✅ (908) | ✅ (909) | ✅ (910) | ✅ (909) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,450) | ✅ (1,450) | ✅ (1,488) | ✅ (1,446) | ✅ (1,445) | ❌ MISSING | ✅ (1,447) |
| `HomeGoods/Chakra` | ✅ (1,106) | ✅ (1,092) | ✅ (1,037) | ✅ (1,019) | ✅ (993) | ❌ MISSING | ✅ (981) |
| `HomeGoods/EnglishHome` | ✅ (4,756) | ✅ (4,741) | ✅ (4,632) | ✅ (5,004) | ✅ (4,723) | ❌ MISSING | ✅ (4,791) |
| `HomeGoods/Ikea` | ✅ (19,855) | ✅ (19,855) | ✅ (19,869) | ✅ (19,827) | ✅ (19,828) | ❌ MISSING | ✅ (19,938) |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ❌ MISSING | ✅ (1,302) |
| `HomeGoods/Karaca` | ✅ (19,893) | ✅ (19,765) | ✅ (19,626) | ✅ (19,393) | ✅ (19,553) | ❌ MISSING | ✅ (19,923) |
| `HomeGoods/LCW Home` | ✅ (2,105) | ✅ (1,944) | ✅ (2,059) | ✅ (2,002) | ✅ (2,133) | ❌ MISSING | ✅ (1,956) |
| `HomeGoods/MadameCoco` | ✅ (3,892) | ✅ (3,731) | ✅ (3,779) | ✅ (3,798) | ✅ (3,799) | ❌ MISSING | ✅ (3,799) |
| `HomeGoods/MediaMarkt` | ✅ (483) | ✅ (478) | ✅ (482) | ✅ (480) | ✅ (488) | ❌ MISSING | ✅ (491) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (554) | ✅ (548) | ✅ (527) | ✅ (537) | ✅ (546) | ❌ MISSING | ✅ (549) |
| `HomeGoods/Vestel` | ✅ (306) | ✅ (306) | ✅ (306) | ✅ (308) | ✅ (310) | ❌ MISSING | ✅ (315) |
| `HomeGoods/Vivense` | ✅ (25,869) | ✅ (25,864) | ✅ (26,120) | ✅ (25,998) | ✅ (25,996) | ❌ MISSING | ✅ (26,576) |
| `HomeGoods/jysk` | ✅ (3,466) | ✅ (3,463) | ✅ (3,460) | ✅ (3,443) | ✅ (3,395) | ❌ MISSING | ✅ (3,394) |
| `Pazarama` | ✅ (36,553) | ✅ (36,608) | ✅ (36,596) | ✅ (36,565) | ✅ (36,571) | ✅ (36,561) | ✅ (36,591) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) |
| `Baymedikal` | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ❌ MISSING | ✅ (560) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Getir` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (47) | ✅ (47) | ✅ (47) | ✅ (47) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ❌ MISSING | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ✅ (7,762) |
| `LensMarket` | ✅ (136) | ✅ (136) | ✅ (136) | ✅ (135) | ✅ (135) | ❌ MISSING | ✅ (135) |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (177) | ✅ (177) | ✅ (177) | ❌ MISSING | ✅ (177) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING | ✅ (103) |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) |
| `Medikalcim` | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ❌ MISSING | ✅ (799) |
| `Poylin` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (157) | ❌ MISSING | ✅ (158) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING | ✅ (246) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (23,137) | ✅ (23,141) | ✅ (23,193) | ✅ (23,171) | ✅ (23,201) | ✅ (23,243) | ✅ (23,220) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (55) | ✅ (42) | ✅ (36) | ✅ (39) | ✅ (30) | ❌ MISSING | ✅ (36) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (14) | ✅ (4) | ✅ (4) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (13) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (37) | ✅ (44) | ❌ MISSING | ✅ (42) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (4) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (63) | ❌ MISSING | ✅ (63) |
| `VehiclePrices/Arabam` | ✅ (47) | ✅ (50) | ✅ (50) | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (46) |
| `VehiclePrices/Decathlon` | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ❌ MISSING | ✅ (95) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) |
| `VehiclePrices/Renault` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ✅ (24) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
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
| `Pazarama` | ✅ (8,285) | ✅ (8,311) | ✅ (8,311) | ✅ (8,305) | ✅ (8,299) | ✅ (8,317) | ✅ (8,314) |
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


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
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
| `Getir` | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (112) | ✅ (112) | ✅ (112) |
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
| `Pazarama` | ✅ (28,234) | ✅ (28,252) | ✅ (28,297) | ✅ (28,349) | ✅ (28,376) | ✅ (28,460) | ✅ (28,564) |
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


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Primary_Education` | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (153) | ✅ (156) | ✅ (161) | ✅ (156) | ✅ (165) | ❌ MISSING | ✅ (173) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (482) | ✅ (480) | ✅ (483) | ✅ (477) | ✅ (484) | ❌ MISSING | ✅ (486) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (133) | ✅ (139) | ✅ (143) | ✅ (138) | ✅ (144) | ❌ MISSING | ✅ (156) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (22) | ✅ (21) | ✅ (22) | ✅ (22) | ✅ (23) | ❌ MISSING | ✅ (26) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (16) | ✅ (17) | ✅ (18) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (55) | ✅ (55) | ✅ (56) | ✅ (58) | ✅ (53) | ❌ MISSING | ✅ (57) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (491) | ✅ (492) | ✅ (490) | ✅ (488) | ✅ (492) | ❌ MISSING | ✅ (491) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (436) | ✅ (445) | ✅ (448) | ✅ (439) | ✅ (453) | ❌ MISSING | ✅ (484) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (37) | ✅ (40) | ✅ (42) | ✅ (39) | ✅ (41) | ❌ MISSING | ✅ (42) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (117) | ✅ (126) | ✅ (129) | ✅ (124) | ✅ (134) | ❌ MISSING | ✅ (146) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) |
| `Restaurants/Burger King` | ✅ (101) | ✅ (101) | ✅ (101) | ✅ (100) | ✅ (101) | ❌ MISSING | ✅ (94) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (18) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (51) | ✅ (53) | ✅ (51) | ✅ (48) | ✅ (54) | ❌ MISSING | ✅ (51) |
| `Restaurants/Starbucks` | ✅ (100) | ✅ (105) | ✅ (112) | ✅ (107) | ✅ (106) | ❌ MISSING | ✅ (103) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (89) | ✅ (88) | ✅ (88) | ✅ (88) | ✅ (89) | ❌ MISSING | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (5/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (491) | ✅ (493) | ✅ (491) | ✅ (498) | ✅ (494) | ✅ (454) | ✅ (495) |
| `Cosmetics/BeymenBeauty` | ✅ (19,389) | ✅ (19,323) | ✅ (19,297) | ✅ (19,492) | ✅ (19,529) | ✅ (19,467) | ✅ (19,329) |
| `Cosmetics/Dermoeczanem` | ✅ (11,283) | ✅ (11,283) | ✅ (11,282) | ✅ (11,288) | ✅ (11,290) | ✅ (11,295) | ✅ (11,295) |
| `Cosmetics/Dermomarket` | ✅ (12,685) | ✅ (12,545) | ✅ (12,575) | ✅ (12,552) | ✅ (12,475) | ✅ (12,460) | ✅ (12,481) |
| `Cosmetics/Eveshop` | ✅ (8,329) | ✅ (8,329) | ✅ (8,331) | ✅ (8,331) | ✅ (8,331) | ✅ (8,331) | ✅ (8,343) |
| `Cosmetics/Flormar` | ✅ (357) | ✅ (357) | ✅ (359) | ✅ (359) | ✅ (356) | ✅ (356) | ✅ (356) |
| `Cosmetics/GoldenRose` | ✅ (1,934) | ✅ (1,934) | ✅ (1,933) | ✅ (1,933) | ✅ (1,930) | ✅ (1,930) | ✅ (1,927) |
| `Cosmetics/Gratis` | ✅ (13,689) | ✅ (13,691) | ✅ (13,831) | ✅ (11,991) | ✅ (12,105) | ✅ (12,203) | ✅ (12,296) |
| `Cosmetics/Kozmela` | ✅ (8,341) | ✅ (8,341) | ✅ (8,333) | ✅ (8,321) | ✅ (8,171) | ✅ (8,194) | ✅ (8,194) |
| `Cosmetics/LOccitane` | ✅ (448) | ✅ (449) | ✅ (459) | ✅ (461) | ✅ (463) | ✅ (465) | ✅ (465) |
| `Cosmetics/M&S` | ✅ (79) | ✅ (78) | ✅ (81) | ✅ (82) | ✅ (81) | ✅ (80) | ✅ (85) |
| `Cosmetics/Pazarium` | ✅ (446) | ✅ (437) | ✅ (436) | ✅ (432) | ✅ (427) | ✅ (424) | ✅ (421) |
| `Cosmetics/Rossmann` | ✅ (9,252) | ✅ (9,244) | ✅ (9,290) | ✅ (9,311) | ✅ (9,349) | ✅ (9,375) | ✅ (9,366) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,262) | ✅ (1,260) | ✅ (1,260) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,260) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (75) | ✅ (75) | ✅ (75) | ✅ (74) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,241) | ✅ (15,236) | ✅ (15,229) | ✅ (15,253) | ✅ (15,241) | ✅ (15,327) | ✅ (15,358) |
| `PersonalEffects/AtasunOptik` | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (167) | ✅ (170) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (214) | ✅ (212) | ✅ (214) | ✅ (221) | ✅ (223) | ✅ (222) | ✅ (224) |
| `PersonalEffects/Derimod` | ✅ (532) | ✅ (530) | ✅ (518) | ✅ (553) | ✅ (536) | ✅ (536) | ✅ (531) |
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
