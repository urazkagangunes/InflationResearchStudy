# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-12` | **Updated At:** `2026-12-12 13:28:19` | **Overall Success:** `86/328` (**26.2%**) | **Total Items Collected:** `244,402`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-12) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-12`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.29%** today (`1d`), **+0.51%** this week (`7d`), **+1.65%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.19` (base `2026-11-24=100`) | **Cumulative:** `+0.19%` | **Month-to-Date (`2026-12`):** `+0.13%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-11` | Weekly (7d)<br>`vs 2026-12-05` | Monthly (30d)<br>`vs 2026-11-12` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.29%** | **+0.51%** | **+1.65%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.29% | +0.51% | +1.65% |
| **Simple Average** *(Carli — equal product weight)* | +0.01% | -0.09% | +1.61% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.00% | -0.56% | +0.12% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.29%** | **-0.38%** | N/A |
| **Matched Products** *(same item on both dates)* | 206,544 | 196,751 | 189,808 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 39.0% | 39.0% | 39.0% |
| **Subcategory Coverage** *(COICOP subcategories)* | 216/428 (50.5%) | 216/428 (50.5%) | 216/428 (50.5%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 0.6% Up · 🔻 0.8% Down · ➖ 98.6% Same | 🔺 4.5% Up · 🔻 4.0% Down · ➖ 91.5% Same | 🔺 18.1% Up · 🔻 7.3% Down · ➖ 74.6% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **-0.51%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.97%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.09%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.58%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 28/32 | **+0.14%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.48%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.28%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.46%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 0/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/30 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 5/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 7/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 74,751 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,981 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 28 / 32 | 87.5% | 141,638 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 23,992 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 0 / 36 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 30 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 0 / 31 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 5 / 9 | 55.6% | 40 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,593) | ✅ (8,593) | ✅ (8,593) | ✅ (8,592) | ✅ (8,595) | ✅ (8,606) | ✅ (8,608) |
| `Arden` | ✅ (3,564) | ✅ (3,564) | ✅ (3,563) | ✅ (3,563) | ✅ (3,571) | ✅ (3,572) | ✅ (3,571) |
| `Basdas` | ✅ (2,764) | ✅ (2,667) | ✅ (2,668) | ✅ (2,695) | ✅ (2,695) | ✅ (2,684) | ✅ (2,698) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,582) | ✅ (1,566) | ✅ (1,555) | ✅ (1,543) | ✅ (1,591) | ✅ (1,577) | ✅ (1,560) |
| `Cagri` | ✅ (7,028) | ✅ (7,026) | ✅ (7,031) | ✅ (7,033) | ✅ (7,025) | ✅ (7,073) | ✅ (7,069) |
| `CarrefourSA` | ✅ (4,805) | ✅ (4,449) | ✅ (4,739) | ✅ (4,675) | ✅ (5,010) | ✅ (4,987) | ✅ (3,937) |
| `Getir` | ✅ (6,274) | ✅ (6,290) | ✅ (6,312) | ✅ (6,320) | ✅ (6,285) | ✅ (6,371) | ❌ MISSING |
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
| `Pazarama` | ✅ (11,173) | ✅ (11,174) | ✅ (11,151) | ✅ (11,140) | ✅ (11,140) | ✅ (11,157) | ❌ MISSING |
| `Sariyer` | ✅ (6,271) | ✅ (6,208) | ✅ (6,230) | ✅ (6,282) | ✅ (6,242) | ✅ (6,220) | ✅ (6,332) |
| `Tarım Kredi Kooperatif` | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) |
| `sehzade` | ✅ (7,999) | ✅ (7,922) | ✅ (7,978) | ✅ (8,029) | ✅ (8,054) | ✅ (8,083) | ✅ (8,115) |
| `sok_market` | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,690) | ✅ (1,698) | ✅ (1,698) | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) |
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

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,397) | ✅ (3,379) | ✅ (3,319) | ✅ (3,310) | ✅ (3,404) | ✅ (3,452) | ❌ MISSING |
| `Avva` | ✅ (1,564) | ✅ (1,555) | ✅ (1,560) | ✅ (1,564) | ✅ (1,607) | ✅ (1,606) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,619) | ✅ (5,583) | ✅ (5,570) | ✅ (5,579) | ✅ (5,595) | ✅ (5,660) | ❌ MISSING |
| `Civil` | ✅ (10,326) | ✅ (10,220) | ✅ (10,326) | ✅ (10,312) | ✅ (10,333) | ✅ (10,323) | ❌ MISSING |
| `Colins` | ✅ (5,734) | ✅ (5,734) | ✅ (5,670) | ✅ (5,591) | ✅ (5,691) | ✅ (5,753) | ❌ MISSING |
| `Defacto` | ✅ (8,610) | ✅ (10,653) | ✅ (8,511) | ✅ (8,564) | ✅ (8,622) | ✅ (8,353) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (18,546) | ✅ (18,686) | ✅ (18,746) | ✅ (18,462) | ✅ (18,514) | ✅ (18,443) | ❌ MISSING |
| `Koton` | ✅ (28,104) | ✅ (27,418) | ✅ (27,277) | ✅ (27,319) | ✅ (28,560) | ✅ (28,519) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,316) | ✅ (18,245) | ✅ (18,249) | ✅ (18,288) | ✅ (18,265) | ✅ (18,345) | ❌ MISSING |
| `Loft` | ✅ (4,820) | ✅ (4,820) | ✅ (4,796) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ❌ MISSING |
| `Lufian` | ✅ (2,772) | ✅ (2,747) | ✅ (2,753) | ✅ (2,722) | ✅ (2,478) | ✅ (2,477) | ❌ MISSING |
| `Mudo` | ✅ (1,898) | ✅ (1,957) | ✅ (1,757) | ✅ (1,922) | ✅ (1,668) | ✅ (1,841) | ❌ MISSING |
| `Pazarama` | ✅ (6,606) | ✅ (6,585) | ✅ (6,586) | ✅ (6,561) | ✅ (6,547) | ✅ (6,579) | ❌ MISSING |
| `PullandBear` | ✅ (2,566) | ✅ (2,412) | ✅ (2,410) | ✅ (2,431) | ✅ (2,457) | ✅ (2,474) | ❌ MISSING |
| `Stradivarius` | ✅ (3,771) | ✅ (3,740) | ✅ (3,804) | ✅ (3,828) | ✅ (3,930) | ✅ (3,966) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,314) | ✅ (7,287) | ✅ (7,294) | ✅ (7,304) | ✅ (7,294) | ✅ (7,298) | ❌ MISSING |
| `Zara` | ✅ (7,246) | ✅ (7,262) | ✅ (7,259) | ✅ (7,275) | ✅ (7,263) | ✅ (7,262) | ❌ MISSING |
| `adL` | ✅ (2,747) | ✅ (2,717) | ✅ (2,758) | ✅ (2,806) | ✅ (2,801) | ✅ (2,800) | ❌ MISSING |
| `addax` | ✅ (1,639) | ✅ (1,639) | ✅ (1,608) | ✅ (1,618) | ✅ (1,609) | ✅ (1,713) | ❌ MISSING |
| `beymenclub` | ✅ (1,874) | ✅ (1,869) | ✅ (1,867) | ✅ (1,870) | ✅ (1,868) | ✅ (1,873) | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Armut` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING |
| `Aygaz` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `EPDK` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `ISKI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `IZSU` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milangaz` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `Mogaz` | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING |
| `Odunal` | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (28/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ✅ (31,298) | ✅ (31,532) | ✅ (31,560) | ✅ (31,402) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,344) | ✅ (1,343) | ✅ (1,344) | ✅ (1,342) | ✅ (1,347) | ✅ (1,342) | ✅ (1,340) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,078) | ✅ (1,078) | ✅ (1,079) | ✅ (1,079) | ✅ (1,079) | ✅ (1,079) | ✅ (1,082) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (243) | ✅ (243) | ✅ (245) | ✅ (244) | ✅ (245) | ✅ (245) | ✅ (245) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,227) | ✅ (6,295) | ✅ (6,317) | ✅ (6,247) | ✅ (6,356) | ✅ (6,351) | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,615) | ✅ (1,615) | ✅ (1,638) | ✅ (1,638) | ✅ (1,638) | ✅ (1,638) | ✅ (1,639) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,313) | ✅ (2,313) | ✅ (2,314) | ✅ (2,313) | ✅ (2,311) | ✅ (2,309) | ✅ (2,309) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,052) | ✅ (19,052) | ✅ (19,052) | ✅ (19,047) | ✅ (19,055) | ✅ (19,058) | ✅ (19,057) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,174) | ✅ (5,174) | ✅ (5,161) | ✅ (5,160) | ✅ (5,159) | ✅ (5,170) | ✅ (5,169) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,706) | ✅ (1,706) | ✅ (1,705) | ✅ (1,711) | ✅ (1,823) | ✅ (1,860) | ✅ (1,926) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (673) | ✅ (673) | ✅ (674) | ✅ (674) | ✅ (674) | ✅ (655) | ✅ (674) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,322) | ✅ (8,316) | ✅ (8,307) | ✅ (8,300) | ✅ (8,290) | ✅ (8,284) | ✅ (8,294) |
| `Getir` | ✅ (903) | ✅ (900) | ✅ (906) | ✅ (908) | ✅ (909) | ✅ (910) | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,450) | ✅ (1,450) | ✅ (1,488) | ✅ (1,446) | ✅ (1,445) | ✅ (1,447) | ✅ (1,447) |
| `HomeGoods/Chakra` | ✅ (1,106) | ✅ (1,092) | ✅ (1,037) | ✅ (1,019) | ✅ (993) | ✅ (980) | ✅ (981) |
| `HomeGoods/EnglishHome` | ✅ (4,756) | ✅ (4,741) | ✅ (4,632) | ✅ (5,004) | ✅ (4,723) | ✅ (4,684) | ✅ (4,791) |
| `HomeGoods/Ikea` | ✅ (19,855) | ✅ (19,855) | ✅ (19,869) | ✅ (19,827) | ✅ (19,828) | ✅ (19,828) | ✅ (19,938) |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) |
| `HomeGoods/Karaca` | ✅ (19,893) | ✅ (19,765) | ✅ (19,626) | ✅ (19,393) | ✅ (19,553) | ✅ (19,615) | ✅ (19,923) |
| `HomeGoods/LCW Home` | ✅ (2,105) | ✅ (1,944) | ✅ (2,059) | ✅ (2,002) | ✅ (2,133) | ✅ (2,275) | ✅ (1,956) |
| `HomeGoods/MadameCoco` | ✅ (3,892) | ✅ (3,731) | ✅ (3,779) | ✅ (3,798) | ✅ (3,799) | ✅ (3,795) | ✅ (3,799) |
| `HomeGoods/MediaMarkt` | ✅ (483) | ✅ (478) | ✅ (482) | ✅ (480) | ✅ (488) | ✅ (497) | ✅ (491) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (554) | ✅ (548) | ✅ (527) | ✅ (537) | ✅ (546) | ✅ (547) | ✅ (549) |
| `HomeGoods/Vestel` | ✅ (306) | ✅ (306) | ✅ (306) | ✅ (308) | ✅ (310) | ✅ (315) | ✅ (315) |
| `HomeGoods/Vivense` | ✅ (25,869) | ✅ (25,864) | ✅ (26,120) | ✅ (25,998) | ✅ (25,996) | ✅ (25,998) | ✅ (26,576) |
| `HomeGoods/jysk` | ✅ (3,466) | ✅ (3,463) | ✅ (3,460) | ✅ (3,443) | ✅ (3,395) | ✅ (3,404) | ✅ (3,394) |
| `Pazarama` | ✅ (36,553) | ✅ (36,608) | ✅ (36,596) | ✅ (36,565) | ✅ (36,571) | ✅ (36,561) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (560) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (47) | ✅ (47) | ✅ (47) | ❌ MISSING |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) |
| `LensMarket` | ✅ (136) | ✅ (136) | ✅ (136) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (177) | ✅ (177) | ✅ (177) | ✅ (177) | ✅ (177) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (683) | ✅ (799) |
| `Poylin` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (157) | ✅ (157) | ✅ (158) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details><summary><b>📂 07_Transport — 7-Day CSV Matrix (0/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (23,137) | ✅ (23,141) | ✅ (23,193) | ✅ (23,171) | ✅ (23,201) | ✅ (23,243) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (55) | ✅ (42) | ✅ (36) | ✅ (39) | ✅ (30) | ✅ (41) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (14) | ✅ (4) | ✅ (4) | ✅ (14) | ✅ (14) | ✅ (16) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (37) | ✅ (44) | ✅ (42) | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (3) | ✅ (3) | ✅ (2) | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (64) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (47) | ✅ (50) | ✅ (50) | ✅ (48) | ✅ (48) | ✅ (46) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (94) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Apple` | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Beymen` | ✅ (11,972) | ✅ (11,947) | ✅ (11,954) | ✅ (11,953) | ✅ (12,096) | ✅ (12,101) | ❌ MISSING |
| `DR` | ✅ (1,633) | ✅ (1,635) | ✅ (1,624) | ✅ (1,625) | ✅ (1,652) | ✅ (1,648) | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `GAIN` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ❌ MISSING |
| `HBOMax` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Huawei` | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (580) | ✅ (582) | ❌ MISSING |
| `Kablonet` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MUBI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Milleni` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `NetGSM` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Netflix` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (8,285) | ✅ (8,311) | ✅ (8,311) | ✅ (8,305) | ✅ (8,299) | ✅ (8,317) | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,288) | ✅ (1,287) | ✅ (1,287) | ✅ (1,286) | ✅ (1,285) | ✅ (1,284) | ❌ MISSING |
| `Samsung` | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING |
| `Spotify` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Superonline` | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (142) | ✅ (142) | ❌ MISSING |
| `TVPlus` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Tabii` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Tivibu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ✅ (421) | ✅ (421) | ✅ (421) | ✅ (421) | ✅ (421) | ✅ (421) | ❌ MISSING |
| `Turkcell` | ✅ (228) | ✅ (228) | ✅ (228) | ✅ (229) | ✅ (229) | ✅ (229) | ❌ MISSING |
| `Vodafone` | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING |
| `Xiaomi` | ✅ (548) | ✅ (550) | ✅ (548) | ✅ (547) | ✅ (549) | ✅ (567) | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (4) | ❌ MISSING |


