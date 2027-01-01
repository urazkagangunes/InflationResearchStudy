# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-31` | **Updated At:** `2027-01-01 04:09:28` | **Overall Success:** `236/342` (**69.0%**) | **Total Items Collected:** `912,313`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-31) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-31`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.07%** today (`1d`), **+0.32%** this week (`7d`), **+1.35%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `102.04` (base `2026-11-24=100`) | **Cumulative:** `+2.04%` | **Month-to-Date (`2026-12`):** `+1.97%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-30` | Weekly (7d)<br>`vs 2026-12-24` | Monthly (30d)<br>`vs 2026-12-01` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.07%** | **+0.32%** | **+1.35%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.06% | +0.06% | +0.87% |
| **Simple Average** *(Carli — equal product weight)* | +0.16% | +2.14% | +0.62% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.02% | +0.18% | +0.20% |
| **Rent Only** *(Housing `0411`)* | -0.01% | +3.19% | +6.68% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.07%** | **+0.55%** | **+1.74%** |
| **Matched Products** *(same item on both dates)* | 759,103 | 730,390 | 349,289 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 84.8% | 84.4% | 83.8% |
| **Subcategory Coverage** *(COICOP subcategories)* | 316/428 (73.8%) | 314/428 (73.4%) | 304/428 (71.0%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 7.9% Up · 🔻 1.4% Down · ➖ 90.7% Same | 🔺 20.2% Up · 🔻 4.8% Down · ➖ 75.0% Same | 🔺 15.5% Up · 🔻 13.3% Down · ➖ 71.2% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **+0.09%**<br><sub>100.0% wt · 130/130 subcats</sub> | **-0.17%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.46%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.28%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+3.21%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 20/21 | **-0.01%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+1.85%**<br><sub>96.9% wt · 9/14 subcats</sub> | **+4.19%**<br><sub>96.9% wt · 9/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 27/32 | **-0.06%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.24%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+1.23%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.25%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 31/36 | **-1.20%**<br><sub>99.4% wt · 32/34 subcats</sub> | **-0.12%**<br><sub>97.2% wt · 30/34 subcats</sub> | **+0.18%**<br><sub>94.6% wt · 25/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 41/44 | **+0.17%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+1.24%**<br><sub>100.0% wt · 11/11 subcats</sub> | **+0.48%**<br><sub>100.0% wt · 11/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 29/31 | **+0.46%**<br><sub>100.0% wt · 30/30 subcats</sub> | **+0.17%**<br><sub>100.0% wt · 30/30 subcats</sub> | **-0.31%**<br><sub>95.7% wt · 27/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **+0.92%**<br><sub>100.0% wt · 20/20 subcats</sub> | **+0.19%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-1.33%**<br><sub>100.0% wt · 18/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 3/9 | **+0.00%**<br><sub>67.0% wt · 5/7 subcats</sub> | **+0.00%**<br><sub>67.0% wt · 5/7 subcats</sub> | **+0.16%**<br><sub>67.0% wt · 5/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 18 / 24 | 75.0% | 74,774 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 3,964 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 20 / 21 | 95.2% | 86,853 rows | 🟡 **Partial Success** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 27 / 32 | 84.4% | 140,657 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 24,438 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 31 / 36 | 86.1% | 21,372 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 41 / 44 | 93.2% | 387,686 rows | 🟡 **Partial Success** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 29 / 31 | 93.5% | 169,425 rows | 🟡 **Partial Success** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,125 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 3 / 9 | 33.3% | 19 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) | ✅ (8,632) | ✅ (8,669) |
| `Arden` | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) | ✅ (3,291) | ✅ (3,291) |
| `Basdas` | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ✅ (2,545) | ✅ (2,545) |
| `Baskent` | ✅ (92) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (92) | ✅ (92) |
| `BizimMarket` | ✅ (1,596) | ✅ (1,592) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) | ✅ (1,544) | ✅ (1,580) |
| `Cagri` | ✅ (7,189) | ✅ (7,198) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) | ✅ (7,201) | ✅ (7,297) |
| `CarrefourSA` | ❌ MISSING | ✅ (3,922) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) | ✅ (3,679) | ✅ (3,711) |
| `Getir` | ✅ (6,352) | ✅ (4,149) | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) | ❌ MISSING | ❌ MISSING |
| `Gurmar` | ✅ (3,429) | ✅ (3,410) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) | ✅ (3,338) | ✅ (3,365) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,968) | ✅ (4,974) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) | ✅ (4,903) | ✅ (4,899) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,625) | ✅ (2,627) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) | ✅ (2,633) | ✅ (2,635) |
| `Kale` | ✅ (3,304) | ✅ (3,297) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) | ✅ (3,261) | ✅ (3,264) |
| `Kim` | ✅ (2,242) | ✅ (2,275) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) | ✅ (2,226) | ✅ (2,228) |
| `Macrocenter` | ✅ (7,787) | ✅ (8,045) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) | ✅ (7,803) | ✅ (7,904) |
| `Marketzade` | ✅ (2,732) | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) | ✅ (2,715) | ✅ (2,714) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,257) | ✅ (5,340) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) | ✅ (5,484) | ✅ (5,562) |
| `Pazarama` | ✅ (10,886) | ✅ (10,890) | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) | ❌ MISSING | ❌ MISSING |
| `Sariyer` | ✅ (6,305) | ✅ (6,308) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) | ✅ (6,340) | ✅ (6,353) |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,217) | ✅ (8,225) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) | ✅ (8,232) | ✅ (8,335) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) |
| `AydinHavadisleri` | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (570) | ✅ (570) |
| `KarekodSigara` | ❌ MISSING | ❌ MISSING | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) |
| `MilliGazete` | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (72) | ✅ (72) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (146) | ✅ (146) |
| `RizeTakip` | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ❌ MISSING | ❌ MISSING | ✅ (873) | ✅ (858) | ✅ (858) | ✅ (858) | ✅ (858) |
| `WOWTURKEY` | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (59) | ✅ (59) |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,546) | ✅ (3,570) | ✅ (3,543) | ✅ (3,519) | ✅ (3,503) | ❌ MISSING | ❌ MISSING |
| `Avva` | ✅ (1,561) | ✅ (1,606) | ✅ (1,589) | ✅ (1,583) | ✅ (1,595) | ❌ MISSING | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,109) | ✅ (5,091) | ✅ (5,116) | ✅ (5,051) | ✅ (4,989) | ❌ MISSING | ❌ MISSING |
| `Civil` | ✅ (9,127) | ✅ (8,555) | ✅ (8,552) | ✅ (8,470) | ✅ (10,525) | ❌ MISSING | ❌ MISSING |
| `Colins` | ✅ (5,764) | ✅ (5,799) | ✅ (5,778) | ✅ (5,758) | ✅ (5,743) | ❌ MISSING | ❌ MISSING |
| `Defacto` | ✅ (9,200) | ✅ (9,007) | ✅ (9,017) | ✅ (8,801) | ✅ (8,853) | ❌ MISSING | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `H&M` | ✅ (16,569) | ✅ (16,583) | ✅ (16,674) | ✅ (16,809) | ✅ (16,807) | ❌ MISSING | ❌ MISSING |
| `Koton` | ✅ (33,105) | ✅ (33,590) | ✅ (34,240) | ✅ (32,524) | ✅ (31,674) | ❌ MISSING | ❌ MISSING |
| `LCWaikiki` | ✅ (19,059) | ✅ (18,994) | ✅ (19,451) | ✅ (19,365) | ✅ (19,157) | ❌ MISSING | ❌ MISSING |
| `Loft` | ✅ (4,845) | ✅ (4,872) | ✅ (4,834) | ✅ (4,817) | ✅ (4,803) | ❌ MISSING | ❌ MISSING |
| `Lufian` | ✅ (2,643) | ✅ (2,638) | ✅ (2,718) | ✅ (2,694) | ✅ (2,486) | ❌ MISSING | ❌ MISSING |
| `Mudo` | ✅ (2,115) | ✅ (2,101) | ✅ (2,110) | ✅ (2,063) | ✅ (2,077) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (6,616) | ✅ (6,618) | ✅ (6,655) | ✅ (6,602) | ✅ (6,601) | ❌ MISSING | ❌ MISSING |
| `PullandBear` | ✅ (2,674) | ✅ (2,667) | ✅ (2,684) | ✅ (2,615) | ✅ (2,606) | ❌ MISSING | ❌ MISSING |
| `Stradivarius` | ✅ (3,987) | ✅ (4,046) | ✅ (3,867) | ✅ (3,855) | ✅ (4,041) | ❌ MISSING | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Vakko` | ✅ (7,405) | ✅ (7,397) | ✅ (7,451) | ✅ (7,424) | ✅ (7,496) | ❌ MISSING | ❌ MISSING |
| `Zara` | ✅ (7,286) | ✅ (7,259) | ✅ (7,181) | ✅ (7,113) | ✅ (7,180) | ❌ MISSING | ❌ MISSING |
| `adL` | ✅ (2,739) | ✅ (2,732) | ✅ (2,876) | ✅ (2,808) | ✅ (2,846) | ❌ MISSING | ❌ MISSING |
| `addax` | ✅ (1,582) | ✅ (1,587) | ✅ (1,536) | ✅ (1,525) | ✅ (1,507) | ❌ MISSING | ❌ MISSING |
| `beymenclub` | ✅ (1,816) | ✅ (1,804) | ✅ (1,809) | ✅ (1,802) | ✅ (1,797) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (20/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7) |
| `Armut` | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ❌ MISSING | ✅ (68) |
| `Aygaz` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) |
| `Baskentgaz` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `EPDK` | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ✅ (16) |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (51,620) | ✅ (51,547) |
| `Hepsiemlak` | ✅ (17,763) | ❌ MISSING | ✅ (52,778) | ✅ (34,758) | ✅ (34,864) | ✅ (34,740) | ✅ (34,736) |
| `IGDAS` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `ISKI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `IZSU` | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Ipragaz` | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING | ✅ (84) |
| `Izmirgaz` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |
| `Komurdeposu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Milangaz` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) |
| `Mogaz` | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING | ✅ (81) |
| `Odunal` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (1) |
| `Ulusoy` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `Yakgelsin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (27/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,540) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23,248) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ❌ MISSING | ❌ MISSING | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) | ✅ (1,283) | ✅ (2,889) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ❌ MISSING | ❌ MISSING | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) |
| `ConstructionSuppliesMarkets/Hausmart` | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ✅ (248) | ✅ (248) | ✅ (283) |
| `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING | ✅ (6,268) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ❌ MISSING | ❌ MISSING | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) |
| `ConstructionSuppliesMarkets/Nalburadam` | ❌ MISSING | ❌ MISSING | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) | ✅ (2,321) | ✅ (3,418) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ❌ MISSING | ❌ MISSING | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) | ✅ (19,064) | ✅ (19,064) |
| `ConstructionSuppliesMarkets/Nalburtek` | ❌ MISSING | ❌ MISSING | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ❌ MISSING | ❌ MISSING | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) | ✅ (2,106) | ✅ (2,180) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ❌ MISSING | ❌ MISSING | ✅ (171) | ✅ (171) | ✅ (269) | ✅ (285) | ✅ (286) |
| `ConstructionSuppliesMarkets/yapimaks` | ❌ MISSING | ❌ MISSING | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) | ✅ (8,277) | ✅ (8,261) |
| `Getir` | ✅ (903) | ✅ (903) | ✅ (906) | ✅ (903) | ✅ (904) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Armut` | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) | ✅ (1,445) | ✅ (1,447) |
| `HomeGoods/Chakra` | ❌ MISSING | ❌ MISSING | ✅ (1,030) | ✅ (991) | ✅ (987) | ✅ (977) | ✅ (1,024) |
| `HomeGoods/EnglishHome` | ❌ MISSING | ❌ MISSING | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) | ✅ (4,299) | ✅ (4,287) |
| `HomeGoods/Ikea` | ❌ MISSING | ❌ MISSING | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) | ✅ (20,398) | ✅ (20,398) |
| `HomeGoods/Istikbal` | ❌ MISSING | ❌ MISSING | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) |
| `HomeGoods/Karaca` | ❌ MISSING | ❌ MISSING | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) | ✅ (21,154) | ✅ (21,476) |
| `HomeGoods/LCW Home` | ❌ MISSING | ❌ MISSING | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ❌ MISSING | ❌ MISSING | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) | ✅ (3,504) | ✅ (3,533) |
| `HomeGoods/MediaMarkt` | ❌ MISSING | ❌ MISSING | ✅ (471) | ✅ (463) | ✅ (458) | ✅ (469) | ✅ (464) |
| `HomeGoods/OnlineKombi` | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ❌ MISSING | ❌ MISSING | ✅ (513) | ✅ (660) | ✅ (613) | ✅ (591) | ✅ (569) |
| `HomeGoods/Vestel` | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) |
| `HomeGoods/Vivense` | ❌ MISSING | ❌ MISSING | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) | ✅ (23,792) | ✅ (23,740) |
| `HomeGoods/jysk` | ❌ MISSING | ❌ MISSING | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) | ✅ (3,381) | ✅ (3,385) |
| `Pazarama` | ✅ (35,955) | ✅ (35,924) | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) |
| `Fizyoterapistimiz` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING |
| `GozumOptik` | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,047) |
| `KasTipMerkezi` | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) |
| `LensMarket` | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (137) | ✅ (137) |
| `LensOptik` | ❌ MISSING | ❌ MISSING | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) |
| `LensOptikal` | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) |
| `Lensci` | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ✅ (720) | ✅ (720) | ✅ (725) | ✅ (716) | ✅ (716) |
| `Poylin` | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) |
| `Selcukecza` | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) | ✅ (5,813) | ✅ (6,205) |
| `SgkKatilimPayi` | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (31/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (22,983) | ✅ (23,019) | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Boat` | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ❌ MISSING | ✅ (50) | ✅ (28) | ✅ (55) | ✅ (46) | ✅ (43) | ✅ (44) |
| `PublicTransportation/Flights/EnuygunInternational` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (13) | ✅ (15) | ✅ (11) | ✅ (16) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ❌ MISSING | ✅ (40) | ✅ (38) | ✅ (36) | ✅ (42) | ✅ (49) | ✅ (37) |
| `PublicTransportation/Minibus` | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ❌ MISSING | ✅ (10) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ❌ MISSING | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) | ✅ (3) | ✅ (1) |
| `Services/EtasNakliyat` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ❌ MISSING | ✅ (42) | ✅ (46) | ✅ (46) | ✅ (43) | ✅ (48) | ✅ (50) |
| `VehiclePrices/Decathlon` | ❌ MISSING | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (94) | ✅ (94) |
| `VehiclePrices/Euromaster` | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `VehiclePrices/Renault` | ❌ MISSING | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `VehiclePrices/Salcano` | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (41/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Apple` | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING | ✅ (545) |
| `AppleTR` | ❌ MISSING | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) | ❌ MISSING | ✅ (1,169) |
| `AppleTVPlus` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Arcelik` | ❌ MISSING | ✅ (456) | ✅ (454) | ✅ (454) | ✅ (485) | ❌ MISSING | ✅ (432) |
| `Beko` | ❌ MISSING | ✅ (447) | ✅ (437) | ✅ (433) | ✅ (419) | ❌ MISSING | ✅ (447) |
| `Beymen` | ❌ MISSING | ✅ (12,351) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) | ❌ MISSING | ✅ (12,507) |
| `Casper` | ❌ MISSING | ✅ (201) | ✅ (210) | ✅ (210) | ✅ (203) | ❌ MISSING | ✅ (186) |
| `DR` | ❌ MISSING | ✅ (1,695) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) | ❌ MISSING | ✅ (1,662) |
| `DisneyPlus` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `GAIN` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `GIBIRNet` | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING | ✅ (22) |
| `GSMIletisim` | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ✅ (4,472) |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ❌ MISSING | ✅ (4,176) |
| `HBOMax` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) |
| `Huawei` | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING | ✅ (590) |
| `Itopya` | ❌ MISSING | ✅ (2,271) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) | ❌ MISSING | ✅ (2,225) |
| `Kablonet` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) |
| `MUBI` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Milleni` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) |
| `MonsterNotebook` | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ❌ MISSING | ✅ (245) |
| `NetGSM` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) |
| `Netflix` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Pazarama` | ✅ (8,164) | ✅ (8,186) | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) | ❌ MISSING | ❌ MISSING |
| `PozitifTeknoloji` | ❌ MISSING | ✅ (1,297) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) | ❌ MISSING | ✅ (1,352) |
| `Samsung` | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING | ✅ (307) |
| `Spotify` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Superonline` | ❌ MISSING | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ❌ MISSING | ✅ (142) |
| `TVPlus` | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) |
| `Tabii` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) |
| `Teknosa` | ❌ MISSING | ✅ (354,546) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) | ❌ MISSING | ✅ (352,002) |
| `Tivibu` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING | ✅ (14) |
| `TurkTelekom` | ❌ MISSING | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) | ❌ MISSING | ✅ (420) |
| `TurkTelekomEmagaza` | ❌ MISSING | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) | ❌ MISSING | ✅ (130) |
| `Turkcell` | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING | ✅ (220) |
| `TurkcellPasaj` | ❌ MISSING | ✅ (833) | ✅ (808) | ✅ (799) | ✅ (772) | ❌ MISSING | ✅ (761) |
| `Vestel` | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ✅ (63) |
| `Vodafone` | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING | ✅ (109) |
| `VodafoneMagaza` | ❌ MISSING | ✅ (2,792) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) | ❌ MISSING | ✅ (2,826) |
| `Xiaomi` | ❌ MISSING | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) | ❌ MISSING | ✅ (587) |
| `YouTubePremium` | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (29/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING | ✅ (155) |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ✅ (27) |
| `Avansas` | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) | ❌ MISSING | ✅ (504) |
| `Biletinial` | ❌ MISSING | ✅ (1,961) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) | ❌ MISSING | ✅ (1,546) |
| `DR` | ❌ MISSING | ✅ (116,840) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) | ❌ MISSING | ✅ (117,734) |
| `Decathlon` | ❌ MISSING | ✅ (3,165) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) | ❌ MISSING | ✅ (3,168) |
| `Diyanet` | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) |
| `DugunBuketi` | ❌ MISSING | ✅ (1,734) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) | ❌ MISSING | ✅ (1,692) |
| `DugunCom` | ❌ MISSING | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) | ❌ MISSING | ✅ (296) |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING | ❌ MISSING |
| `Grupanya` | ❌ MISSING | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) | ❌ MISSING | ✅ (67) |
| `HisarTurizm` | ❌ MISSING | ✅ (734) | ✅ (722) | ✅ (722) | ✅ (708) | ❌ MISSING | ✅ (686) |
| `IVHO` | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING | ✅ (695) |
| `IstanbulAkvaryum` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING | ✅ (26) |
| `Jolly` | ❌ MISSING | ✅ (518) | ✅ (493) | ✅ (518) | ✅ (543) | ❌ MISSING | ✅ (550) |
| `KidZania` | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) |
| `Korayspor` | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ✅ (8) |
| `MACFit` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) |
| `Milli_Piyango` | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) |
| `Nezih` | ❌ MISSING | ✅ (12,163) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) | ❌ MISSING | ✅ (12,047) |
| `Pazarama` | ✅ (28,254) | ✅ (28,327) | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) | ❌ MISSING | ❌ MISSING |
| `Petchef` | ❌ MISSING | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) | ❌ MISSING | ✅ (343) |
| `Petlebi` | ❌ MISSING | ✅ (8,723) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) | ❌ MISSING | ✅ (8,782) |
| `Petzzshop` | ❌ MISSING | ✅ (2,988) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) | ❌ MISSING | ✅ (3,034) |
| `SPX` | ❌ MISSING | ✅ (1,628) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) | ❌ MISSING | ✅ (1,490) |
| `SporIstanbul` | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (82) |
| `Sportive` | ❌ MISSING | ✅ (1,324) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) | ❌ MISSING | ✅ (1,301) |
| `TemizMama` | ❌ MISSING | ✅ (218) | ✅ (216) | ✅ (216) | ✅ (211) | ❌ MISSING | ✅ (210) |
| `ToyzzShop` | ❌ MISSING | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ❌ MISSING | ✅ (10,120) |
| `VetArt` | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ✅ (21) |
| `Zuhal_Muzik` | ❌ MISSING | ✅ (4,714) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) | ❌ MISSING | ✅ (4,724) |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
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

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ❌ MISSING | ✅ (187) | ✅ (190) | ✅ (191) | ✅ (197) | ✅ (202) | ✅ (205) |
| `Accommodations/Hotels/Enuygun/Antalya` | ❌ MISSING | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (496) | ✅ (496) | ✅ (495) |
| `Accommodations/Hotels/Enuygun/Bursa` | ❌ MISSING | ✅ (159) | ✅ (157) | ✅ (157) | ✅ (162) | ✅ (167) | ✅ (167) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (34) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (22) | ✅ (21) | ✅ (22) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ❌ MISSING | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) | ✅ (65) | ✅ (65) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ❌ MISSING | ✅ (497) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Izmir` | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) | ✅ (497) | ✅ (496) |
| `Accommodations/Hotels/Enuygun/Konya` | ❌ MISSING | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) | ✅ (55) | ✅ (55) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) | ✅ (147) | ✅ (149) |
| `Canteens/AkdenizUniversitesi` | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Restaurants/Burger King` | ❌ MISSING | ✅ (103) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `Restaurants/Domino's` | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (67) | ✅ (67) |
| `Restaurants/Komagene` | ❌ MISSING | ✅ (60) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (18) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ❌ MISSING | ✅ (50) | ✅ (54) | ✅ (56) | ✅ (49) | ✅ (56) | ✅ (54) |
| `Restaurants/Starbucks` | ❌ MISSING | ✅ (104) | ✅ (97) | ✅ (95) | ✅ (103) | ✅ (88) | ✅ (90) |
| `Restaurants/Tavuk Dünyası` | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ❌ MISSING | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) | ✅ (89) | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (3/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` | `2026-12-31` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (496) | ✅ (512) | ✅ (507) | ✅ (485) | ✅ (447) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (18,945) | ✅ (18,915) | ✅ (18,828) | ✅ (18,699) | ✅ (18,762) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,306) | ✅ (11,310) | ✅ (11,309) | ✅ (11,309) | ✅ (11,252) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,300) | ✅ (12,260) | ✅ (12,218) | ✅ (12,078) | ✅ (12,161) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,452) | ✅ (8,546) | ✅ (8,564) | ✅ (8,564) | ✅ (8,567) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (371) | ✅ (369) | ✅ (376) | ✅ (376) | ✅ (376) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,444) | ✅ (1,442) | ✅ (1,441) | ✅ (1,441) | ✅ (1,411) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,998) | ✅ (13,154) | ✅ (13,205) | ✅ (13,202) | ✅ (13,316) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (7,925) | ✅ (7,925) | ✅ (7,961) | ✅ (7,961) | ✅ (7,990) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (83) | ✅ (85) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (394) | ✅ (391) | ✅ (389) | ✅ (386) | ✅ (385) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,496) | ✅ (9,522) | ✅ (9,572) | ✅ (9,553) | ✅ (9,584) | ❌ MISSING | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (8,189) | ✅ (8,198) | ✅ (8,197) | ✅ (8,197) | ✅ (8,203) | ❌ MISSING | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING | ❌ MISSING |
| `Getir` | ✅ (1,276) | ✅ (1,276) | ✅ (1,276) | ✅ (1,275) | ✅ (1,275) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (67) | ✅ (67) | ✅ (64) | ✅ (64) | ✅ (67) | ❌ MISSING | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ✅ (15,334) | ✅ (15,463) | ✅ (15,488) | ✅ (15,478) | ✅ (15,480) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (168) | ✅ (168) | ✅ (162) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (216) | ✅ (202) | ✅ (199) | ✅ (195) | ✅ (240) | ❌ MISSING | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (548) | ✅ (550) | ✅ (547) | ✅ (541) | ✅ (538) | ❌ MISSING | ❌ MISSING |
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
| `05_Furnishings` | `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/LCW Home` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Train` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Hyundai` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Renault` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
| `08_Communication` | `Gamegaraj` | ❌ MISSING |
| `08_Communication` | `Pazarama` | ❌ MISSING |
| `08_Communication` | `Troy` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-30)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/IntercityBus/MetroTurizm` | 49 | 37 | -12 | **-24.5%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (63 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


Prices in these files have not changed since the date shown. Fixed tariff lists can be legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.

| Category | Scraper / Store | Identical since | Identical files | Rows |
| :--- | :--- | :---: | :---: | :---: |
| `07_Transport` | `PublicTransportation/Taxi` | 2026-10-20 | **70** | 19 |
| `07_Transport` | `PublicTransportation/Minibus` | 2026-10-20 | **69** | 5,626 |
| `06_Health` | `AduHastanesi` | 2026-10-22 | **68** | 69 |
| `07_Transport` | `FuelAndTariffs/KGM` | 2026-10-24 | **67** | 11,886 |
| `07_Transport` | `FuelAndTariffs/EGO` | 2026-10-24 | **67** | 616 |
| `07_Transport` | `FuelAndTariffs/ESHOT` | 2026-10-24 | **67** | 120 |
| `06_Health` | `ido_org` | 2026-10-27 | **66** | 294 |
| `07_Transport` | `FuelAndTariffs/IETT` | 2026-10-24 | **66** | 72 |
| `06_Health` | `IstanbulLaboratuvarlari` | 2026-10-27 | **66** | 35 |
| `06_Health` | `AntalyaDisKlinik` | 2026-10-27 | **66** | 27 |
| `06_Health` | `Fizyoterapistimiz` | 2026-10-27 | **66** | 11 |
| `06_Health` | `SgkKatilimPayi` | 2026-10-27 | **66** | 11 |
| `07_Transport` | `FuelAndTariffs/TUHIM` | 2026-10-24 | **65** | 59 |
| `09_Recreation` | `IVHO` | 2026-10-31 | **62** | 695 |
| `09_Recreation` | `AnkaraVHO` | 2026-10-31 | **62** | 155 |
| `09_Recreation` | `SporIstanbul` | 2026-10-31 | **62** | 82 |
| `09_Recreation` | `ArnavutkoyBelediyesi` | 2026-10-31 | **62** | 27 |
| `09_Recreation` | `IstanbulAkvaryum` | 2026-10-31 | **62** | 26 |
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **62** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **61** | 322 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **61** | 80 |
| `09_Recreation` | `VetArt` | 2026-11-06 | **56** | 21 |
| `07_Transport` | `PublicTransportation/Boat` | 2026-11-07 | **54** | 131 |
| `06_Health` | `KasTipMerkezi` | 2026-11-08 | **54** | 16 |
| `02_Alcohol_Tobacco` | `RizeTakip` | 2026-11-11 | **51** | 44 |
| `02_Alcohol_Tobacco` | `AlkolFiyatlari` | 2026-11-20 | **42** | 333 |
| `11_Restaurants` | `Restaurants/Publin` | 2026-11-20 | **41** | 11 |
| `07_Transport` | `PublicTransportation/Ferry` | 2026-11-21 | **40** | 18 |
| `02_Alcohol_Tobacco` | `HaberGazetesi` | 2026-11-26 | **36** | 90 |
| `02_Alcohol_Tobacco` | `BirGun` | 2026-11-28 | **34** | 566 |
| `07_Transport` | `VehiclePrices/Toyota` | 2026-12-01 | **31** | 22 |
| `11_Restaurants` | `Restaurants/McDonald's` | 2026-12-02 | **30** | 72 |
| `11_Restaurants` | `Restaurants/Tavuk Dünyası` | 2026-12-02 | **30** | 55 |
| `07_Transport` | `VehiclePrices/Honda` | 2026-12-02 | **30** | 44 |
| `02_Alcohol_Tobacco` | `IyiSarap` | 2026-12-03 | **29** | 507 |
| `11_Restaurants` | `Accommodations/Dormitories/Ankara Üniversitesi` | 2026-12-04 | **28** | 28 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | 2026-12-04 | **28** | 23 |
| `11_Restaurants` | `Accommodations/Dormitories/Özyeğin Üniversitesi` | 2026-12-04 | **28** | 19 |
| `11_Restaurants` | `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | 2026-12-04 | **28** | 13 |
| `07_Transport` | `FuelAndTariffs/EPDKLPG` | 2026-12-08 | **24** | 1,880 |
| `09_Recreation` | `Milli_Piyango` | 2026-12-08 | **24** | 59 |
| `11_Restaurants` | `Accommodations/Dormitories/Bilkent Üniversitesi` | 2026-12-08 | **24** | 15 |
| `02_Alcohol_Tobacco` | `Butikicki` | 2026-12-10 | **22** | 96 |
| `07_Transport` | `VehiclePrices/Euromaster` | 2026-12-10 | **22** | 90 |
| `07_Transport` | `Services/YurticiKargo` | 2026-12-10 | **22** | 80 |
| `06_Health` | `Kav_Ttb` | 2026-12-15 | **17** | 7,761 |
| `02_Alcohol_Tobacco` | `AntalyaHurses` | 2026-12-19 | **13** | 56 |
| `11_Restaurants` | `Restaurants/Aşkana Mantı` | 2026-12-21 | **11** | 26 |
| `06_Health` | `Poylin` | 2026-12-23 | **9** | 159 |
| `11_Restaurants` | `Restaurants/Oses Çiğ Köfte` | 2026-12-23 | **9** | 35 |
| `07_Transport` | `VehiclePrices/Mondial` | 2026-12-23 | **9** | 19 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/TasciYapiMarket` | 2026-12-24 | **8** | 1,502 |
| `06_Health` | `GozumOptik` | 2026-12-24 | **8** | 31 |
| `05_Furnishings` | `HomeGoods/Istikbal` | 2026-12-25 | **7** | 1,265 |
| `05_Furnishings` | `ConstructionSuppliesMarkets/FiltasYapi` | 2026-12-25 | **7** | 301 |
| `02_Alcohol_Tobacco` | `KarekodSigara` | 2026-12-26 | **6** | 145 |
| `11_Restaurants` | `Restaurants/Komagene` | 2026-12-26 | **6** | 61 |
| `06_Health` | `LensOptikal` | 2026-12-27 | **5** | 105 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-12-28 | **4** | 858 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-12-28 | **4** | 91 |
| `06_Health` | `LensOptik` | 2026-12-29 | **3** | 178 |
| `06_Health` | `Lensci` | 2026-12-29 | **3** | 63 |
| `06_Health` | `Armut` | 2026-12-29 | **3** | 16 |

</details>
