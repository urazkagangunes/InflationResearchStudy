# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-30` | **Updated At:** `2026-12-31 03:52:08` | **Overall Success:** `151/342` (**44.2%**) | **Total Items Collected:** `373,984`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-30) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-30`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.33%** today (`1d`), **+0.89%** this week (`7d`), **+2.81%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `102.11` (base `2026-11-24=100`) | **Cumulative:** `+2.11%` | **Month-to-Date (`2026-12`):** `+2.04%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-29` | Weekly (7d)<br>`vs 2026-12-23` | Monthly (30d)<br>`vs 2026-11-30` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.33%** | **+0.89%** | **+2.81%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.10% | +0.42% | +2.20% |
| **Simple Average** *(Carli — equal product weight)* | +0.13% | +0.19% | +1.48% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.03% | +0.23% | +0.93% |
| **Rent Only** *(Housing `0411`)* | +1.64% | +3.60% | +6.39% |
| **Chained CPI** *(compounded daily `1d` links)* | **+0.33%** | **+0.93%** | **+2.04%** |
| **Matched Products** *(same item on both dates)* | 235,085 | 218,852 | 225,187 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 72.8% | 72.8% | 70.7% |
| **Subcategory Coverage** *(COICOP subcategories)* | 267/428 (62.4%) | 267/428 (62.4%) | 264/428 (61.7%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.4% Up · 🔻 0.7% Down · ➖ 97.9% Same | 🔺 3.3% Up · 🔻 2.1% Down · ➖ 94.6% Same | 🔺 16.6% Up · 🔻 7.1% Down · ➖ 76.3% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 18/24 | **-0.09%**<br><sub>100.0% wt · 130/130 subcats</sub> | **-0.10%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+3.02%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.40%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.47%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+3.21%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 2/21 | **+1.64%**<br><sub>59.3% wt · 1/14 subcats</sub> | **+3.60%**<br><sub>59.3% wt · 1/14 subcats</sub> | **+6.39%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 28/32 | **+0.14%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+0.43%**<br><sub>100.0% wt · 54/54 subcats</sub> | **+2.25%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.02%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.26%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 33/36 | **+0.34%**<br><sub>97.7% wt · 32/34 subcats</sub> | **+1.71%**<br><sub>97.7% wt · 32/34 subcats</sub> | **+2.91%**<br><sub>85.4% wt · 29/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/44 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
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
| **`04_Housing`** | 2 / 21 | 9.5% | 86,360 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 28 / 32 | 87.5% | 160,792 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 24,045 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 33 / 36 | 91.7% | 21,437 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 44 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 0 / 31 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,118 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 3 / 9 | 33.3% | 19 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (18/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,631) | ✅ (8,632) | ✅ (8,595) | ✅ (8,582) | ✅ (8,582) | ✅ (8,583) | ✅ (8,632) |
| `Arden` | ✅ (3,312) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,313) | ✅ (3,290) | ✅ (3,291) |
| `Basdas` | ✅ (2,685) | ✅ (2,685) | ✅ (2,541) | ✅ (2,542) | ✅ (2,542) | ✅ (2,542) | ✅ (2,545) |
| `Baskent` | ✅ (92) | ✅ (92) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (92) |
| `BizimMarket` | ✅ (1,611) | ✅ (1,596) | ✅ (1,592) | ✅ (1,605) | ✅ (1,576) | ✅ (1,554) | ✅ (1,544) |
| `Cagri` | ✅ (7,149) | ✅ (7,189) | ✅ (7,198) | ✅ (7,201) | ✅ (7,201) | ✅ (7,202) | ✅ (7,201) |
| `CarrefourSA` | ❌ MISSING | ❌ MISSING | ✅ (3,922) | ✅ (3,928) | ✅ (3,790) | ✅ (3,714) | ✅ (3,679) |
| `Getir` | ✅ (6,210) | ✅ (6,352) | ✅ (4,149) | ✅ (6,333) | ✅ (4,159) | ✅ (6,332) | ❌ MISSING |
| `Gurmar` | ✅ (3,342) | ✅ (3,429) | ✅ (3,410) | ✅ (3,437) | ✅ (3,368) | ✅ (3,422) | ✅ (3,338) |
| `Hakmar` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (4,968) | ✅ (4,968) | ✅ (4,974) | ✅ (4,959) | ✅ (4,877) | ✅ (4,903) | ✅ (4,903) |
| `HappyCenter` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,631) | ✅ (2,625) | ✅ (2,627) | ✅ (2,636) | ✅ (2,636) | ✅ (2,631) | ✅ (2,633) |
| `Kale` | ✅ (3,298) | ✅ (3,304) | ✅ (3,297) | ✅ (3,300) | ✅ (3,220) | ✅ (3,279) | ✅ (3,261) |
| `Kim` | ✅ (2,237) | ✅ (2,242) | ✅ (2,275) | ✅ (2,256) | ✅ (2,217) | ✅ (2,231) | ✅ (2,226) |
| `Macrocenter` | ✅ (8,049) | ✅ (7,787) | ✅ (8,045) | ✅ (7,894) | ✅ (7,870) | ✅ (7,819) | ✅ (7,803) |
| `Marketzade` | ✅ (2,748) | ✅ (2,732) | ✅ (2,736) | ✅ (2,734) | ✅ (2,734) | ✅ (2,716) | ✅ (2,715) |
| `Migros` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,347) | ✅ (5,257) | ✅ (5,340) | ✅ (5,426) | ✅ (5,333) | ✅ (5,454) | ✅ (5,484) |
| `Pazarama` | ✅ (10,899) | ✅ (10,886) | ✅ (10,890) | ✅ (10,913) | ✅ (10,893) | ✅ (10,896) | ❌ MISSING |
| `Sariyer` | ✅ (6,267) | ✅ (6,305) | ✅ (6,308) | ✅ (6,293) | ✅ (6,279) | ✅ (6,295) | ✅ (6,340) |
| `Tarım Kredi Kooperatif` | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) | ✅ (330) |
| `sehzade` | ✅ (8,171) | ✅ (8,217) | ✅ (8,225) | ✅ (8,209) | ✅ (8,149) | ✅ (8,249) | ✅ (8,232) |
| `sok_market` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ❌ MISSING | ❌ MISSING | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) |
| `AydinHavadisleri` | ✅ (322) | ❌ MISSING | ❌ MISSING | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (566) | ❌ MISSING | ❌ MISSING | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (96) | ❌ MISSING | ❌ MISSING | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ✅ (20) | ❌ MISSING | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ❌ MISSING | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ✅ (507) | ❌ MISSING | ❌ MISSING | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ❌ MISSING | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (659) | ❌ MISSING | ❌ MISSING | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (570) |
| `KarekodSigara` | ✅ (144) | ❌ MISSING | ❌ MISSING | ✅ (145) | ✅ (145) | ✅ (145) | ✅ (145) |
| `MilliGazete` | ✅ (104) | ❌ MISSING | ❌ MISSING | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (72) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ❌ MISSING | ❌ MISSING | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (146) |
| `RizeTakip` | ✅ (44) | ❌ MISSING | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (857) | ❌ MISSING | ❌ MISSING | ✅ (873) | ✅ (858) | ✅ (858) | ✅ (858) |
| `WOWTURKEY` | ✅ (56) | ❌ MISSING | ❌ MISSING | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (59) |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,500) | ✅ (3,546) | ✅ (3,570) | ✅ (3,543) | ✅ (3,519) | ✅ (3,503) | ❌ MISSING |
| `Avva` | ✅ (1,577) | ✅ (1,561) | ✅ (1,606) | ✅ (1,589) | ✅ (1,583) | ✅ (1,595) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,175) | ✅ (5,109) | ✅ (5,091) | ✅ (5,116) | ✅ (5,051) | ✅ (4,989) | ❌ MISSING |
| `Civil` | ✅ (9,113) | ✅ (9,127) | ✅ (8,555) | ✅ (8,552) | ✅ (8,470) | ✅ (10,525) | ❌ MISSING |
| `Colins` | ✅ (5,767) | ✅ (5,764) | ✅ (5,799) | ✅ (5,778) | ✅ (5,758) | ✅ (5,743) | ❌ MISSING |
| `Defacto` | ✅ (9,260) | ✅ (9,200) | ✅ (9,007) | ✅ (9,017) | ✅ (8,801) | ✅ (8,853) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (16,506) | ✅ (16,569) | ✅ (16,583) | ✅ (16,674) | ✅ (16,809) | ✅ (16,807) | ❌ MISSING |
| `Koton` | ✅ (28,466) | ✅ (33,105) | ✅ (33,590) | ✅ (34,240) | ✅ (32,524) | ✅ (31,674) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,557) | ✅ (19,059) | ✅ (18,994) | ✅ (19,451) | ✅ (19,365) | ✅ (19,157) | ❌ MISSING |
| `Loft` | ✅ (4,862) | ✅ (4,845) | ✅ (4,872) | ✅ (4,834) | ✅ (4,817) | ✅ (4,803) | ❌ MISSING |
| `Lufian` | ✅ (2,599) | ✅ (2,643) | ✅ (2,638) | ✅ (2,718) | ✅ (2,694) | ✅ (2,486) | ❌ MISSING |
| `Mudo` | ✅ (2,089) | ✅ (2,115) | ✅ (2,101) | ✅ (2,110) | ✅ (2,063) | ✅ (2,077) | ❌ MISSING |
| `Pazarama` | ✅ (6,638) | ✅ (6,616) | ✅ (6,618) | ✅ (6,655) | ✅ (6,602) | ✅ (6,601) | ❌ MISSING |
| `PullandBear` | ✅ (2,557) | ✅ (2,674) | ✅ (2,667) | ✅ (2,684) | ✅ (2,615) | ✅ (2,606) | ❌ MISSING |
| `Stradivarius` | ✅ (4,000) | ✅ (3,987) | ✅ (4,046) | ✅ (3,867) | ✅ (3,855) | ✅ (4,041) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,358) | ✅ (7,405) | ✅ (7,397) | ✅ (7,451) | ✅ (7,424) | ✅ (7,496) | ❌ MISSING |
| `Zara` | ✅ (7,274) | ✅ (7,286) | ✅ (7,259) | ✅ (7,181) | ✅ (7,113) | ✅ (7,180) | ❌ MISSING |
| `adL` | ✅ (2,802) | ✅ (2,739) | ✅ (2,732) | ✅ (2,876) | ✅ (2,808) | ✅ (2,846) | ❌ MISSING |
| `addax` | ✅ (1,571) | ✅ (1,582) | ✅ (1,587) | ✅ (1,536) | ✅ (1,525) | ✅ (1,507) | ❌ MISSING |
| `beymenclub` | ✅ (1,809) | ✅ (1,816) | ✅ (1,804) | ✅ (1,809) | ✅ (1,802) | ✅ (1,797) | ❌ MISSING |


