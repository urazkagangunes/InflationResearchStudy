# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-27` | **Updated At:** `2026-12-27 02:22:33` | **Overall Success:** `0/342` (**0.0%**) | **Total Items Collected:** `0`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-27) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-27`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.24%** today (`1d`), **-0.22%** this week (`7d`), **+0.01%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.95` (base `2026-11-24=100`) | **Cumulative:** `+1.95%` | **Month-to-Date (`2026-12`):** `+1.88%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-26` | Weekly (7d)<br>`vs 2026-12-20` | Monthly (30d)<br>`vs 2026-11-27` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.24%** | **-0.22%** | **+0.01%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.24% | -0.22% | +0.01% |
| **Simple Average** *(Carli — equal product weight)* | -0.08% | -0.08% | -0.01% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.08% | -0.07% | -0.01% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.24%** | **+1.29%** | **+2.16%** |
| **Matched Products** *(same item on both dates)* | 23,126 | 23,215 | 23,226 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 2.8% | 2.8% | 2.8% |
| **Subcategory Coverage** *(COICOP subcategories)* | 19/428 (4.4%) | 19/428 (4.4%) | 19/428 (4.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 0.7% Up · 🔻 2.2% Down · ➖ 97.1% Same | 🔺 0.1% Up · 🔻 2.4% Down · ➖ 97.5% Same | 🔺 0.8% Up · 🔻 0.1% Down · ➖ 99.1% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 0/24 | N/A<br><sub>0.0% wt · 0/130 subcats</sub> | N/A<br><sub>0.0% wt · 0/130 subcats</sub> | N/A<br><sub>0.0% wt · 0/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 0/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 0/20 | **-0.24%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.22%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.01%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 0/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/44 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 0/9 | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> | N/A<br><sub>0.0% wt · 0/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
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
| **`12_Insurance`** | 0 / 9 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details><summary><b>📂 01_Food — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,618) | ✅ (8,618) | ✅ (8,631) | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) | ❌ MISSING |
| `Arden` | ✅ (3,588) | ✅ (3,312) | ✅ (3,312) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ❌ MISSING |
| `Basdas` | ✅ (2,688) | ✅ (2,686) | ✅ (2,685) | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) | ❌ MISSING |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (92) | ✅ (93) | ✅ (93) | ❌ MISSING |
| `BizimMarket` | ✅ (1,607) | ✅ (1,589) | ✅ (1,611) | ✅ (1,596) | ✅ (1,592) | ✅ (1,581) | ❌ MISSING |
| `Cagri` | ✅ (7,113) | ✅ (7,128) | ✅ (7,149) | ✅ (7,189) | ✅ (7,198) | ✅ (7,205) | ❌ MISSING |
| `CarrefourSA` | ✅ (4,785) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,922) | ✅ (3,928) | ❌ MISSING |
| `Getir` | ✅ (4,184) | ✅ (4,190) | ✅ (6,210) | ✅ (6,352) | ✅ (4,149) | ❌ MISSING | ❌ MISSING |
| `Gurmar` | ✅ (3,370) | ✅ (3,342) | ✅ (3,342) | ✅ (3,429) | ✅ (3,410) | ✅ (3,426) | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,898) | ✅ (4,919) | ✅ (4,968) | ✅ (4,968) | ✅ (4,974) | ✅ (4,964) | ❌ MISSING |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,647) | ✅ (2,648) | ✅ (2,631) | ✅ (2,625) | ✅ (2,627) | ✅ (2,619) | ❌ MISSING |
| `Kale` | ✅ (3,298) | ✅ (3,300) | ✅ (3,298) | ✅ (3,304) | ✅ (3,297) | ✅ (3,313) | ❌ MISSING |
| `Kim` | ✅ (2,214) | ✅ (2,241) | ✅ (2,237) | ✅ (2,242) | ✅ (2,275) | ✅ (2,269) | ❌ MISSING |
| `Macrocenter` | ✅ (8,103) | ✅ (8,232) | ✅ (8,049) | ✅ (7,787) | ✅ (8,045) | ✅ (8,001) | ❌ MISSING |
| `Marketzade` | ✅ (2,738) | ✅ (2,748) | ✅ (2,748) | ✅ (2,732) | ✅ (2,736) | ✅ (2,736) | ❌ MISSING |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,354) | ✅ (5,374) | ✅ (5,347) | ✅ (5,257) | ✅ (5,340) | ✅ (5,313) | ❌ MISSING |
| `Pazarama` | ✅ (11,174) | ✅ (10,902) | ✅ (10,899) | ✅ (10,886) | ✅ (10,890) | ❌ MISSING | ❌ MISSING |
| `Sariyer` | ✅ (6,266) | ✅ (6,202) | ✅ (6,267) | ✅ (6,305) | ✅ (6,308) | ✅ (6,324) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (389) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING |
| `sehzade` | ✅ (8,143) | ✅ (8,162) | ✅ (8,171) | ✅ (8,217) | ✅ (8,225) | ✅ (8,214) | ❌ MISSING |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (333) | ❌ MISSING | ❌ MISSING | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ✅ (322) | ❌ MISSING | ❌ MISSING | ✅ (322) | ❌ MISSING |
| `BirGun` | ❌ MISSING | ❌ MISSING | ✅ (566) | ❌ MISSING | ❌ MISSING | ✅ (566) | ❌ MISSING |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ✅ (96) | ❌ MISSING | ❌ MISSING | ✅ (96) | ❌ MISSING |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ✅ (507) | ❌ MISSING | ❌ MISSING | ✅ (507) | ❌ MISSING |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ✅ (659) | ❌ MISSING | ❌ MISSING | ✅ (659) | ❌ MISSING |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ✅ (144) | ❌ MISSING | ❌ MISSING | ✅ (145) | ❌ MISSING |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ✅ (104) | ❌ MISSING | ❌ MISSING | ✅ (104) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ✅ (132) | ❌ MISSING | ❌ MISSING | ✅ (132) | ❌ MISSING |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ❌ MISSING |
| `TekelList` | ❌ MISSING | ❌ MISSING | ✅ (857) | ❌ MISSING | ❌ MISSING | ✅ (873) | ❌ MISSING |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ❌ MISSING |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,513) | ✅ (3,508) | ✅ (3,500) | ✅ (3,546) | ✅ (3,570) | ❌ MISSING | ❌ MISSING |
| `Avva` | ✅ (1,575) | ✅ (1,556) | ✅ (1,577) | ✅ (1,561) | ✅ (1,606) | ❌ MISSING | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,195) | ✅ (5,169) | ✅ (5,175) | ✅ (5,109) | ✅ (5,091) | ❌ MISSING | ❌ MISSING |
| `Civil` | ✅ (9,166) | ✅ (9,159) | ✅ (9,113) | ✅ (9,127) | ✅ (8,555) | ❌ MISSING | ❌ MISSING |
| `Colins` | ✅ (5,738) | ✅ (5,735) | ✅ (5,767) | ✅ (5,764) | ✅ (5,799) | ❌ MISSING | ❌ MISSING |
| `Defacto` | ✅ (8,630) | ✅ (9,516) | ✅ (9,260) | ✅ (9,200) | ✅ (9,007) | ❌ MISSING | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `H&M` | ✅ (16,687) | ✅ (16,769) | ✅ (16,506) | ✅ (16,569) | ✅ (16,583) | ❌ MISSING | ❌ MISSING |
| `Koton` | ✅ (27,475) | ✅ (26,036) | ✅ (28,466) | ✅ (33,105) | ✅ (33,590) | ❌ MISSING | ❌ MISSING |
| `LCWaikiki` | ✅ (18,292) | ✅ (18,359) | ✅ (18,557) | ✅ (19,059) | ✅ (18,994) | ❌ MISSING | ❌ MISSING |
| `Loft` | ✅ (4,918) | ✅ (4,899) | ✅ (4,862) | ✅ (4,845) | ✅ (4,872) | ❌ MISSING | ❌ MISSING |
| `Lufian` | ✅ (2,602) | ✅ (2,604) | ✅ (2,599) | ✅ (2,643) | ✅ (2,638) | ❌ MISSING | ❌ MISSING |
| `Mudo` | ✅ (2,117) | ✅ (2,037) | ✅ (2,089) | ✅ (2,115) | ✅ (2,101) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (6,633) | ✅ (6,642) | ✅ (6,638) | ✅ (6,616) | ✅ (6,618) | ❌ MISSING | ❌ MISSING |
| `PullandBear` | ✅ (2,533) | ✅ (2,543) | ✅ (2,557) | ✅ (2,674) | ✅ (2,667) | ❌ MISSING | ❌ MISSING |
| `Stradivarius` | ✅ (3,876) | ✅ (4,008) | ✅ (4,000) | ✅ (3,987) | ✅ (4,046) | ❌ MISSING | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Vakko` | ✅ (7,354) | ✅ (7,375) | ✅ (7,358) | ✅ (7,405) | ✅ (7,397) | ❌ MISSING | ❌ MISSING |
| `Zara` | ✅ (7,220) | ✅ (7,266) | ✅ (7,274) | ✅ (7,286) | ✅ (7,259) | ❌ MISSING | ❌ MISSING |
| `adL` | ✅ (2,754) | ✅ (2,803) | ✅ (2,802) | ✅ (2,739) | ✅ (2,732) | ❌ MISSING | ❌ MISSING |
| `addax` | ✅ (1,600) | ✅ (1,577) | ✅ (1,571) | ✅ (1,582) | ✅ (1,587) | ❌ MISSING | ❌ MISSING |
| `beymenclub` | ✅ (1,823) | ✅ (1,816) | ✅ (1,809) | ✅ (1,816) | ✅ (1,804) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ❌ MISSING | ✅ (68) | ✅ (68) | ❌ MISSING | ✅ (68) | ✅ (68) | ❌ MISSING |
| `Aygaz` | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `EPDK` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ❌ MISSING | ✅ (70,332) | ✅ (52,834) | ✅ (17,763) | ❌ MISSING | ✅ (26,011) | ❌ MISSING |
| `IGDAS` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `ISKI` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `IZSU` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (3) | ❌ MISSING |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milangaz` | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING |
| `Mogaz` | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING | ✅ (81) | ✅ (81) | ❌ MISSING |
| `Odunal` | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |


</details>

<details><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (0/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (31,751) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ✅ (1,314) | ❌ MISSING | ❌ MISSING | ✅ (1,249) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ✅ (301) | ❌ MISSING | ❌ MISSING | ✅ (301) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ✅ (1,085) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ✅ (251) | ❌ MISSING | ❌ MISSING | ✅ (250) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ✅ (6,654) | ✅ (6,677) | ❌ MISSING | ✅ (6,268) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ✅ (1,659) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ✅ (2,321) | ❌ MISSING | ❌ MISSING | ✅ (2,322) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ✅ (19,057) | ❌ MISSING | ❌ MISSING | ✅ (19,063) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ✅ (5,189) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ✅ (2,003) | ❌ MISSING | ❌ MISSING | ✅ (2,087) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (1,489) | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ✅ (165) | ❌ MISSING | ❌ MISSING | ✅ (171) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ✅ (8,280) | ❌ MISSING |
| `Getir` | ✅ (900) | ✅ (902) | ✅ (903) | ✅ (903) | ✅ (903) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ❌ MISSING |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ✅ (1,001) | ❌ MISSING | ❌ MISSING | ✅ (1,037) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ✅ (4,473) | ❌ MISSING | ❌ MISSING | ✅ (4,342) | ❌ MISSING |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ✅ (20,149) | ❌ MISSING | ❌ MISSING | ✅ (20,288) | ❌ MISSING |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ✅ (1,265) | ❌ MISSING |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ✅ (20,467) | ❌ MISSING | ❌ MISSING | ✅ (21,535) | ❌ MISSING |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ✅ (1,584) | ❌ MISSING | ❌ MISSING | ✅ (1,421) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ✅ (3,721) | ❌ MISSING | ❌ MISSING | ✅ (3,633) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ✅ (472) | ❌ MISSING | ❌ MISSING | ✅ (483) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ✅ (85) | ❌ MISSING | ❌ MISSING | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ✅ (521) | ❌ MISSING | ❌ MISSING | ✅ (514) | ❌ MISSING |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ✅ (312) | ❌ MISSING | ❌ MISSING | ✅ (312) | ❌ MISSING |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ✅ (26,814) | ❌ MISSING | ❌ MISSING | ✅ (25,425) | ❌ MISSING |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ✅ (3,396) | ❌ MISSING | ❌ MISSING | ✅ (3,388) | ❌ MISSING |
| `Pazarama` | ✅ (36,711) | ✅ (35,945) | ✅ (35,975) | ✅ (35,955) | ✅ (35,924) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 06_Health — 7-Day CSV Matrix (0/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ✅ (557) | ❌ MISSING | ❌ MISSING | ✅ (557) | ❌ MISSING |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ✅ (30) | ❌ MISSING | ❌ MISSING | ✅ (31) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ❌ MISSING |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ❌ MISSING |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ❌ MISSING |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ✅ (135) | ❌ MISSING | ❌ MISSING | ✅ (135) | ❌ MISSING |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ✅ (179) | ❌ MISSING | ❌ MISSING | ✅ (178) | ❌ MISSING |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (105) | ❌ MISSING |
| `Lensci` | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (64) | ❌ MISSING |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (720) | ❌ MISSING |
| `Poylin` | ❌ MISSING | ❌ MISSING | ✅ (159) | ❌ MISSING | ❌ MISSING | ✅ (159) | ❌ MISSING |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ❌ MISSING |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING |
| `ido_org` | ❌ MISSING | ❌ MISSING | ✅ (294) | ❌ MISSING | ❌ MISSING | ✅ (294) | ❌ MISSING |


</details>

<details><summary><b>📂 07_Transport — 7-Day CSV Matrix (0/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (23,212) | ✅ (23,043) | ✅ (23,047) | ✅ (22,983) | ✅ (23,019) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Boat` | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ✅ (39) | ✅ (48) | ❌ MISSING | ✅ (50) | ✅ (52) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (14) | ✅ (15) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ✅ (34) | ✅ (36) | ❌ MISSING | ✅ (40) | ✅ (43) | ❌ MISSING |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (10) | ✅ (8) | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (4) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/EtasNakliyat` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (44) | ✅ (48) | ❌ MISSING | ✅ (42) | ✅ (45) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (94) | ✅ (93) | ❌ MISSING | ✅ (93) | ✅ (94) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING | ✅ (32) | ✅ (32) | ❌ MISSING |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (56) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `VehiclePrices/Renault` | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING |
| `VehiclePrices/Toyota` | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Apple` | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING | ✅ (545) | ✅ (545) | ❌ MISSING |
| `AppleTR` | ❌ MISSING | ✅ (1,165) | ✅ (1,166) | ❌ MISSING | ✅ (1,167) | ✅ (1,167) | ❌ MISSING |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Arcelik` | ❌ MISSING | ✅ (468) | ✅ (441) | ❌ MISSING | ✅ (456) | ✅ (428) | ❌ MISSING |
| `Beko` | ❌ MISSING | ✅ (476) | ✅ (469) | ❌ MISSING | ✅ (447) | ✅ (437) | ❌ MISSING |
| `Beymen` | ❌ MISSING | ✅ (12,278) | ✅ (12,281) | ❌ MISSING | ✅ (12,351) | ✅ (12,423) | ❌ MISSING |
| `Casper` | ❌ MISSING | ✅ (237) | ✅ (220) | ❌ MISSING | ✅ (201) | ✅ (210) | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (1,645) | ✅ (1,664) | ❌ MISSING | ✅ (1,695) | ✅ (1,719) | ❌ MISSING |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `GAIN` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ❌ MISSING |
| `HBOMax` | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Huawei` | ❌ MISSING | ✅ (590) | ✅ (590) | ❌ MISSING | ✅ (590) | ✅ (590) | ❌ MISSING |
| `Itopya` | ❌ MISSING | ✅ (2,118) | ✅ (2,218) | ❌ MISSING | ✅ (2,271) | ✅ (2,257) | ❌ MISSING |
| `Kablonet` | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MUBI` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Milleni` | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING |
| `MonsterNotebook` | ❌ MISSING | ✅ (245) | ✅ (245) | ❌ MISSING | ✅ (245) | ✅ (245) | ❌ MISSING |
| `NetGSM` | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Netflix` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (8,335) | ✅ (8,160) | ✅ (8,164) | ✅ (8,164) | ✅ (8,186) | ❌ MISSING | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,288) | ✅ (1,312) | ❌ MISSING | ✅ (1,297) | ✅ (1,293) | ❌ MISSING |
| `Samsung` | ❌ MISSING | ✅ (307) | ✅ (307) | ❌ MISSING | ✅ (307) | ✅ (307) | ❌ MISSING |
| `Spotify` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Superonline` | ❌ MISSING | ✅ (144) | ✅ (143) | ❌ MISSING | ✅ (141) | ✅ (141) | ❌ MISSING |
| `TVPlus` | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Tabii` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Teknosa` | ❌ MISSING | ✅ (368,889) | ✅ (369,873) | ❌ MISSING | ✅ (354,546) | ✅ (350,525) | ❌ MISSING |
| `Tivibu` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ❌ MISSING | ✅ (421) | ✅ (421) | ❌ MISSING | ✅ (416) | ✅ (416) | ❌ MISSING |
| `TurkTelekomEmagaza` | ❌ MISSING | ✅ (124) | ✅ (129) | ❌ MISSING | ✅ (130) | ✅ (130) | ❌ MISSING |
| `Turkcell` | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING |
| `TurkcellPasaj` | ❌ MISSING | ✅ (686) | ✅ (766) | ❌ MISSING | ✅ (833) | ✅ (824) | ❌ MISSING |
| `Vestel` | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Vodafone` | ❌ MISSING | ✅ (109) | ✅ (109) | ❌ MISSING | ✅ (109) | ✅ (109) | ❌ MISSING |
| `VodafoneMagaza` | ❌ MISSING | ✅ (2,751) | ✅ (2,125) | ❌ MISSING | ✅ (2,792) | ✅ (2,808) | ❌ MISSING |
| `Xiaomi` | ❌ MISSING | ✅ (574) | ✅ (572) | ❌ MISSING | ✅ (574) | ✅ (574) | ❌ MISSING |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING |


</details>

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Avansas` | ❌ MISSING | ✅ (500) | ✅ (499) | ❌ MISSING | ✅ (499) | ✅ (499) | ❌ MISSING |
| `Biletinial` | ❌ MISSING | ✅ (1,211) | ✅ (2,078) | ❌ MISSING | ✅ (1,961) | ✅ (1,773) | ❌ MISSING |
| `DR` | ❌ MISSING | ✅ (120,352) | ✅ (109,152) | ❌ MISSING | ✅ (116,840) | ✅ (111,241) | ❌ MISSING |
| `Decathlon` | ❌ MISSING | ✅ (3,158) | ✅ (3,159) | ❌ MISSING | ✅ (3,165) | ✅ (3,168) | ❌ MISSING |
| `Diyanet` | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING |
| `DugunBuketi` | ❌ MISSING | ✅ (1,729) | ✅ (1,710) | ❌ MISSING | ✅ (1,734) | ✅ (1,707) | ❌ MISSING |
| `DugunCom` | ❌ MISSING | ✅ (282) | ✅ (292) | ❌ MISSING | ✅ (287) | ✅ (287) | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING | ❌ MISSING |
| `Grupanya` | ❌ MISSING | ✅ (62) | ✅ (66) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `HisarTurizm` | ❌ MISSING | ✅ (773) | ✅ (771) | ❌ MISSING | ✅ (734) | ✅ (725) | ❌ MISSING |
| `IVHO` | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING | ✅ (695) | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Jolly` | ❌ MISSING | ✅ (431) | ✅ (427) | ❌ MISSING | ✅ (518) | ✅ (496) | ❌ MISSING |
| `KidZania` | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Korayspor` | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ❌ MISSING |
| `MACFit` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Nezih` | ❌ MISSING | ✅ (12,136) | ✅ (12,125) | ❌ MISSING | ✅ (12,163) | ✅ (12,256) | ❌ MISSING |
| `Pazarama` | ✅ (28,402) | ✅ (28,221) | ✅ (28,251) | ✅ (28,254) | ✅ (28,327) | ❌ MISSING | ❌ MISSING |
| `Petchef` | ❌ MISSING | ✅ (353) | ✅ (353) | ❌ MISSING | ✅ (353) | ✅ (353) | ❌ MISSING |
| `Petlebi` | ❌ MISSING | ✅ (8,705) | ✅ (8,721) | ❌ MISSING | ✅ (8,723) | ✅ (8,842) | ❌ MISSING |
| `Petzzshop` | ❌ MISSING | ✅ (3,007) | ✅ (3,003) | ❌ MISSING | ✅ (2,988) | ✅ (2,982) | ❌ MISSING |
| `SPX` | ❌ MISSING | ✅ (1,569) | ✅ (1,607) | ❌ MISSING | ✅ (1,628) | ✅ (1,597) | ❌ MISSING |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Sportive` | ❌ MISSING | ✅ (1,357) | ✅ (1,343) | ❌ MISSING | ✅ (1,324) | ✅ (1,322) | ❌ MISSING |
| `TemizMama` | ❌ MISSING | ✅ (210) | ✅ (218) | ❌ MISSING | ✅ (218) | ✅ (216) | ❌ MISSING |
| `ToyzzShop` | ❌ MISSING | ✅ (10,115) | ✅ (10,116) | ❌ MISSING | ✅ (10,120) | ✅ (10,120) | ❌ MISSING |
| `VetArt` | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,705) | ✅ (4,712) | ❌ MISSING | ✅ (4,714) | ✅ (4,722) | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ❌ MISSING | ❌ MISSING |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ❌ MISSING | ❌ MISSING |
| `Preschool_Education` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `Primary_Education` | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING | ❌ MISSING |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ❌ MISSING | ❌ MISSING |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ❌ MISSING | ❌ MISSING |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ✅ (181) | ✅ (180) | ❌ MISSING | ✅ (187) | ✅ (191) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ✅ (499) | ✅ (498) | ❌ MISSING | ✅ (498) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ✅ (165) | ✅ (157) | ❌ MISSING | ✅ (159) | ✅ (157) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ✅ (29) | ✅ (29) | ❌ MISSING | ✅ (31) | ✅ (31) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ✅ (20) | ✅ (21) | ❌ MISSING | ✅ (20) | ✅ (19) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (62) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ✅ (497) | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (498) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ✅ (498) | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ✅ (47) | ✅ (47) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ✅ (139) | ✅ (142) | ❌ MISSING | ✅ (142) | ✅ (142) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Restaurants/Burger King` | ❌ MISSING | ✅ (102) | ✅ (103) | ❌ MISSING | ✅ (103) | ✅ (104) | ❌ MISSING |
| `Restaurants/Domino's` | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Restaurants/Komagene` | ❌ MISSING | ✅ (59) | ✅ (61) | ❌ MISSING | ✅ (60) | ✅ (61) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ✅ (19) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (53) | ✅ (56) | ❌ MISSING | ✅ (50) | ✅ (54) | ❌ MISSING |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (109) | ✅ (103) | ❌ MISSING | ✅ (104) | ✅ (105) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (87) | ✅ (87) | ❌ MISSING | ✅ (87) | ✅ (87) | ❌ MISSING |


</details>

<details><summary><b>📂 12_Insurance — 7-Day CSV Matrix (0/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-21` | `2026-12-22` | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-26` | `2026-12-27` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (498) | ✅ (489) | ✅ (505) | ✅ (496) | ✅ (512) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (18,960) | ✅ (18,983) | ✅ (19,024) | ✅ (18,945) | ✅ (18,915) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,300) | ✅ (11,303) | ✅ (11,305) | ✅ (11,306) | ✅ (11,310) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,138) | ✅ (12,213) | ✅ (12,292) | ✅ (12,300) | ✅ (12,260) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,411) | ✅ (8,452) | ✅ (8,452) | ✅ (8,452) | ✅ (8,546) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (370) | ✅ (371) | ✅ (371) | ✅ (371) | ✅ (369) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,444) | ✅ (1,447) | ✅ (1,445) | ✅ (1,444) | ✅ (1,442) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,353) | ✅ (12,186) | ✅ (12,909) | ✅ (12,998) | ✅ (13,154) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,183) | ✅ (8,097) | ✅ (7,925) | ✅ (7,925) | ✅ (7,925) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (469) | ✅ (469) | ✅ (470) | ✅ (470) | ✅ (470) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (85) | ✅ (82) | ✅ (88) | ✅ (83) | ✅ (85) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (398) | ✅ (400) | ✅ (394) | ✅ (394) | ✅ (391) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,497) | ✅ (7,157) | ✅ (9,435) | ✅ (9,496) | ✅ (9,522) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (8,266) | ✅ (8,185) | ✅ (8,185) | ✅ (8,189) | ✅ (8,198) | ❌ MISSING | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (1,264) | ✅ (1,264) | ✅ (1,271) | ✅ (1,276) | ✅ (1,276) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (70) | ✅ (70) | ✅ (66) | ✅ (67) | ✅ (67) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (15,448) | ✅ (15,446) | ✅ (15,382) | ✅ (15,334) | ✅ (15,463) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (169) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (219) | ✅ (219) | ✅ (219) | ✅ (216) | ✅ (202) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (541) | ✅ (538) | ✅ (569) | ✅ (548) | ✅ (550) | ❌ MISSING | ❌ MISSING |
| `Services/AutoExpertise` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Services/DiyanetHac` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Services/Dynobil` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING |
| `Services/IstanbulBarosu` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Services/Legal` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Services/Mediation` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Services/Notary` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |
| `Services/NotaryRealEstate` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Services/NotaryVehicle` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING |
| `Services/Tuvturk` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Services/ValuablePapers` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |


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
| `01_Food` | `Getir` | ❌ MISSING |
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
| `01_Food` | `Pazarama` | ❌ MISSING |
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
| `12_Insurance` | `EarthquakeInsurance/DASK` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TurkiyeFinans` | ❌ MISSING |
| `12_Insurance` | `HomeInsurance/TurkiyeFinans` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `MoneyTransferFees/YapiKredi` | ❌ MISSING |
| `12_Insurance` | `MotorVehicleInsurance/EnuygunSigorta` | ❌ MISSING |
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

### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `2026-12-26`.


---

### ✅ 6. Stale File Audit: no file is identical to the previous days' files.
