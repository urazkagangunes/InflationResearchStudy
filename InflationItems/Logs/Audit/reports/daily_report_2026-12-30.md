# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-30` | **Updated At:** `2027-01-01 21:35:30` | **Overall Success:** `237/342` (**69.3%**) | **Total Items Collected:** `928,419`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-30) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-30`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.21%** today (`1d`), **+0.67%** this week (`7d`), **+2.34%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `101.95` (base `2026-11-24=100`) | **Cumulative:** `+1.95%` | **Month-to-Date (`2026-12`):** `+1.89%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-29` | Weekly (7d)<br>`vs 2026-12-23` | Monthly (30d)<br>`vs 2026-11-30` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.21%** | **+0.67%** | **+2.34%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.08% | +0.38% | +1.88% |
| **Simple Average** *(Carli — equal product weight)* | +1.70% | +2.08% | +1.30% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.12% | -0.08% | +1.17% |
| **Rent Only** *(Housing `0411`)* | +1.64% | +3.60% | +6.39% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.21%** | **+0.78%** | **+1.89%** |
| **Matched Products** *(same item on both dates)* | 762,265 | 716,136 | 366,303 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 84.5% | 84.5% | 82.3% |
| **Subcategory Coverage** *(COICOP subcategories)* | 316/428 (73.8%) | 316/428 (73.8%) | 310/428 (72.4%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 13.9% Up · 🔻 1.1% Down · ➖ 85.1% Same | 🔺 20.6% Up · 🔻 5.3% Down · ➖ 74.0% Same | 🔺 17.3% Up · 🔻 11.3% Down · ➖ 71.4% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **-0.09%**<br><sub>100.0% wt · 130/130 subcats</sub> | **-0.10%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.02%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.40%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.47%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+3.21%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 19/21 | **+0.98%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+2.16%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+4.06%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 28/32 | **+0.14%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.43%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+2.25%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 33/36 | **+0.34%**<br><sub>97.7% wt · 32/34 subcats</sub> | **+1.71%**<br><sub>97.7% wt · 32/34 subcats</sub> | **+2.91%**<br><sub>85.4% wt · 29/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 41/44 | **+0.30%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.09%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+2.41%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 28/31 | **-0.25%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.18%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.10%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.10%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.48%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.29%**<br><sub>100.0% wt · 20/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 3/9 | **+0.00%**<br><sub>67.0% wt · 5/7 subcats</sub> | **+0.00%**<br><sub>67.0% wt · 5/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 74,249 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,964 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 19 / 21 | 90.5% | 86,929 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 28 / 32 | 87.5% | 160,792 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 24,045 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 33 / 36 | 91.7% | 21,437 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 41 / 44 | 93.2% | 386,253 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 28 / 31 | 90.3% | 167,613 rows | 🟡 **Partial Success** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,118 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 3 / 9 | 33.3% | 19 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,582) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) | ✅ (8,632) | ✅ (8,669) | ❌ MISSING |
| `Arden` | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) | ✅ (3,291) | ✅ (3,291) | ❌ MISSING |
| `Basdas` | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ✅ (2,545) | ✅ (2,545) | ❌ MISSING |
| `Baskent` | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (92) | ✅ (92) | ❌ MISSING |
| `BizimMarket` | ✅ (1,581) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) | ✅ (1,544) | ✅ (1,580) | ❌ MISSING |
| `Cagri` | ✅ (7,205) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) | ✅ (7,201) | ✅ (7,297) | ❌ MISSING |
| `CarrefourSA` | ✅ (3,928) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) | ✅ (3,679) | ✅ (3,711) | ❌ MISSING |
| `Getir` | ❌ MISSING | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurmar` | ✅ (3,426) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) | ✅ (3,338) | ✅ (3,365) | ❌ MISSING |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,964) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) | ✅ (4,903) | ✅ (4,899) | ❌ MISSING |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,619) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) | ✅ (2,633) | ✅ (2,635) | ❌ MISSING |
| `Kale` | ✅ (3,313) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) | ✅ (3,261) | ✅ (3,264) | ❌ MISSING |
| `Kim` | ✅ (2,269) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) | ✅ (2,226) | ✅ (2,228) | ❌ MISSING |
| `Macrocenter` | ✅ (8,001) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) | ✅ (7,803) | ✅ (7,904) | ❌ MISSING |
| `Marketzade` | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) | ✅ (2,715) | ✅ (2,714) | ❌ MISSING |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,313) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) | ✅ (5,484) | ✅ (5,562) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Sariyer` | ✅ (6,324) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) | ✅ (6,340) | ✅ (6,353) | ❌ MISSING |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ❌ MISSING |
| `sehzade` | ✅ (8,214) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) | ✅ (8,232) | ✅ (8,335) | ❌ MISSING |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING |
| `AntalyaHurses` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING |
| `Butikicki` | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `IyiSarap` | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `KarekodMigros` | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (570) | ✅ (570) | ❌ MISSING |
| `KarekodSigara` | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (146) | ✅ (146) | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `TekelList` | ✅ (873) | ✅ (873) | ✅ (858) | ✅ (858) | ✅ (858) | ✅ (858) | ❌ MISSING |
| `WOWTURKEY` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (59) | ✅ (59) | ❌ MISSING |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ❌ MISSING | ✅ (3,543) | ✅ (3,519) | ✅ (3,503) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Avva` | ❌ MISSING | ✅ (1,589) | ✅ (1,583) | ✅ (1,595) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Bershka/ProductData` | ❌ MISSING | ✅ (5,116) | ✅ (5,051) | ✅ (4,989) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Civil` | ❌ MISSING | ✅ (8,552) | ✅ (8,470) | ✅ (10,525) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Colins` | ❌ MISSING | ✅ (5,778) | ✅ (5,758) | ✅ (5,743) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Defacto` | ❌ MISSING | ✅ (9,017) | ✅ (8,801) | ✅ (8,853) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DryCenter` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DryCleanExpress` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `H&M` | ❌ MISSING | ✅ (16,674) | ✅ (16,809) | ✅ (16,807) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Koton` | ❌ MISSING | ✅ (34,240) | ✅ (32,524) | ✅ (31,674) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `LCWaikiki` | ❌ MISSING | ✅ (19,451) | ✅ (19,365) | ✅ (19,157) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Loft` | ❌ MISSING | ✅ (4,834) | ✅ (4,817) | ✅ (4,803) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Lufian` | ❌ MISSING | ✅ (2,718) | ✅ (2,694) | ✅ (2,486) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mudo` | ❌ MISSING | ✅ (2,110) | ✅ (2,063) | ✅ (2,077) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (6,655) | ✅ (6,602) | ✅ (6,601) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PullandBear` | ❌ MISSING | ✅ (2,684) | ✅ (2,615) | ✅ (2,606) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Stradivarius` | ❌ MISSING | ✅ (3,867) | ✅ (3,855) | ✅ (4,041) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Temiz` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TerzilerOdasi` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Vakko` | ❌ MISSING | ✅ (7,451) | ✅ (7,424) | ✅ (7,496) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Zara` | ❌ MISSING | ✅ (7,181) | ✅ (7,113) | ✅ (7,180) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `adL` | ❌ MISSING | ✅ (2,876) | ✅ (2,808) | ✅ (2,846) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `addax` | ❌ MISSING | ✅ (1,536) | ✅ (1,525) | ✅ (1,507) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `beymenclub` | ❌ MISSING | ✅ (1,809) | ✅ (1,802) | ✅ (1,797) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (19/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Armut` | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ❌ MISSING |
| `Aygaz` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `EPDK` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ✅ (52,183) | ✅ (51,850) | ✅ (51,834) | ✅ (51,649) | ✅ (51,620) | ✅ (51,547) | ❌ MISSING |
| `Hepsiemlak` | ✅ (43,809) | ✅ (52,778) | ✅ (34,758) | ✅ (52,661) | ✅ (34,740) | ✅ (34,736) | ❌ MISSING |
| `IGDAS` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `ISKI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `IZSU` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milangaz` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `Mogaz` | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING |
| `Odunal` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (28/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,540) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,751) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23,248) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,249) | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) | ✅ (1,283) | ✅ (2,889) | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (250) | ✅ (249) | ✅ (249) | ✅ (248) | ✅ (248) | ✅ (283) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,322) | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) | ✅ (2,321) | ✅ (3,418) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,063) | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) | ✅ (19,064) | ✅ (19,064) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (2,087) | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) | ✅ (2,106) | ✅ (2,180) | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (171) | ✅ (171) | ✅ (171) | ✅ (269) | ✅ (285) | ✅ (286) | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,280) | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) | ✅ (8,277) | ✅ (8,261) | ❌ MISSING |
| `Getir` | ❌ MISSING | ✅ (906) | ✅ (903) | ✅ (904) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,446) | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) | ✅ (1,445) | ✅ (1,447) | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (1,037) | ✅ (1,030) | ✅ (991) | ✅ (987) | ✅ (977) | ✅ (1,024) | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,342) | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) | ✅ (4,299) | ✅ (4,287) | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (20,288) | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) | ✅ (20,398) | ✅ (20,398) | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (21,535) | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) | ✅ (21,154) | ✅ (21,476) | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,421) | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,633) | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) | ✅ (3,504) | ✅ (3,533) | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (483) | ✅ (471) | ✅ (463) | ✅ (458) | ✅ (469) | ✅ (464) | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (514) | ✅ (513) | ✅ (660) | ✅ (613) | ✅ (591) | ✅ (569) | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (25,425) | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) | ✅ (23,792) | ✅ (23,740) | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,388) | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) | ✅ (3,381) | ✅ (3,385) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Baymedikal` | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Getir` | ❌ MISSING | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,047) | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ❌ MISSING |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (137) | ✅ (137) | ❌ MISSING |
| `LensOptik` | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ❌ MISSING |
| `LensOptikal` | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ❌ MISSING |
| `Lensci` | ✅ (64) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Medikalcim` | ✅ (720) | ✅ (720) | ✅ (720) | ✅ (725) | ✅ (716) | ✅ (716) | ❌ MISSING |
| `Poylin` | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) | ✅ (5,813) | ✅ (6,205) | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (33/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ❌ MISSING |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (52) | ✅ (28) | ✅ (55) | ✅ (46) | ✅ (43) | ✅ (44) | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (15) | ✅ (14) | ✅ (13) | ✅ (15) | ✅ (11) | ✅ (16) | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (43) | ✅ (38) | ✅ (36) | ✅ (42) | ✅ (49) | ✅ (37) | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (8) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) | ✅ (3) | ✅ (1) | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (45) | ✅ (46) | ✅ (46) | ✅ (43) | ✅ (48) | ✅ (50) | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (94) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (94) | ✅ (94) | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (41/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Apple` | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING |
| `AppleTR` | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) | ✅ (1,169) | ✅ (1,169) | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Arcelik` | ✅ (428) | ✅ (454) | ✅ (454) | ✅ (485) | ✅ (431) | ✅ (432) | ❌ MISSING |
| `Beko` | ✅ (437) | ✅ (437) | ✅ (433) | ✅ (419) | ✅ (406) | ✅ (447) | ❌ MISSING |
| `Beymen` | ✅ (12,423) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) | ✅ (12,509) | ✅ (12,507) | ❌ MISSING |
| `Casper` | ✅ (210) | ✅ (210) | ✅ (210) | ✅ (203) | ✅ (190) | ✅ (186) | ❌ MISSING |
| `DR` | ✅ (1,719) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) | ✅ (1,674) | ✅ (1,662) | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `GAIN` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ✅ (4,472) | ✅ (4,472) | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,176) | ❌ MISSING |
| `HBOMax` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Huawei` | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING |
| `Itopya` | ✅ (2,257) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) | ✅ (2,220) | ✅ (2,225) | ❌ MISSING |
| `Kablonet` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MUBI` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Milleni` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `MonsterNotebook` | ✅ (245) | ✅ (245) | ❌ MISSING | ✅ (245) | ✅ (245) | ✅ (245) | ❌ MISSING |
| `NetGSM` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Netflix` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,293) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) | ✅ (1,290) | ✅ (1,352) | ❌ MISSING |
| `Samsung` | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING |
| `Spotify` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Superonline` | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (142) | ❌ MISSING |
| `TVPlus` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Tabii` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Teknosa` | ✅ (350,525) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) | ✅ (350,692) | ✅ (352,002) | ❌ MISSING |
| `Tivibu` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) | ✅ (420) | ✅ (420) | ❌ MISSING |
| `TurkTelekomEmagaza` | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) | ✅ (133) | ✅ (130) | ❌ MISSING |
| `Turkcell` | ✅ (221) | ✅ (213) | ✅ (221) | ✅ (221) | ✅ (221) | ✅ (220) | ❌ MISSING |
| `TurkcellPasaj` | ✅ (824) | ✅ (808) | ✅ (799) | ✅ (772) | ✅ (765) | ✅ (761) | ❌ MISSING |
| `Vestel` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Vodafone` | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING |
| `VodafoneMagaza` | ✅ (2,808) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) | ✅ (2,817) | ✅ (2,826) | ❌ MISSING |
| `Xiaomi` | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) | ✅ (574) | ✅ (587) | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (28/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Avansas` | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) | ✅ (499) | ✅ (504) | ❌ MISSING |
| `Biletinial` | ✅ (1,773) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) | ✅ (1,380) | ✅ (1,546) | ❌ MISSING |
| `DR` | ✅ (111,241) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) | ✅ (119,213) | ✅ (117,734) | ❌ MISSING |
| `Decathlon` | ✅ (3,168) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) | ✅ (3,169) | ✅ (3,168) | ❌ MISSING |
| `Diyanet` | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING |
| `DugunBuketi` | ✅ (1,707) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) | ✅ (1,731) | ✅ (1,692) | ❌ MISSING |
| `DugunCom` | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) | ✅ (289) | ✅ (296) | ❌ MISSING |
| `Getir` | ❌ MISSING | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Grupanya` | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) | ✅ (72) | ✅ (67) | ❌ MISSING |
| `HisarTurizm` | ✅ (725) | ✅ (722) | ✅ (722) | ✅ (708) | ✅ (704) | ✅ (686) | ❌ MISSING |
| `IVHO` | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Jolly` | ✅ (496) | ✅ (493) | ✅ (518) | ✅ (543) | ✅ (553) | ✅ (550) | ❌ MISSING |
| `KidZania` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Korayspor` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `MACFit` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Nezih` | ✅ (12,256) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) | ✅ (12,107) | ✅ (12,047) | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petchef` | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) | ✅ (343) | ✅ (343) | ❌ MISSING |
| `Petlebi` | ✅ (8,842) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) | ✅ (8,822) | ✅ (8,782) | ❌ MISSING |
| `Petzzshop` | ✅ (2,982) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) | ❌ MISSING | ✅ (3,034) | ❌ MISSING |
| `SPX` | ✅ (1,597) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) | ✅ (1,327) | ✅ (1,490) | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Sportive` | ✅ (1,322) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) | ✅ (1,219) | ✅ (1,301) | ❌ MISSING |
| `TemizMama` | ✅ (216) | ✅ (216) | ✅ (216) | ✅ (211) | ✅ (210) | ✅ (210) | ❌ MISSING |
| `ToyzzShop` | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ❌ MISSING |
| `VetArt` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,722) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) | ✅ (4,724) | ✅ (4,724) | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ❌ MISSING | ✅ (620) | ✅ (620) | ✅ (620) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MajorChains_Primary` | ❌ MISSING | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Lise` | ❌ MISSING | ✅ (182) | ✅ (182) | ✅ (182) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Ortaokul` | ❌ MISSING | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `OkulComTr_Preschool` | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Open_Education` | ❌ MISSING | ✅ (116) | ✅ (116) | ✅ (116) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Preschool_Education` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Prestigious_HighSchools` | ❌ MISSING | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Primary_Education` | ❌ MISSING | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Private_Primary_School` | ❌ MISSING | ✅ (133) | ✅ (133) | ✅ (133) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Private_University` | ❌ MISSING | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Top_Foundation_Universities` | ❌ MISSING | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (191) | ✅ (190) | ✅ (191) | ✅ (197) | ✅ (202) | ✅ (205) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (497) | ✅ (498) | ✅ (497) | ✅ (496) | ✅ (496) | ✅ (495) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (157) | ✅ (157) | ✅ (157) | ✅ (162) | ✅ (167) | ✅ (167) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (34) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (19) | ✅ (21) | ✅ (22) | ✅ (21) | ✅ (22) | ✅ (23) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) | ✅ (65) | ✅ (65) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (497) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) | ✅ (497) | ✅ (496) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) | ✅ (147) | ✅ (149) | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (67) | ✅ (67) | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (18) | ✅ (20) | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (54) | ✅ (54) | ✅ (56) | ✅ (49) | ✅ (56) | ✅ (54) | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (105) | ✅ (97) | ✅ (95) | ✅ (103) | ✅ (88) | ✅ (90) | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) | ✅ (89) | ✅ (89) | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (3/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-26` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` | `2027-01-01` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ❌ MISSING | ✅ (507) | ✅ (485) | ✅ (447) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ❌ MISSING | ✅ (18,828) | ✅ (18,699) | ✅ (18,762) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ❌ MISSING | ✅ (11,309) | ✅ (11,309) | ✅ (11,252) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermomarket` | ❌ MISSING | ✅ (12,218) | ✅ (12,078) | ✅ (12,161) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Eveshop` | ❌ MISSING | ✅ (8,564) | ✅ (8,564) | ✅ (8,567) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Flormar` | ❌ MISSING | ✅ (376) | ✅ (376) | ✅ (376) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/GoldenRose` | ❌ MISSING | ✅ (1,441) | ✅ (1,441) | ✅ (1,411) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Gratis` | ❌ MISSING | ✅ (13,205) | ✅ (13,202) | ✅ (13,316) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Kozmela` | ❌ MISSING | ✅ (7,961) | ✅ (7,961) | ✅ (7,990) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/LOccitane` | ❌ MISSING | ✅ (470) | ✅ (470) | ✅ (470) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/M&S` | ❌ MISSING | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Pazarium` | ❌ MISSING | ✅ (389) | ✅ (386) | ✅ (385) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Rossmann` | ❌ MISSING | ✅ (9,572) | ✅ (9,553) | ✅ (9,584) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Watsons` | ❌ MISSING | ✅ (8,197) | ✅ (8,197) | ✅ (8,203) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Daycare/ChildcareServices` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Daycare/Daycare` | ❌ MISSING | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Daycare/KreslerCom` | ❌ MISSING | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ❌ MISSING | ✅ (1,276) | ✅ (1,275) | ✅ (1,275) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ❌ MISSING | ✅ (64) | ✅ (64) | ✅ (67) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jewelry/Altinbas` | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jewelry/Gold` | ❌ MISSING | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ❌ MISSING | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ✅ (15,488) | ✅ (15,478) | ✅ (15,480) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ❌ MISSING | ✅ (168) | ✅ (168) | ✅ (162) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Bagmori` | ❌ MISSING | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ❌ MISSING | ✅ (199) | ✅ (195) | ✅ (240) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Derimod` | ❌ MISSING | ✅ (547) | ✅ (541) | ✅ (538) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/AutoExpertise` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/DiyanetHac` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/Dynobil` | ❌ MISSING | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/IstanbulBarosu` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/Legal` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/Mediation` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/Notary` | ❌ MISSING | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/NotaryRealEstate` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/NotaryVehicle` | ❌ MISSING | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/Tuvturk` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/ValuablePapers` | ❌ MISSING | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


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
| `04_Housing` | `Odunmarket` | ❌ MISSING |
| `04_Housing` | `Tetik` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/LCW Home` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Train` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
| `09_Recreation` | `Getir` | ❌ MISSING |
| `09_Recreation` | `Pazarama` | ❌ MISSING |
| `09_Recreation` | `Petzzshop` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-29)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `04_Housing` | `Hepsiemlak` | 52,661 | 34,740 | -17,921 | **-34.0%** | ⚠️ Partial Loss |
| `02_Alcohol_Tobacco` | `MilliGazete` | 104 | 72 | -32 | **-30.8%** | ⚠️ Partial Loss |
| `07_Transport` | `PublicTransportation/Flights/EnuygunInternational` | 15 | 11 | -4 | **-26.7%** | ⚠️ Partial Loss |
| `11_Restaurants` | `Restaurants/Starbucks` | 103 | 88 | -15 | **-14.6%** | ⚠️ Partial Loss |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 659 | 570 | -89 | **-13.5%** | ⚠️ Partial Loss |
| `08_Communication` | `Arcelik` | 485 | 431 | -54 | **-11.1%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (69 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **69** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **68** | 5,626 |
| `06_Health` | `KSHFT` | 2026-10-25 | **67** | 8,046 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **67** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **66** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **66** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **66** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **65** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **65** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **65** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **65** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **65** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **65** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **64** | 59 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **61** | 695 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **61** | 155 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **61** | 82 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **61** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **61** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **61** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **60** | 322 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **60** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **55** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **53** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **53** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **50** | 44 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **41** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **40** | 11 |
| `11_Restaurants` | `Restaurants/Anzelha` | 2026-11-21 | **39** | 54 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **39** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **35** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **33** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **30** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **29** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **29** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **29** | 44 |
| `07_Transport` | `VehiclePrices/Hyundai` | 2026-12-02 | **29** | 35 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **28** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **27** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **27** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **27** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **27** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **23** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **23** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **23** | 15 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **21** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **21** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **21** | 80 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **16** | 7,761 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **12** | 56 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **10** | 26 |
| `01_Food` | `Tarım Kredi Kooperatif` | 2026-12-22 | **9** | 330 |
| `06_Health` | `Poylin` | 2026-12-23 | **8** | 159 |
| `05_Furnishings` | `HomeGoods/OnlineKombi` | 2026-12-23 | **8** | 85 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **8** | 35 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **8** | 19 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-24 | **7** | 1,502 |
| `07_Transport` | `FuelAndTariffs/PetrolOfisi` | 2026-12-24 | **7** | 164 |
| `06_Health` | `GozumOptik` | 2026-12-24 | **7** | 31 |
| `05_Furnishings` | `HomeGoods/Istikbal` | 2026-12-25 | **6** | 1,265 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-25 | **6** | 301 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-26 | **5** | 145 |
| `11_Restaurants` | `Restaurants/Burger King` | 2026-12-26 | **5** | 104 |
| `11_Restaurants` | `Restaurants/Komagene` | 2026-12-26 | **5** | 61 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/HanCivata` | 2026-12-27 | **4** | 1,085 |
| `09_Recreation` | `Petchef` | 2026-12-27 | **4** | 343 |
| `06_Health` | `LensOptikal` | 2026-12-27 | **4** | 105 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-12-28 | **3** | 858 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-12-28 | **3** | 91 |

</details>
