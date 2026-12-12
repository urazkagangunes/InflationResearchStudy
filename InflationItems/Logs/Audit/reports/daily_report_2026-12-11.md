# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-11` | **Updated At:** `2026-12-12 06:48:03` | **Overall Success:** `321/328` (**97.9%**) | **Total Items Collected:** `896,144`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-11) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-11`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.06%** today (`1d`), **-0.08%** this week (`7d`), **+0.56%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.48` (base `2026-11-24=100`) | **Cumulative:** `+0.48%` | **Month-to-Date (`2026-12`):** `+0.42%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-10` | Weekly (7d)<br>`vs 2026-12-04` | Monthly (30d)<br>`vs 2026-11-11` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.06%** | **-0.08%** | **+0.56%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.00% | +0.02% | +0.62% |
| **Simple Average** *(Carli — equal product weight)* | +0.05% | -0.11% | +1.11% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.07% | -0.09% | -0.03% |
| **Rent Only** *(Housing `0411`)* | -0.82% | -0.90% | -0.48% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.06%** | **-0.09%** | N/A |
| **Matched Products** *(same item on both dates)* | 702,781 | 656,682 | 558,024 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 99.7% | 99.3% | 95.4% |
| **Subcategory Coverage** *(COICOP subcategories)* | 423/428 (98.8%) | 421/428 (98.4%) | 409/428 (95.6%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 2.0% Up · 🔻 1.4% Down · ➖ 96.6% Same | 🔺 5.5% Up · 🔻 5.3% Down · ➖ 89.1% Same | 🔺 16.4% Up · 🔻 11.5% Down · ➖ 72.2% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 24/24 | **+0.11%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.13%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.77%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.58%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **-0.33%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-1.10%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-2.49%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 18/21 | **-0.47%**<br><sub>96.9% wt · 9/14 subcats</sub> | **-0.28%**<br><sub>96.9% wt · 9/14 subcats</sub> | **-0.13%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 32/32 | **-0.26%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.65%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.74%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 20/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.45%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 36/36 | **+0.46%**<br><sub>100.0% wt · 34/34 subcats</sub> | **-0.51%**<br><sub>97.8% wt · 32/34 subcats</sub> | **-0.59%**<br><sub>74.4% wt · 23/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 30/30 | **-0.00%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.07%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.73%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 31/31 | **+0.08%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.02%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.83%**<br><sub>100.0% wt · 30/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **-0.52%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.98%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.38%**<br><sub>100.0% wt · 17/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 6/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 7/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **-0.13%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.11%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.25%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 24 / 24 | 100.0% | 109,562 rows | 🟢 **Complete (100%)** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,981 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 143,596 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 18 / 21 | 85.7% | 572 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 32 / 32 | 100.0% | 215,992 rows | 🟢 **Complete (100%)** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 20 / 20 | 100.0% | 23,922 rows | 🟢 **Complete (100%)** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 36 / 36 | 100.0% | 44,998 rows | 🟢 **Complete (100%)** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 30 / 30 | 100.0% | 30,834 rows | 🟢 **Complete (100%)** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 31 / 31 | 100.0% | 200,270 rows | 🟢 **Complete (100%)** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,028 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 6 / 9 | 66.7% | 67 rows | 🟡 **Partial Success** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 115,613 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) | ✅ (8,592) | ✅ (8,595) | ✅ (8,606) |
| `Arden` | ✅ (3,364) | ✅ (3,564) | ✅ (3,564) | ✅ (3,563) | ✅ (3,563) | ✅ (3,571) | ✅ (3,572) |
| `Basdas` | ✅ (2,764) | ✅ (2,764) | ✅ (2,667) | ✅ (2,668) | ✅ (2,695) | ✅ (2,695) | ✅ (2,684) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,539) | ✅ (1,582) | ✅ (1,566) | ✅ (1,555) | ✅ (1,543) | ✅ (1,591) | ✅ (1,577) |
| `Cagri` | ✅ (7,033) | ✅ (7,028) | ✅ (7,026) | ✅ (7,031) | ✅ (7,033) | ✅ (7,025) | ✅ (7,073) |
| `CarrefourSA` | ✅ (4,779) | ✅ (4,805) | ✅ (4,449) | ✅ (4,739) | ✅ (4,675) | ✅ (5,010) | ✅ (4,987) |
| `Getir` | ✅ (6,280) | ✅ (6,274) | ✅ (6,290) | ✅ (6,312) | ✅ (6,320) | ✅ (6,285) | ✅ (6,371) |
| `Gurmar` | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ⚠️ EMPTY | ✅ (3,300) | ✅ (3,388) | ✅ (3,389) |
| `Hakmar` | ✅ (1,142) | ✅ (1,142) | ✅ (1,153) | ✅ (1,153) | ✅ (1,153) | ✅ (1,152) | ✅ (1,153) |
| `Hapeloglu` | ✅ (4,876) | ✅ (4,850) | ✅ (4,795) | ✅ (4,749) | ✅ (4,732) | ✅ (4,783) | ✅ (4,782) |
| `HappyCenter` | ✅ (5,945) | ✅ (5,945) | ✅ (5,964) | ✅ (5,964) | ✅ (5,964) | ✅ (5,967) | ✅ (5,967) |
| `Ideal` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,704) | ✅ (2,693) | ✅ (2,686) | ✅ (2,692) |
| `Kale` | ✅ (3,308) | ✅ (3,295) | ✅ (3,301) | ✅ (3,300) | ✅ (3,285) | ✅ (3,296) | ✅ (3,299) |
| `Kim` | ✅ (2,193) | ✅ (2,169) | ✅ (2,134) | ✅ (2,155) | ✅ (2,172) | ✅ (2,177) | ✅ (2,196) |
| `Macrocenter` | ✅ (7,823) | ✅ (8,287) | ✅ (8,208) | ✅ (7,669) | ✅ (8,010) | ✅ (7,939) | ✅ (7,853) |
| `Marketzade` | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,785) | ✅ (2,774) |
| `Migros` | ✅ (7,624) | ✅ (7,624) | ✅ (2,903) | ✅ (2,903) | ✅ (2,903) | ✅ (7,849) | ✅ (7,913) |
| `Mopas` | ✅ (5,515) | ✅ (5,540) | ✅ (5,466) | ✅ (5,476) | ✅ (5,227) | ✅ (5,320) | ✅ (5,342) |
| `Pazarama` | ✅ (11,169) | ✅ (11,173) | ✅ (11,174) | ✅ (11,151) | ✅ (11,140) | ✅ (11,140) | ✅ (11,157) |
| `Sariyer` | ✅ (6,286) | ✅ (6,271) | ✅ (6,208) | ✅ (6,230) | ✅ (6,282) | ✅ (6,242) | ✅ (6,220) |
| `Tarım Kredi Kooperatif` | ✅ (87) | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) |
| `sehzade` | ✅ (9,146) | ✅ (7,999) | ✅ (7,922) | ✅ (7,978) | ✅ (8,029) | ✅ (8,054) | ✅ (8,083) |
| `sok_market` | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,698) | ✅ (1,698) |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (97) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,383) | ✅ (3,397) | ✅ (3,379) | ✅ (3,319) | ✅ (3,310) | ✅ (3,404) | ✅ (3,452) |
| `Avva` | ✅ (1,575) | ✅ (1,564) | ✅ (1,555) | ✅ (1,560) | ✅ (1,564) | ✅ (1,607) | ✅ (1,606) |
| `Bershka/ProductData` | ✅ (5,603) | ✅ (5,619) | ✅ (5,583) | ✅ (5,570) | ✅ (5,579) | ✅ (5,595) | ✅ (5,660) |
| `Civil` | ✅ (10,387) | ✅ (10,326) | ✅ (10,220) | ✅ (10,326) | ✅ (10,312) | ✅ (10,333) | ✅ (10,323) |
| `Colins` | ✅ (5,754) | ✅ (5,734) | ✅ (5,734) | ✅ (5,670) | ✅ (5,591) | ✅ (5,691) | ✅ (5,753) |
| `Defacto` | ✅ (8,390) | ✅ (8,610) | ✅ (10,653) | ✅ (8,511) | ✅ (8,564) | ✅ (8,622) | ✅ (8,353) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,534) | ✅ (18,546) | ✅ (18,686) | ✅ (18,746) | ✅ (18,462) | ✅ (18,514) | ✅ (18,443) |
| `Koton` | ✅ (27,610) | ✅ (28,104) | ✅ (27,418) | ✅ (27,277) | ✅ (27,319) | ✅ (28,560) | ✅ (28,519) |
| `LCWaikiki` | ✅ (18,394) | ✅ (18,316) | ✅ (18,245) | ✅ (18,249) | ✅ (18,288) | ✅ (18,265) | ✅ (18,345) |
| `Loft` | ✅ (4,827) | ✅ (4,820) | ✅ (4,820) | ✅ (4,796) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) |
| `Lufian` | ✅ (2,772) | ✅ (2,772) | ✅ (2,747) | ✅ (2,753) | ✅ (2,722) | ✅ (2,478) | ✅ (2,477) |
| `Mudo` | ✅ (2,038) | ✅ (1,898) | ✅ (1,957) | ✅ (1,757) | ✅ (1,922) | ✅ (1,668) | ✅ (1,841) |
| `Pazarama` | ✅ (6,586) | ✅ (6,606) | ✅ (6,585) | ✅ (6,586) | ✅ (6,561) | ✅ (6,547) | ✅ (6,579) |
| `PullandBear` | ✅ (2,575) | ✅ (2,566) | ✅ (2,412) | ✅ (2,410) | ✅ (2,431) | ✅ (2,457) | ✅ (2,474) |
| `Stradivarius` | ✅ (3,852) | ✅ (3,771) | ✅ (3,740) | ✅ (3,804) | ✅ (3,828) | ✅ (3,930) | ✅ (3,966) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,294) | ✅ (7,314) | ✅ (7,287) | ✅ (7,294) | ✅ (7,304) | ✅ (7,294) | ✅ (7,298) |
| `Zara` | ✅ (7,203) | ✅ (7,246) | ✅ (7,262) | ✅ (7,259) | ✅ (7,275) | ✅ (7,263) | ✅ (7,262) |
| `adL` | ✅ (2,799) | ✅ (2,747) | ✅ (2,717) | ✅ (2,758) | ✅ (2,806) | ✅ (2,801) | ✅ (2,800) |
| `addax` | ✅ (1,636) | ✅ (1,639) | ✅ (1,639) | ✅ (1,608) | ✅ (1,618) | ✅ (1,609) | ✅ (1,713) |
| `beymenclub` | ✅ (1,876) | ✅ (1,874) | ✅ (1,869) | ✅ (1,867) | ✅ (1,870) | ✅ (1,868) | ✅ (1,873) |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (18/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Armut` | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `Aygaz` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `EPDK` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `ISKI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `IZSU` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milangaz` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `Mogaz` | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) |
| `Odunal` | ❌ MISSING | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `Tetik` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (32/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,398) | ❌ MISSING | ❌ MISSING | ✅ (31,298) | ✅ (31,532) | ✅ (31,560) | ✅ (31,402) |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,343) | ✅ (1,344) | ✅ (1,343) | ✅ (1,344) | ✅ (1,342) | ✅ (1,347) | ✅ (1,342) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,075) | ✅ (1,078) | ✅ (1,078) | ✅ (1,079) | ✅ (1,079) | ✅ (1,079) | ✅ (1,079) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (245) | ✅ (243) | ✅ (243) | ✅ (245) | ✅ (244) | ✅ (245) | ✅ (245) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (3,409) | ✅ (6,227) | ✅ (6,295) | ✅ (6,317) | ✅ (6,247) | ✅ (6,356) | ✅ (6,351) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,610) | ✅ (1,615) | ✅ (1,615) | ✅ (1,638) | ✅ (1,638) | ✅ (1,638) | ✅ (1,638) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,312) | ✅ (2,313) | ✅ (2,313) | ✅ (2,314) | ✅ (2,313) | ✅ (2,311) | ✅ (2,309) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,053) | ✅ (19,052) | ✅ (19,052) | ✅ (19,052) | ✅ (19,047) | ✅ (19,055) | ✅ (19,058) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,171) | ✅ (5,174) | ✅ (5,174) | ✅ (5,161) | ✅ (5,160) | ✅ (5,159) | ✅ (5,170) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,706) | ✅ (1,706) | ✅ (1,706) | ✅ (1,705) | ✅ (1,711) | ✅ (1,823) | ✅ (1,860) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (673) | ✅ (673) | ✅ (673) | ✅ (674) | ✅ (674) | ✅ (674) | ✅ (655) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,334) | ✅ (8,322) | ✅ (8,316) | ✅ (8,307) | ✅ (8,300) | ✅ (8,290) | ✅ (8,284) |
| `Getir` | ✅ (903) | ✅ (903) | ✅ (900) | ✅ (906) | ✅ (908) | ✅ (909) | ✅ (910) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,450) | ✅ (1,450) | ✅ (1,450) | ✅ (1,488) | ✅ (1,446) | ✅ (1,445) | ✅ (1,447) |
| `HomeGoods/Chakra` | ✅ (1,123) | ✅ (1,106) | ✅ (1,092) | ✅ (1,037) | ✅ (1,019) | ✅ (993) | ✅ (980) |
| `HomeGoods/EnglishHome` | ✅ (4,808) | ✅ (4,756) | ✅ (4,741) | ✅ (4,632) | ✅ (5,004) | ✅ (4,723) | ✅ (4,684) |
| `HomeGoods/Ikea` | ✅ (19,855) | ✅ (19,855) | ✅ (19,855) | ✅ (19,869) | ✅ (19,827) | ✅ (19,828) | ✅ (19,828) |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) |
| `HomeGoods/Karaca` | ✅ (20,225) | ✅ (19,893) | ✅ (19,765) | ✅ (19,626) | ✅ (19,393) | ✅ (19,553) | ✅ (19,615) |
| `HomeGoods/LCW Home` | ✅ (2,338) | ✅ (2,105) | ✅ (1,944) | ✅ (2,059) | ✅ (2,002) | ✅ (2,133) | ✅ (2,275) |
| `HomeGoods/MadameCoco` | ✅ (3,881) | ✅ (3,892) | ✅ (3,731) | ✅ (3,779) | ✅ (3,798) | ✅ (3,799) | ✅ (3,795) |
| `HomeGoods/MediaMarkt` | ✅ (482) | ✅ (483) | ✅ (478) | ✅ (482) | ✅ (480) | ✅ (488) | ✅ (497) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (550) | ✅ (554) | ✅ (548) | ✅ (527) | ✅ (537) | ✅ (546) | ✅ (547) |
| `HomeGoods/Vestel` | ✅ (306) | ✅ (306) | ✅ (306) | ✅ (306) | ✅ (308) | ✅ (310) | ✅ (315) |
| `HomeGoods/Vivense` | ✅ (25,869) | ✅ (25,869) | ✅ (25,864) | ✅ (26,120) | ✅ (25,998) | ✅ (25,996) | ✅ (25,998) |
| `HomeGoods/jysk` | ✅ (3,454) | ✅ (3,466) | ✅ (3,463) | ✅ (3,460) | ✅ (3,443) | ✅ (3,395) | ✅ (3,404) |
| `Pazarama` | ✅ (36,522) | ✅ (36,553) | ✅ (36,608) | ✅ (36,596) | ✅ (36,565) | ✅ (36,571) | ✅ (36,561) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (20/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (47) | ✅ (47) | ✅ (47) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) |
| `LensMarket` | ✅ (136) | ✅ (136) | ✅ (136) | ✅ (136) | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (177) | ✅ (177) | ✅ (177) | ✅ (177) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) |
| `Poylin` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (157) | ✅ (157) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (36/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,133) | ✅ (23,137) | ✅ (23,141) | ✅ (23,193) | ✅ (23,171) | ✅ (23,201) | ✅ (23,243) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (49) | ✅ (55) | ✅ (42) | ✅ (36) | ✅ (39) | ✅ (30) | ✅ (41) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (5) | ✅ (14) | ✅ (4) | ✅ (4) | ✅ (14) | ✅ (14) | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (37) | ✅ (44) | ✅ (42) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (3) | ✅ (3) | ✅ (2) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (63) | ✅ (63) |
| `VehiclePrices/Arabam` | ✅ (50) | ✅ (47) | ✅ (50) | ✅ (50) | ✅ (48) | ✅ (48) | ✅ (46) |
| `VehiclePrices/Decathlon` | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) |
| `VehiclePrices/Renault` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (30/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Apple` | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Beymen` | ❌ MISSING | ✅ (11,972) | ✅ (11,947) | ✅ (11,954) | ✅ (11,953) | ✅ (12,096) | ✅ (12,101) |
| `DR` | ❌ MISSING | ✅ (1,633) | ✅ (1,635) | ✅ (1,624) | ✅ (1,625) | ✅ (1,652) | ✅ (1,648) |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `GAIN` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) |
| `HBOMax` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `Huawei` | ❌ MISSING | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (582) |
| `Kablonet` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MUBI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Milleni` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `NetGSM` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Netflix` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (8,293) | ✅ (8,285) | ✅ (8,311) | ✅ (8,311) | ✅ (8,305) | ✅ (8,299) | ✅ (8,317) |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,288) | ✅ (1,287) | ✅ (1,287) | ✅ (1,286) | ✅ (1,285) | ✅ (1,284) |
| `Samsung` | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) |
| `Spotify` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Superonline` | ❌ MISSING | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (142) | ✅ (142) |
| `TVPlus` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Tabii` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Tivibu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `TurkNet` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ✅ (421) | ✅ (421) | ✅ (421) | ✅ (421) | ✅ (421) | ✅ (421) |
| `Turkcell` | ❌ MISSING | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (229) | ✅ (229) | ✅ (229) |
| `Vodafone` | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) |
| `Xiaomi` | ❌ MISSING | ✅ (548) | ✅ (550) | ✅ (548) | ✅ (547) | ✅ (549) | ✅ (567) |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (4) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (31/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Avansas` | ❌ MISSING | ✅ (501) | ✅ (501) | ✅ (501) | ✅ (502) | ✅ (501) | ✅ (500) |
| `Biletinial` | ❌ MISSING | ✅ (1,719) | ✅ (1,657) | ✅ (1,857) | ✅ (1,761) | ✅ (1,765) | ✅ (1,601) |
| `DR` | ❌ MISSING | ✅ (116,667) | ✅ (116,593) | ✅ (117,960) | ✅ (115,390) | ✅ (119,883) | ✅ (119,566) |
| `Decathlon` | ❌ MISSING | ✅ (3,114) | ✅ (3,114) | ✅ (3,124) | ✅ (2,622) | ✅ (3,112) | ✅ (3,114) |
| `Diyanet` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (2) |
| `DugunBuketi` | ❌ MISSING | ✅ (1,724) | ✅ (1,722) | ✅ (1,705) | ✅ (1,727) | ✅ (1,717) | ✅ (1,709) |
| `DugunCom` | ❌ MISSING | ✅ (265) | ✅ (264) | ✅ (267) | ✅ (266) | ✅ (267) | ✅ (268) |
| `Getir` | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (112) | ✅ (112) |
| `Grupanya` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) |
| `HisarTurizm` | ❌ MISSING | ✅ (941) | ✅ (935) | ✅ (931) | ✅ (900) | ✅ (883) | ✅ (883) |
| `IVHO` | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Jolly` | ❌ MISSING | ✅ (534) | ✅ (534) | ✅ (534) | ✅ (479) | ✅ (498) | ✅ (502) |
| `KidZania` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Korayspor` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `MACFit` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ✅ (58) | ✅ (58) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `Nezih` | ❌ MISSING | ✅ (12,071) | ✅ (12,066) | ✅ (12,031) | ✅ (12,002) | ✅ (12,055) | ✅ (12,247) |
| `Pazarama` | ✅ (28,230) | ✅ (28,234) | ✅ (28,252) | ✅ (28,297) | ✅ (28,349) | ✅ (28,376) | ✅ (28,460) |
| `Petchef` | ❌ MISSING | ✅ (355) | ✅ (355) | ✅ (355) | ✅ (356) | ✅ (356) | ✅ (356) |
| `Petlebi` | ❌ MISSING | ✅ (8,935) | ✅ (8,910) | ✅ (8,904) | ✅ (8,892) | ✅ (8,875) | ✅ (8,865) |
| `Petzzshop` | ❌ MISSING | ✅ (2,943) | ✅ (2,907) | ✅ (2,917) | ✅ (2,886) | ✅ (2,937) | ✅ (3,061) |
| `SPX` | ❌ MISSING | ✅ (1,536) | ✅ (1,518) | ✅ (1,510) | ✅ (1,524) | ✅ (1,516) | ✅ (1,513) |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `Sportive` | ❌ MISSING | ✅ (1,406) | ✅ (1,397) | ✅ (1,398) | ✅ (1,385) | ✅ (1,389) | ✅ (1,380) |
| `TemizMama` | ❌ MISSING | ✅ (222) | ✅ (220) | ✅ (220) | ✅ (217) | ✅ (216) | ✅ (215) |
| `ToyzzShop` | ❌ MISSING | ✅ (10,063) | ✅ (10,063) | ✅ (10,065) | ✅ (10,069) | ✅ (10,072) | ✅ (10,086) |
| `VetArt` | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,681) | ✅ (4,681) | ✅ (4,682) | ✅ (4,682) | ✅ (4,685) | ✅ (4,687) |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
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


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (154) | ✅ (153) | ✅ (156) | ✅ (161) | ✅ (156) | ✅ (165) | ✅ (175) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (480) | ✅ (482) | ✅ (480) | ✅ (483) | ✅ (477) | ✅ (484) | ✅ (483) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (137) | ✅ (133) | ✅ (139) | ✅ (143) | ✅ (138) | ✅ (144) | ✅ (155) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (23) | ✅ (22) | ✅ (21) | ✅ (22) | ✅ (22) | ✅ (23) | ✅ (25) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (16) | ✅ (16) | ✅ (17) | ✅ (18) | ✅ (20) | ✅ (20) | ✅ (20) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (54) | ✅ (55) | ✅ (55) | ✅ (56) | ✅ (58) | ✅ (53) | ✅ (56) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (494) | ✅ (491) | ✅ (492) | ✅ (490) | ✅ (488) | ✅ (492) | ✅ (493) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (436) | ✅ (436) | ✅ (445) | ✅ (448) | ✅ (439) | ✅ (453) | ✅ (485) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (37) | ✅ (37) | ✅ (40) | ✅ (42) | ✅ (39) | ✅ (41) | ✅ (42) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (118) | ✅ (117) | ✅ (126) | ✅ (129) | ✅ (124) | ✅ (134) | ✅ (147) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Restaurants/Burger King` | ✅ (101) | ✅ (101) | ✅ (101) | ✅ (101) | ✅ (100) | ✅ (101) | ✅ (100) |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (72) | ✅ (72) |
| `Restaurants/Komagene` | ✅ (58) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (20) | ✅ (20) | ✅ (19) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (49) | ✅ (51) | ✅ (53) | ✅ (51) | ✅ (48) | ✅ (54) | ✅ (53) |
| `Restaurants/Starbucks` | ✅ (101) | ✅ (100) | ✅ (105) | ✅ (112) | ✅ (107) | ✅ (106) | ✅ (102) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (89) | ✅ (89) | ✅ (88) | ✅ (88) | ✅ (88) | ✅ (89) | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (6/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-05` | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (488) | ✅ (491) | ✅ (493) | ✅ (491) | ✅ (498) | ✅ (494) | ✅ (454) |
| `Cosmetics/BeymenBeauty` | ✅ (19,404) | ✅ (19,389) | ✅ (19,323) | ✅ (19,297) | ✅ (19,492) | ✅ (19,529) | ✅ (19,467) |
| `Cosmetics/Dermoeczanem` | ✅ (11,282) | ✅ (11,283) | ✅ (11,283) | ✅ (11,282) | ✅ (11,288) | ✅ (11,290) | ✅ (11,295) |
| `Cosmetics/Dermomarket` | ✅ (12,681) | ✅ (12,685) | ✅ (12,545) | ✅ (12,575) | ✅ (12,552) | ✅ (12,475) | ✅ (12,460) |
| `Cosmetics/Eveshop` | ✅ (8,333) | ✅ (8,329) | ✅ (8,329) | ✅ (8,331) | ✅ (8,331) | ✅ (8,331) | ✅ (8,331) |
| `Cosmetics/Flormar` | ✅ (357) | ✅ (357) | ✅ (357) | ✅ (359) | ✅ (359) | ✅ (356) | ✅ (356) |
| `Cosmetics/GoldenRose` | ✅ (1,934) | ✅ (1,934) | ✅ (1,934) | ✅ (1,933) | ✅ (1,933) | ✅ (1,930) | ✅ (1,930) |
| `Cosmetics/Gratis` | ✅ (13,681) | ✅ (13,689) | ✅ (13,691) | ✅ (13,831) | ✅ (11,991) | ✅ (12,105) | ✅ (12,203) |
| `Cosmetics/Kozmela` | ✅ (8,341) | ✅ (8,341) | ✅ (8,341) | ✅ (8,333) | ✅ (8,321) | ✅ (8,171) | ✅ (8,194) |
| `Cosmetics/LOccitane` | ✅ (448) | ✅ (448) | ✅ (449) | ✅ (459) | ✅ (461) | ✅ (463) | ✅ (465) |
| `Cosmetics/M&S` | ✅ (83) | ✅ (79) | ✅ (78) | ✅ (81) | ✅ (82) | ✅ (81) | ✅ (80) |
| `Cosmetics/Pazarium` | ✅ (442) | ✅ (446) | ✅ (437) | ✅ (436) | ✅ (432) | ✅ (427) | ✅ (424) |
| `Cosmetics/Rossmann` | ✅ (9,262) | ✅ (9,252) | ✅ (9,244) | ✅ (9,290) | ✅ (9,311) | ✅ (9,349) | ✅ (9,375) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ✅ (1,261) | ✅ (1,262) | ✅ (1,260) | ✅ (1,260) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (72) | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (75) | ✅ (75) | ✅ (75) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ✅ (15,254) | ✅ (15,241) | ✅ (15,236) | ✅ (15,229) | ✅ (15,253) | ✅ (15,241) | ✅ (15,327) |
| `PersonalEffects/AtasunOptik` | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (167) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (217) | ✅ (214) | ✅ (212) | ✅ (214) | ✅ (221) | ✅ (223) | ✅ (222) |
| `PersonalEffects/Derimod` | ✅ (530) | ✅ (532) | ✅ (530) | ✅ (518) | ✅ (553) | ✅ (536) | ✅ (536) |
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
| `04_Housing` | `Emlakjet` | ❌ MISSING |
| `04_Housing` | `Hepsiemlak` | ❌ MISSING |
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `OtherBankingFees/DenizBank` | ❌ MISSING |

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-10)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `09_Recreation` | `Diyanet` | 16 | 2 | -14 | **-87.5%** | ⚠️ Severe Loss |

</details>