</details>

<details open><summary><b>📂 04_Housing — 7-Day CSV Matrix (2/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (68) | ❌ MISSING | ✅ (68) | ✅ (68) | ✅ (68) | ✅ (68) | ❌ MISSING |
| `Aygaz` | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `EPDK` | ✅ (16) | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING |
| `Emlakjet` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (51,620) |
| `Hepsiemlak` | ✅ (52,834) | ✅ (17,763) | ❌ MISSING | ✅ (52,778) | ✅ (34,758) | ✅ (34,864) | ✅ (34,740) |
| `IGDAS` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `ISKI` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `IZSU` | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ❌ MISSING | ✅ (84) | ✅ (84) | ✅ (84) | ✅ (84) | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |
| `Komurdeposu` | ❌ MISSING | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milangaz` | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ❌ MISSING |
| `Mogaz` | ✅ (81) | ❌ MISSING | ✅ (81) | ✅ (81) | ✅ (81) | ✅ (81) | ❌ MISSING |
| `Odunal` | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Odunmarket` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `Tetik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ❌ MISSING | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (28/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,537) | ❌ MISSING | ❌ MISSING | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (23,248) |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,314) | ❌ MISSING | ❌ MISSING | ✅ (1,246) | ✅ (1,248) | ✅ (1,286) | ✅ (1,283) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (301) | ❌ MISSING | ❌ MISSING | ✅ (301) | ✅ (301) | ✅ (301) | ✅ (301) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,084) | ❌ MISSING | ❌ MISSING | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) | ✅ (1,085) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (251) | ❌ MISSING | ❌ MISSING | ✅ (249) | ✅ (249) | ✅ (248) | ✅ (248) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,677) | ❌ MISSING | ✅ (6,268) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,651) | ❌ MISSING | ❌ MISSING | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) | ✅ (1,659) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,321) | ❌ MISSING | ❌ MISSING | ✅ (2,322) | ✅ (2,322) | ✅ (2,323) | ✅ (2,321) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,057) | ❌ MISSING | ❌ MISSING | ✅ (19,064) | ✅ (19,064) | ✅ (19,063) | ✅ (19,064) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,187) | ❌ MISSING | ❌ MISSING | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) | ✅ (5,189) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (2,003) | ❌ MISSING | ❌ MISSING | ✅ (2,084) | ✅ (2,084) | ✅ (2,084) | ✅ (2,106) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,489) | ❌ MISSING | ❌ MISSING | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (165) | ❌ MISSING | ❌ MISSING | ✅ (171) | ✅ (171) | ✅ (269) | ✅ (285) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,297) | ❌ MISSING | ❌ MISSING | ✅ (8,290) | ✅ (8,293) | ✅ (8,290) | ✅ (8,277) |
| `Getir` | ✅ (903) | ✅ (903) | ✅ (903) | ✅ (906) | ✅ (903) | ✅ (904) | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ❌ MISSING | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,446) | ❌ MISSING | ❌ MISSING | ✅ (1,446) | ✅ (1,446) | ✅ (1,445) | ✅ (1,445) |
| `HomeGoods/Chakra` | ✅ (1,001) | ❌ MISSING | ❌ MISSING | ✅ (1,030) | ✅ (991) | ✅ (987) | ✅ (977) |
| `HomeGoods/EnglishHome` | ✅ (4,473) | ❌ MISSING | ❌ MISSING | ✅ (4,260) | ✅ (4,213) | ✅ (4,294) | ✅ (4,299) |
| `HomeGoods/Ikea` | ✅ (20,149) | ❌ MISSING | ❌ MISSING | ✅ (20,288) | ✅ (20,288) | ✅ (20,284) | ✅ (20,398) |
| `HomeGoods/Istikbal` | ✅ (1,253) | ❌ MISSING | ❌ MISSING | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) | ✅ (1,265) |
| `HomeGoods/Karaca` | ✅ (20,467) | ❌ MISSING | ❌ MISSING | ✅ (21,124) | ✅ (20,800) | ✅ (20,907) | ✅ (21,154) |
| `HomeGoods/LCW Home` | ✅ (1,584) | ❌ MISSING | ❌ MISSING | ✅ (1,434) | ✅ (1,359) | ✅ (1,170) | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,721) | ❌ MISSING | ❌ MISSING | ✅ (3,607) | ✅ (3,498) | ✅ (3,504) | ✅ (3,504) |
| `HomeGoods/MediaMarkt` | ✅ (472) | ❌ MISSING | ❌ MISSING | ✅ (471) | ✅ (463) | ✅ (458) | ✅ (469) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ❌ MISSING | ❌ MISSING | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (521) | ❌ MISSING | ❌ MISSING | ✅ (513) | ✅ (660) | ✅ (613) | ✅ (591) |
| `HomeGoods/Vestel` | ✅ (312) | ❌ MISSING | ❌ MISSING | ✅ (312) | ✅ (312) | ✅ (312) | ✅ (312) |
| `HomeGoods/Vivense` | ✅ (26,814) | ❌ MISSING | ❌ MISSING | ✅ (25,421) | ✅ (25,410) | ✅ (23,790) | ✅ (23,792) |
| `HomeGoods/jysk` | ✅ (3,396) | ❌ MISSING | ❌ MISSING | ✅ (3,390) | ✅ (3,386) | ✅ (3,384) | ✅ (3,381) |
| `Pazarama` | ✅ (35,975) | ✅ (35,955) | ✅ (35,924) | ✅ (35,954) | ✅ (35,944) | ✅ (35,961) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (557) | ❌ MISSING | ❌ MISSING | ✅ (557) | ✅ (557) | ✅ (557) | ✅ (557) |
| `Fizyoterapistimiz` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ✅ (30) | ❌ MISSING | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ❌ MISSING | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ❌ MISSING | ❌ MISSING | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,761) | ❌ MISSING | ❌ MISSING | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) |
| `LensMarket` | ✅ (135) | ❌ MISSING | ❌ MISSING | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (137) |
| `LensOptik` | ✅ (179) | ❌ MISSING | ❌ MISSING | ✅ (178) | ✅ (178) | ✅ (178) | ✅ (178) |
| `LensOptikal` | ✅ (105) | ❌ MISSING | ❌ MISSING | ✅ (105) | ✅ (105) | ✅ (105) | ✅ (105) |
| `Lensci` | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (720) | ✅ (720) | ✅ (725) | ✅ (716) |
| `Poylin` | ✅ (159) | ❌ MISSING | ❌ MISSING | ✅ (159) | ✅ (159) | ✅ (159) | ✅ (159) |
| `Selcukecza` | ✅ (5,679) | ❌ MISSING | ❌ MISSING | ✅ (5,679) | ✅ (5,679) | ✅ (5,813) | ✅ (5,813) |
| `SgkKatilimPayi` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ❌ MISSING | ❌ MISSING | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (33/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ❌ MISSING | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,047) | ✅ (22,983) | ✅ (23,019) | ✅ (23,023) | ✅ (23,012) | ✅ (23,041) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (48) | ❌ MISSING | ✅ (50) | ✅ (28) | ✅ (55) | ✅ (46) | ✅ (43) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (16) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (13) | ✅ (15) | ✅ (11) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (36) | ❌ MISSING | ✅ (40) | ✅ (38) | ✅ (36) | ✅ (42) | ✅ (49) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ❌ MISSING | ✅ (10) | ✅ (5) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (5) | ✅ (5) | ✅ (3) | ✅ (3) |
| `Services/EtasNakliyat` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (80) | ❌ MISSING | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) | ✅ (62) |
| `VehiclePrices/Arabam` | ✅ (48) | ❌ MISSING | ✅ (42) | ✅ (46) | ✅ (46) | ✅ (43) | ✅ (48) |
| `VehiclePrices/Decathlon` | ✅ (93) | ❌ MISSING | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (93) | ✅ (94) |
| `VehiclePrices/Euromaster` | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (32) | ❌ MISSING | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `VehiclePrices/Renault` | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (24) | ✅ (25) | ✅ (24) | ✅ (24) |
| `VehiclePrices/Salcano` | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/44 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Apple` | ✅ (545) | ❌ MISSING | ✅ (545) | ✅ (545) | ✅ (545) | ✅ (545) | ❌ MISSING |
| `AppleTR` | ✅ (1,166) | ❌ MISSING | ✅ (1,167) | ✅ (1,170) | ✅ (1,170) | ✅ (1,171) | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Arcelik` | ✅ (441) | ❌ MISSING | ✅ (456) | ✅ (454) | ✅ (454) | ✅ (485) | ❌ MISSING |
| `Beko` | ✅ (469) | ❌ MISSING | ✅ (447) | ✅ (437) | ✅ (433) | ✅ (419) | ❌ MISSING |
| `Beymen` | ✅ (12,281) | ❌ MISSING | ✅ (12,351) | ✅ (12,404) | ✅ (12,364) | ✅ (12,524) | ❌ MISSING |
| `Casper` | ✅ (220) | ❌ MISSING | ✅ (201) | ✅ (210) | ✅ (210) | ✅ (203) | ❌ MISSING |
| `DR` | ✅ (1,664) | ❌ MISSING | ✅ (1,695) | ✅ (1,679) | ✅ (1,685) | ✅ (1,683) | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `GAIN` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ❌ MISSING | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `GSMIletisim` | ✅ (4,472) | ❌ MISSING | ✅ (4,472) | ❌ MISSING | ❌ MISSING | ✅ (4,472) | ❌ MISSING |
| `Gamegaraj` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Gurgencler` | ✅ (4,159) | ❌ MISSING | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ✅ (4,159) | ❌ MISSING |
| `HBOMax` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Huawei` | ✅ (590) | ❌ MISSING | ✅ (590) | ✅ (590) | ✅ (590) | ✅ (590) | ❌ MISSING |
| `Itopya` | ✅ (2,218) | ❌ MISSING | ✅ (2,271) | ✅ (2,234) | ✅ (2,163) | ✅ (2,192) | ❌ MISSING |
| `Kablonet` | ✅ (27) | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `MUBI` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Milleni` | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ❌ MISSING |
| `MonsterNotebook` | ✅ (245) | ❌ MISSING | ✅ (245) | ❌ MISSING | ❌ MISSING | ✅ (245) | ❌ MISSING |
| `NetGSM` | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Netflix` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Pazarama` | ✅ (8,164) | ✅ (8,164) | ✅ (8,186) | ✅ (8,171) | ✅ (8,176) | ✅ (8,183) | ❌ MISSING |
| `PozitifTeknoloji` | ✅ (1,312) | ❌ MISSING | ✅ (1,297) | ✅ (1,293) | ✅ (1,292) | ✅ (1,292) | ❌ MISSING |
| `Samsung` | ✅ (307) | ❌ MISSING | ✅ (307) | ✅ (307) | ✅ (307) | ✅ (307) | ❌ MISSING |
| `Spotify` | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Superonline` | ✅ (143) | ❌ MISSING | ✅ (141) | ✅ (141) | ✅ (141) | ✅ (141) | ❌ MISSING |
| `TVPlus` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ❌ MISSING |
| `Tabii` | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ❌ MISSING |
| `Teknosa` | ✅ (369,873) | ❌ MISSING | ✅ (354,546) | ✅ (351,204) | ✅ (351,284) | ✅ (351,907) | ❌ MISSING |
| `Tivibu` | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Troy` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ❌ MISSING |
| `TurkTelekom` | ✅ (421) | ❌ MISSING | ✅ (416) | ✅ (416) | ✅ (416) | ✅ (420) | ❌ MISSING |
| `TurkTelekomEmagaza` | ✅ (129) | ❌ MISSING | ✅ (130) | ✅ (128) | ✅ (127) | ✅ (138) | ❌ MISSING |
| `Turkcell` | ✅ (221) | ❌ MISSING | ✅ (221) | ❌ MISSING | ✅ (221) | ✅ (221) | ❌ MISSING |
| `TurkcellPasaj` | ✅ (766) | ❌ MISSING | ✅ (833) | ✅ (808) | ✅ (799) | ✅ (772) | ❌ MISSING |
| `Vestel` | ✅ (63) | ❌ MISSING | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING |
| `Vodafone` | ✅ (109) | ❌ MISSING | ✅ (109) | ✅ (109) | ✅ (109) | ✅ (109) | ❌ MISSING |
| `VodafoneMagaza` | ✅ (2,125) | ❌ MISSING | ✅ (2,792) | ✅ (2,812) | ✅ (2,812) | ✅ (2,802) | ❌ MISSING |
| `Xiaomi` | ✅ (572) | ❌ MISSING | ✅ (574) | ✅ (574) | ✅ (580) | ✅ (574) | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ❌ MISSING |


</details>

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ❌ MISSING | ❌ MISSING | ✅ (155) | ✅ (155) | ✅ (155) | ✅ (155) | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ❌ MISSING | ❌ MISSING | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING |
| `Avansas` | ✅ (499) | ❌ MISSING | ✅ (499) | ✅ (498) | ✅ (498) | ✅ (499) | ❌ MISSING |
| `Biletinial` | ✅ (2,078) | ❌ MISSING | ✅ (1,961) | ✅ (1,364) | ✅ (1,290) | ✅ (1,426) | ❌ MISSING |
| `DR` | ✅ (109,152) | ❌ MISSING | ✅ (116,840) | ✅ (121,988) | ✅ (118,138) | ✅ (121,860) | ❌ MISSING |
| `Decathlon` | ✅ (3,159) | ❌ MISSING | ✅ (3,165) | ✅ (3,176) | ✅ (3,183) | ✅ (3,171) | ❌ MISSING |
| `Diyanet` | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ❌ MISSING |
| `DugunBuketi` | ✅ (1,710) | ❌ MISSING | ✅ (1,734) | ✅ (1,721) | ✅ (1,687) | ✅ (1,723) | ❌ MISSING |
| `DugunCom` | ✅ (292) | ❌ MISSING | ✅ (287) | ✅ (287) | ✅ (287) | ✅ (288) | ❌ MISSING |
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `Grupanya` | ✅ (66) | ❌ MISSING | ✅ (72) | ✅ (73) | ✅ (73) | ✅ (70) | ❌ MISSING |
| `HisarTurizm` | ✅ (771) | ❌ MISSING | ✅ (734) | ✅ (722) | ✅ (722) | ✅ (708) | ❌ MISSING |
| `IVHO` | ✅ (695) | ❌ MISSING | ✅ (695) | ✅ (695) | ✅ (695) | ✅ (695) | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ❌ MISSING |
| `Jolly` | ✅ (427) | ❌ MISSING | ✅ (518) | ✅ (493) | ✅ (518) | ✅ (543) | ❌ MISSING |
| `KidZania` | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ❌ MISSING |
| `Korayspor` | ✅ (8) | ❌ MISSING | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `MACFit` | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ❌ MISSING |
| `Milli_Piyango` | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ❌ MISSING |
| `Nezih` | ✅ (12,125) | ❌ MISSING | ✅ (12,163) | ✅ (12,253) | ✅ (12,251) | ✅ (12,159) | ❌ MISSING |
| `Pazarama` | ✅ (28,251) | ✅ (28,254) | ✅ (28,327) | ✅ (28,608) | ✅ (28,611) | ✅ (28,645) | ❌ MISSING |
| `Petchef` | ✅ (353) | ❌ MISSING | ✅ (353) | ✅ (343) | ✅ (343) | ✅ (343) | ❌ MISSING |
| `Petlebi` | ✅ (8,721) | ❌ MISSING | ✅ (8,723) | ✅ (8,932) | ✅ (8,926) | ✅ (8,857) | ❌ MISSING |
| `Petzzshop` | ✅ (3,003) | ❌ MISSING | ✅ (2,988) | ✅ (2,974) | ✅ (2,967) | ✅ (2,956) | ❌ MISSING |
| `SPX` | ✅ (1,607) | ❌ MISSING | ✅ (1,628) | ✅ (1,583) | ✅ (1,562) | ✅ (1,299) | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ❌ MISSING | ✅ (82) | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING |
| `Sportive` | ✅ (1,343) | ❌ MISSING | ✅ (1,324) | ✅ (1,321) | ✅ (1,314) | ✅ (1,314) | ❌ MISSING |
| `TemizMama` | ✅ (218) | ❌ MISSING | ✅ (218) | ✅ (216) | ✅ (216) | ✅ (211) | ❌ MISSING |
| `ToyzzShop` | ✅ (10,116) | ❌ MISSING | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ✅ (10,120) | ❌ MISSING |
| `VetArt` | ✅ (21) | ❌ MISSING | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,712) | ❌ MISSING | ✅ (4,714) | ✅ (4,722) | ✅ (4,722) | ✅ (4,724) | ❌ MISSING |