</details>

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Avansas` | ✅ (501) | ✅ (501) | ✅ (501) | ✅ (502) | ✅ (501) | ✅ (500) | ❌ MISSING |
| `Biletinial` | ✅ (1,719) | ✅ (1,657) | ✅ (1,857) | ✅ (1,761) | ✅ (1,765) | ✅ (1,601) | ❌ MISSING |
| `DR` | ✅ (116,667) | ✅ (116,593) | ✅ (117,960) | ✅ (115,390) | ✅ (119,883) | ✅ (119,566) | ❌ MISSING |
| `Decathlon` | ✅ (3,114) | ✅ (3,114) | ✅ (3,124) | ✅ (2,622) | ✅ (3,112) | ✅ (3,114) | ❌ MISSING |
| `Diyanet` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (2) | ❌ MISSING |
| `DugunBuketi` | ✅ (1,724) | ✅ (1,722) | ✅ (1,705) | ✅ (1,727) | ✅ (1,717) | ✅ (1,709) | ❌ MISSING |
| `DugunCom` | ✅ (265) | ✅ (264) | ✅ (267) | ✅ (266) | ✅ (267) | ✅ (268) | ❌ MISSING |
| `Getir` | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (110) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ✅ (59) | ✅ (59) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING |
| `HisarTurizm` | ✅ (941) | ✅ (935) | ✅ (931) | ✅ (900) | ✅ (883) | ✅ (883) | ❌ MISSING |
| `IVHO` | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Jolly` | ✅ (534) | ✅ (534) | ✅ (534) | ✅ (479) | ✅ (498) | ✅ (502) | ❌ MISSING |
| `KidZania` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Korayspor` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `MACFit` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ✅ (58) | ✅ (58) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Nezih` | ✅ (12,071) | ✅ (12,066) | ✅ (12,031) | ✅ (12,002) | ✅ (12,055) | ✅ (12,247) | ❌ MISSING |
| `Pazarama` | ✅ (28,234) | ✅ (28,252) | ✅ (28,297) | ✅ (28,349) | ✅ (28,376) | ✅ (28,460) | ❌ MISSING |
| `Petchef` | ✅ (355) | ✅ (355) | ✅ (355) | ✅ (356) | ✅ (356) | ✅ (356) | ❌ MISSING |
| `Petlebi` | ✅ (8,935) | ✅ (8,910) | ✅ (8,904) | ✅ (8,892) | ✅ (8,875) | ✅ (8,865) | ❌ MISSING |
| `Petzzshop` | ✅ (2,943) | ✅ (2,907) | ✅ (2,917) | ✅ (2,886) | ✅ (2,937) | ✅ (3,061) | ❌ MISSING |
| `SPX` | ✅ (1,536) | ✅ (1,518) | ✅ (1,510) | ✅ (1,524) | ✅ (1,516) | ✅ (1,513) | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Sportive` | ✅ (1,406) | ✅ (1,397) | ✅ (1,398) | ✅ (1,385) | ✅ (1,389) | ✅ (1,380) | ❌ MISSING |
| `TemizMama` | ✅ (222) | ✅ (220) | ✅ (220) | ✅ (217) | ✅ (216) | ✅ (215) | ❌ MISSING |
| `ToyzzShop` | ✅ (10,063) | ✅ (10,063) | ✅ (10,065) | ✅ (10,069) | ✅ (10,072) | ✅ (10,086) | ❌ MISSING |
| `VetArt` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,681) | ✅ (4,681) | ✅ (4,682) | ✅ (4,682) | ✅ (4,685) | ✅ (4,687) | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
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


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (153) | ✅ (156) | ✅ (161) | ✅ (156) | ✅ (165) | ✅ (175) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (482) | ✅ (480) | ✅ (483) | ✅ (477) | ✅ (484) | ✅ (483) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (133) | ✅ (139) | ✅ (143) | ✅ (138) | ✅ (144) | ✅ (155) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (22) | ✅ (21) | ✅ (22) | ✅ (22) | ✅ (23) | ✅ (25) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (16) | ✅ (17) | ✅ (18) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (55) | ✅ (55) | ✅ (56) | ✅ (58) | ✅ (53) | ✅ (56) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (491) | ✅ (492) | ✅ (490) | ✅ (488) | ✅ (492) | ✅ (493) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (436) | ✅ (445) | ✅ (448) | ✅ (439) | ✅ (453) | ✅ (485) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (37) | ✅ (40) | ✅ (42) | ✅ (39) | ✅ (41) | ✅ (42) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (117) | ✅ (126) | ✅ (129) | ✅ (124) | ✅ (134) | ✅ (147) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (101) | ✅ (101) | ✅ (101) | ✅ (100) | ✅ (101) | ✅ (100) | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (20) | ✅ (20) | ✅ (19) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (51) | ✅ (53) | ✅ (51) | ✅ (48) | ✅ (54) | ✅ (53) | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (100) | ✅ (105) | ✅ (112) | ✅ (107) | ✅ (106) | ✅ (102) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (89) | ✅ (88) | ✅ (88) | ✅ (88) | ✅ (89) | ✅ (89) | ❌ MISSING |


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

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-06` | `2026-12-07` | `2026-12-08` | `2026-12-09` | `2026-12-10` | `2026-12-11` | `2026-12-12` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (491) | ✅ (493) | ✅ (491) | ✅ (498) | ✅ (494) | ✅ (454) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,389) | ✅ (19,323) | ✅ (19,297) | ✅ (19,492) | ✅ (19,529) | ✅ (19,467) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,283) | ✅ (11,283) | ✅ (11,282) | ✅ (11,288) | ✅ (11,290) | ✅ (11,295) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,685) | ✅ (12,545) | ✅ (12,575) | ✅ (12,552) | ✅ (12,475) | ✅ (12,460) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,329) | ✅ (8,329) | ✅ (8,331) | ✅ (8,331) | ✅ (8,331) | ✅ (8,331) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (357) | ✅ (357) | ✅ (359) | ✅ (359) | ✅ (356) | ✅ (356) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,934) | ✅ (1,934) | ✅ (1,933) | ✅ (1,933) | ✅ (1,930) | ✅ (1,930) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (13,689) | ✅ (13,691) | ✅ (13,831) | ✅ (11,991) | ✅ (12,105) | ✅ (12,203) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,341) | ✅ (8,341) | ✅ (8,333) | ✅ (8,321) | ✅ (8,171) | ✅ (8,194) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (448) | ✅ (449) | ✅ (459) | ✅ (461) | ✅ (463) | ✅ (465) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (79) | ✅ (78) | ✅ (81) | ✅ (82) | ✅ (81) | ✅ (80) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (446) | ✅ (437) | ✅ (436) | ✅ (432) | ✅ (427) | ✅ (424) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,252) | ✅ (9,244) | ✅ (9,290) | ✅ (9,311) | ✅ (9,349) | ✅ (9,375) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,262) | ✅ (1,260) | ✅ (1,260) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (75) | ✅ (75) | ✅ (75) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,241) | ✅ (15,236) | ✅ (15,229) | ✅ (15,253) | ✅ (15,241) | ✅ (15,327) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (168) | ✅ (167) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (214) | ✅ (212) | ✅ (214) | ✅ (221) | ✅ (223) | ✅ (222) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (532) | ✅ (530) | ✅ (518) | ✅ (553) | ✅ (536) | ✅ (536) | ❌ MISSING |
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
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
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
| `08_Communication` | `Pazarama` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-11)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `01_Food` | `CarrefourSA` | 4,987 | 3,937 | -1,050 | **-21.1%** | ⚠️ Partial Loss |
| `05_Furnishings` | `HomeGoods/LCW Home` | 2,275 | 1,956 | -319 | **-14.0%** | ⚠️ Partial Loss |

</details>