</details>

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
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

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (180) | ❌ MISSING | ✅ (187) | ✅ (190) | ✅ (191) | ✅ (197) | ✅ (202) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (498) | ❌ MISSING | ✅ (498) | ✅ (498) | ✅ (497) | ✅ (496) | ✅ (496) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (157) | ❌ MISSING | ✅ (159) | ✅ (157) | ✅ (157) | ✅ (162) | ✅ (167) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (29) | ❌ MISSING | ✅ (31) | ✅ (31) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (21) | ❌ MISSING | ✅ (20) | ✅ (21) | ✅ (22) | ✅ (21) | ✅ (22) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (62) | ❌ MISSING | ✅ (62) | ✅ (60) | ✅ (64) | ✅ (64) | ✅ (65) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (498) | ✅ (498) | ✅ (498) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (497) | ❌ MISSING | ✅ (497) | ✅ (497) | ✅ (497) | ✅ (496) | ✅ (497) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (47) | ❌ MISSING | ✅ (48) | ✅ (49) | ✅ (51) | ✅ (53) | ✅ (55) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (142) | ❌ MISSING | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (147) | ✅ (147) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (26) | ❌ MISSING | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) |
| `Restaurants/Burger King` | ✅ (103) | ❌ MISSING | ✅ (103) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `Restaurants/Domino's` | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (67) |
| `Restaurants/Komagene` | ✅ (61) | ❌ MISSING | ✅ (60) | ✅ (61) | ✅ (61) | ✅ (61) | ✅ (61) |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (18) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (56) | ❌ MISSING | ✅ (50) | ✅ (54) | ✅ (56) | ✅ (49) | ✅ (56) |
| `Restaurants/Starbucks` | ✅ (103) | ❌ MISSING | ✅ (104) | ✅ (97) | ✅ (95) | ✅ (103) | ✅ (88) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ❌ MISSING | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (87) | ❌ MISSING | ✅ (87) | ✅ (86) | ✅ (84) | ✅ (85) | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (3/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ❌ MISSING |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-23` | `2026-12-24` | `2026-12-25` | `2026-12-27` | `2026-12-28` | `2026-12-29` | `2026-12-30` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (505) | ✅ (496) | ✅ (512) | ✅ (507) | ✅ (485) | ✅ (447) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,024) | ✅ (18,945) | ✅ (18,915) | ✅ (18,828) | ✅ (18,699) | ✅ (18,762) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,305) | ✅ (11,306) | ✅ (11,310) | ✅ (11,309) | ✅ (11,309) | ✅ (11,252) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,292) | ✅ (12,300) | ✅ (12,260) | ✅ (12,218) | ✅ (12,078) | ✅ (12,161) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,452) | ✅ (8,452) | ✅ (8,546) | ✅ (8,564) | ✅ (8,564) | ✅ (8,567) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (371) | ✅ (371) | ✅ (369) | ✅ (376) | ✅ (376) | ✅ (376) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,445) | ✅ (1,444) | ✅ (1,442) | ✅ (1,441) | ✅ (1,441) | ✅ (1,411) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,909) | ✅ (12,998) | ✅ (13,154) | ✅ (13,205) | ✅ (13,202) | ✅ (13,316) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (7,925) | ✅ (7,925) | ✅ (7,925) | ✅ (7,961) | ✅ (7,961) | ✅ (7,990) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ✅ (470) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (88) | ✅ (83) | ✅ (85) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (394) | ✅ (394) | ✅ (391) | ✅ (389) | ✅ (386) | ✅ (385) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,435) | ✅ (9,496) | ✅ (9,522) | ✅ (9,572) | ✅ (9,553) | ✅ (9,584) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (8,185) | ✅ (8,189) | ✅ (8,198) | ✅ (8,197) | ✅ (8,197) | ✅ (8,203) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,271) | ✅ (1,276) | ✅ (1,276) | ✅ (1,276) | ✅ (1,275) | ✅ (1,275) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (66) | ✅ (67) | ✅ (67) | ✅ (64) | ✅ (64) | ✅ (67) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,382) | ✅ (15,334) | ✅ (15,463) | ✅ (15,488) | ✅ (15,478) | ✅ (15,480) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (169) | ✅ (169) | ✅ (168) | ✅ (168) | ✅ (162) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (219) | ✅ (216) | ✅ (202) | ✅ (199) | ✅ (195) | ✅ (240) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (569) | ✅ (548) | ✅ (550) | ✅ (547) | ✅ (541) | ✅ (538) | ❌ MISSING |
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
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | ❌ MISSING |
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `HomeGoods/LCW Home` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
| `07_Transport` | `PublicTransportation/Train` | ❌ MISSING |
| `07_Transport` | `VehiclePrices/Salcano` | ❌ MISSING |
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
| `02_Alcohol_Tobacco` | `MilliGazete` | 104 | 72 | -32 | **-30.8%** | ⚠️ Partial Loss |
| `07_Transport` | `PublicTransportation/Flights/EnuygunInternational` | 15 | 11 | -4 | **-26.7%** | ⚠️ Partial Loss |
| `11_Restaurants` | `Restaurants/Starbucks` | 103 | 88 | -15 | **-14.6%** | ⚠️ Partial Loss |
| `02_Alcohol_Tobacco` | `KarekodMigros` | 659 | 570 | -89 | **-13.5%** | ⚠️ Partial Loss |

</details>


---

<details open><summary><b>⚠️ 6. Possibly Stale Files (61 scraper(s): today's file is byte-identical to the previous days' files)</b></summary>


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
| `02_Alcohol_Tobacco` | `EnUcuzFiyatlari` | 2026-10-31 | **61** | 20 |
| `02_Alcohol_Tobacco` | `AydinHavadisleri` | 2026-11-01 | **60** | 322 |
| `02_Alcohol_Tobacco` | `KarekodMetro` | 2026-11-01 | **60** | 80 |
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
| `06_Health` | `LensOptikal` | 2026-12-27 | **4** | 105 |
| `02_Alcohol_Tobacco` | `TekelList` | 2026-12-28 | **3** | 858 |
| `11_Restaurants` | `Restaurants/Pizza Bulls` | 2026-12-28 | **3** | 91 |

</details>
