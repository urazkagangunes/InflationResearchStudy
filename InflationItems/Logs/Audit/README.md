# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-02` | **Updated At:** `2026-12-02 14:31:58` | **Overall Success:** `111/328` (**33.8%**) | **Total Items Collected:** `383,882`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-02) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-02`)

> **At a Glance:** TÜİK-weighted headline inflation is **+0.09%** today (`1d`), **+0.30%** this week (`7d`), **+0.19%** over 30 days (`30d`).

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-01` | Weekly (7d)<br>`vs 2026-11-25` | Monthly (30d)<br>`vs 2026-11-02` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **+0.09%** | **+0.30%** | **+0.19%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | +0.09% | +0.30% | +0.19% |
| **Simple Average** *(Carli — equal product weight)* | +0.38% | +0.58% | +1.00% |
| **Basket Total Change** *(Dutot — sum of prices)* | +0.03% | -0.13% | -0.48% |
| **Rent Only** *(Housing `0411`)* | N/A | N/A | N/A |
| **Matched Products** *(same item on both dates)* | 278,478 | 258,307 | 233,806 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 42.1% | 41.7% | 42.1% |
| **Subcategory Coverage** *(COICOP subcategories)* | 256/428 (59.8%) | 255/428 (59.6%) | 256/428 (59.8%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 3.5% Up · 🔻 1.4% Down · ➖ 95.0% Same | 🔺 7.1% Up · 🔻 3.8% Down · ➖ 89.1% Same | 🔺 15.3% Up · 🔻 9.9% Down · ➖ 74.8% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 19/24 | **+0.02%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.47%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+1.24%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 0/16 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 24/24 | **+0.03%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-0.28%**<br><sub>100.0% wt · 62/62 subcats</sub> | **-4.01%**<br><sub>100.0% wt · 62/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/20 | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> | N/A<br><sub>0.0% wt · 0/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 2/32 | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> | N/A<br><sub>0.0% wt · 0/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 1/21 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **-0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.35%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 1/36 | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> | N/A<br><sub>0.0% wt · 0/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 1/30 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 2/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 12/12 | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 0/33 | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> | N/A<br><sub>0.0% wt · 0/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 9/9 | **+0.83%**<br><sub>39.9% wt · 4/7 subcats</sub> | **+0.00%**<br><sub>6.9% wt · 3/7 subcats</sub> | **+1.75%**<br><sub>39.9% wt · 4/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 40/40 | **+0.48%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+0.84%**<br><sub>100.0% wt · 35/35 subcats</sub> | **+1.50%**<br><sub>100.0% wt · 35/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 19 / 24 | 79.2% | 84,070 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 0 / 16 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 24 / 24 | 100.0% | 137,113 rows | 🟢 **Complete (100%)** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 20 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 2 / 32 | 6.2% | 18,867 rows | 🔴 **Critical Missing** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 1 / 21 | 4.8% | 48 rows | 🔴 **Critical Missing** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 1 / 36 | 2.8% | 11,409 rows | 🔴 **Critical Missing** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 1 / 30 | 3.3% | 4,470 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 2 / 31 | 6.5% | 14,610 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 12 / 12 | 100.0% | 3,709 rows | 🟢 **Complete (100%)** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 0 / 33 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 9 / 9 | 100.0% | 675 rows | 🟢 **Complete (100%)** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 40 / 40 | 100.0% | 108,911 rows | 🟢 **Complete (100%)** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (19/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,610) | ❌ MISSING | ✅ (8,597) | ✅ (8,597) | ✅ (8,596) | ✅ (8,612) | ✅ (8,611) |
| `Arden` | ✅ (3,346) | ❌ MISSING | ✅ (3,348) | ✅ (3,353) | ✅ (3,353) | ✅ (3,353) | ✅ (3,356) |
| `Basdas` | ✅ (2,771) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) | ✅ (2,770) | ✅ (2,771) | ✅ (2,779) |
| `Baskent` | ✅ (94) | ❌ MISSING | ✅ (94) | ✅ (94) | ✅ (94) | ✅ (93) | ✅ (92) |
| `BizimMarket` | ✅ (1,631) | ❌ MISSING | ✅ (1,501) | ✅ (1,482) | ✅ (1,457) | ✅ (1,484) | ✅ (1,477) |
| `Cagri` | ✅ (6,989) | ❌ MISSING | ✅ (7,026) | ✅ (7,123) | ✅ (7,024) | ✅ (7,010) | ✅ (7,004) |
| `CarrefourSA` | ✅ (5,012) | ✅ (4,811) | ✅ (4,944) | ✅ (4,825) | ✅ (4,761) | ✅ (4,502) | ✅ (4,597) |
| `Getir` | ❌ MISSING | ❌ MISSING | ✅ (6,265) | ✅ (6,385) | ✅ (6,375) | ✅ (6,160) | ✅ (6,175) |
| `Gurmar` | ✅ (3,301) | ✅ (3,225) | ✅ (3,266) | ✅ (3,249) | ✅ (3,301) | ❌ MISSING | ⚠️ EMPTY |
| `Hakmar` | ❌ MISSING | ✅ (1,164) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hapeloglu` | ✅ (5,157) | ❌ MISSING | ✅ (5,181) | ✅ (5,184) | ✅ (5,146) | ✅ (5,156) | ✅ (5,063) |
| `HappyCenter` | ❌ MISSING | ✅ (5,894) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ideal` | ✅ (2,723) | ❌ MISSING | ✅ (2,563) | ✅ (2,722) | ✅ (2,713) | ✅ (2,440) | ✅ (2,700) |
| `Kale` | ✅ (2,974) | ✅ (3,275) | ✅ (2,955) | ✅ (2,907) | ✅ (2,953) | ✅ (3,000) | ✅ (3,046) |
| `Kim` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (2,210) | ✅ (2,220) | ✅ (2,174) |
| `Macrocenter` | ✅ (7,999) | ❌ MISSING | ✅ (7,780) | ✅ (7,710) | ✅ (7,445) | ✅ (7,978) | ✅ (7,897) |
| `Marketzade` | ✅ (2,738) | ❌ MISSING | ✅ (2,747) | ✅ (2,747) | ✅ (2,747) | ✅ (2,735) | ✅ (2,733) |
| `Migros` | ❌ MISSING | ✅ (7,931) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mopas` | ✅ (5,438) | ❌ MISSING | ✅ (5,439) | ✅ (5,484) | ✅ (5,491) | ✅ (5,496) | ✅ (5,527) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ✅ (80) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (5,273) |
| `Sariyer` | ✅ (6,380) | ❌ MISSING | ✅ (6,358) | ✅ (6,309) | ✅ (6,239) | ✅ (6,259) | ✅ (6,290) |
| `Tarım Kredi Kooperatif` | ✅ (186) | ❌ MISSING | ✅ (186) | ✅ (196) | ✅ (196) | ❌ MISSING | ✅ (87) |
| `sehzade` | ✅ (9,318) | ❌ MISSING | ✅ (9,334) | ✅ (9,313) | ✅ (9,275) | ✅ (9,276) | ✅ (9,189) |
| `sok_market` | ❌ MISSING | ✅ (1,689) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (0/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ❌ MISSING | ❌ MISSING |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ❌ MISSING | ❌ MISSING |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ❌ MISSING | ❌ MISSING |
| `BirGun` | ✅ (624) | ✅ (624) | ✅ (566) | ✅ (566) | ✅ (566) | ❌ MISSING | ❌ MISSING |
| `Butikicki` | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ✅ (97) | ❌ MISSING | ❌ MISSING |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `IyiSarap` | ✅ (486) | ✅ (486) | ✅ (486) | ✅ (489) | ✅ (488) | ❌ MISSING | ❌ MISSING |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ❌ MISSING | ❌ MISSING |
| `KarekodMigros` | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ✅ (708) | ❌ MISSING | ❌ MISSING |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ✅ (142) | ❌ MISSING | ❌ MISSING |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ❌ MISSING | ❌ MISSING |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `TekelList` | ✅ (864) | ✅ (864) | ✅ (864) | ✅ (848) | ✅ (848) | ❌ MISSING | ❌ MISSING |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 03_Clothing — 7-Day CSV Matrix (24/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,299) | ✅ (3,357) | ✅ (3,309) | ✅ (3,286) | ✅ (3,265) | ✅ (3,250) | ✅ (3,292) |
| `Avva` | ✅ (1,557) | ✅ (1,582) | ✅ (1,572) | ✅ (1,552) | ✅ (1,543) | ✅ (1,573) | ✅ (1,600) |
| `Bershka/ProductData` | ✅ (5,493) | ✅ (5,120) | ✅ (5,388) | ✅ (5,434) | ✅ (5,427) | ✅ (5,355) | ✅ (5,412) |
| `Civil` | ✅ (9,505) | ✅ (8,946) | ✅ (8,863) | ✅ (8,683) | ✅ (8,643) | ✅ (10,357) | ✅ (10,341) |
| `Colins` | ✅ (5,957) | ✅ (5,847) | ✅ (5,755) | ✅ (5,718) | ✅ (5,601) | ✅ (5,586) | ✅ (5,586) |
| `Defacto` | ✅ (6,590) | ✅ (6,523) | ✅ (7,882) | ✅ (8,024) | ✅ (7,891) | ✅ (7,745) | ✅ (8,592) |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `H&M` | ✅ (18,982) | ✅ (18,552) | ✅ (18,290) | ✅ (18,181) | ✅ (17,937) | ✅ (17,953) | ✅ (18,101) |
| `Koton` | ✅ (29,532) | ✅ (28,627) | ✅ (28,077) | ✅ (25,319) | ✅ (24,587) | ✅ (24,199) | ✅ (26,761) |
| `LCWaikiki` | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (20,000) | ✅ (18,250) | ✅ (18,370) |
| `Loft` | ✅ (4,848) | ✅ (4,831) | ✅ (4,854) | ✅ (4,840) | ✅ (4,805) | ✅ (4,832) | ✅ (4,834) |
| `Lufian` | ✅ (2,644) | ✅ (2,636) | ✅ (2,630) | ✅ (2,672) | ✅ (2,636) | ✅ (2,688) | ✅ (2,723) |
| `Mudo` | ✅ (1,765) | ✅ (1,964) | ✅ (1,771) | ✅ (2,015) | ✅ (1,708) | ✅ (1,988) | ✅ (1,745) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ✅ (66) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (3,313) |
| `PullandBear` | ✅ (2,276) | ✅ (2,266) | ✅ (2,054) | ✅ (2,321) | ✅ (2,004) | ✅ (2,233) | ✅ (2,288) |
| `Stradivarius` | ✅ (4,193) | ✅ (3,881) | ✅ (4,007) | ✅ (4,009) | ✅ (4,107) | ✅ (4,127) | ✅ (3,782) |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Vakko` | ✅ (7,144) | ✅ (7,148) | ✅ (7,130) | ✅ (7,130) | ✅ (7,103) | ✅ (7,137) | ✅ (7,132) |
| `Zara` | ✅ (6,955) | ✅ (6,679) | ✅ (6,983) | ✅ (6,985) | ✅ (6,976) | ✅ (7,084) | ✅ (6,986) |
| `adL` | ✅ (2,688) | ✅ (2,704) | ✅ (2,734) | ✅ (2,748) | ✅ (2,755) | ✅ (2,670) | ✅ (2,679) |
| `addax` | ✅ (1,673) | ✅ (1,671) | ✅ (1,653) | ✅ (1,653) | ✅ (1,653) | ✅ (1,637) | ✅ (1,635) |
| `beymenclub` | ✅ (1,856) | ✅ (1,859) | ✅ (1,858) | ✅ (1,850) | ✅ (1,861) | ✅ (1,863) | ✅ (1,867) |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/20 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASKI` | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (69) | ❌ MISSING | ❌ MISSING | ✅ (69) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Aygaz` | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Baskentgaz` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EPDK` | ✅ (16) | ❌ MISSING | ❌ MISSING | ✅ (16) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Emlakjet` | ✅ (51,613) | ❌ MISSING | ❌ MISSING | ✅ (51,457) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Hepsiemlak` | ✅ (17,221) | ✅ (17,563) | ✅ (17,218) | ✅ (17,139) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IGDAS` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ISKI` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IZSU` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ipragaz` | ✅ (84) | ❌ MISSING | ❌ MISSING | ✅ (84) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Izmirgaz` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Komurdeposu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milangaz` | ✅ (164) | ❌ MISSING | ❌ MISSING | ✅ (164) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Mogaz` | ✅ (81) | ❌ MISSING | ❌ MISSING | ✅ (81) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunal` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Odunmarket` | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TKI` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tetik` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Ulusoy` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Yakgelsin` | ✅ (11) | ❌ MISSING | ❌ MISSING | ✅ (11) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (2/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,541) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,363) | ❌ MISSING | ✅ (31,019) | ✅ (31,140) | ✅ (31,121) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,351) | ✅ (1,347) | ✅ (1,348) | ✅ (1,347) | ✅ (1,344) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ✅ (299) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,061) | ✅ (1,062) | ✅ (1,063) | ✅ (1,068) | ✅ (1,068) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (249) | ✅ (247) | ✅ (245) | ✅ (246) | ✅ (250) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,125) | ✅ (6,456) | ✅ (6,508) | ✅ (6,481) | ✅ (6,687) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,609) | ✅ (1,609) | ✅ (1,610) | ✅ (1,610) | ✅ (1,610) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,347) | ✅ (2,345) | ✅ (2,344) | ✅ (2,346) | ✅ (2,346) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,061) | ✅ (19,063) | ✅ (19,065) | ✅ (19,065) | ✅ (19,065) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,161) | ✅ (5,164) | ✅ (5,167) | ✅ (5,170) | ✅ (5,170) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,631) | ✅ (1,631) | ✅ (1,654) | ✅ (1,654) | ✅ (1,654) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (668) | ✅ (677) | ✅ (677) | ✅ (678) | ✅ (678) | ❌ MISSING | ❌ MISSING |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,370) | ✅ (8,370) | ✅ (8,366) | ✅ (8,365) | ✅ (8,358) | ❌ MISSING | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ✅ (885) | ✅ (897) | ✅ (897) | ✅ (893) | ✅ (900) |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Bellona` | ✅ (1,451) | ✅ (1,450) | ✅ (1,451) | ✅ (1,451) | ✅ (1,451) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Chakra` | ✅ (1,182) | ✅ (1,172) | ✅ (1,148) | ✅ (1,141) | ✅ (1,097) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/EnglishHome` | ✅ (4,484) | ✅ (4,406) | ✅ (4,362) | ✅ (4,552) | ✅ (4,512) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Ikea` | ✅ (19,864) | ✅ (19,875) | ✅ (19,874) | ✅ (19,874) | ✅ (19,874) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Istikbal` | ✅ (1,306) | ✅ (1,300) | ✅ (1,303) | ✅ (1,303) | ✅ (1,303) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Karaca` | ✅ (20,157) | ✅ (20,354) | ✅ (20,511) | ✅ (20,124) | ✅ (19,939) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/LCW Home` | ✅ (1,787) | ✅ (1,880) | ✅ (1,930) | ✅ (1,903) | ✅ (1,871) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MadameCoco` | ✅ (3,702) | ✅ (3,660) | ✅ (3,605) | ✅ (3,610) | ✅ (3,440) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/MediaMarkt` | ✅ (500) | ✅ (501) | ✅ (499) | ✅ (494) | ✅ (488) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Tchibo` | ✅ (534) | ✅ (522) | ✅ (513) | ✅ (518) | ✅ (507) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vestel` | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ✅ (308) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/Vivense` | ✅ (25,851) | ✅ (28,500) | ✅ (28,769) | ✅ (28,763) | ✅ (28,761) | ❌ MISSING | ❌ MISSING |
| `HomeGoods/jysk` | ✅ (3,463) | ✅ (3,450) | ✅ (3,439) | ✅ (3,442) | ✅ (3,435) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (17,967) |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (1/21 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ❌ MISSING | ❌ MISSING |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ❌ MISSING | ❌ MISSING |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Baymedikal` | ✅ (564) | ✅ (564) | ✅ (564) | ✅ (565) | ✅ (565) | ❌ MISSING | ❌ MISSING |
| `Diagnostic&Surgical Services` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) | ✅ (48) |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (32) | ❌ MISSING | ❌ MISSING |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ❌ MISSING | ❌ MISSING |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ❌ MISSING | ❌ MISSING |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ❌ MISSING | ❌ MISSING |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ❌ MISSING | ❌ MISSING |
| `LensOptik` | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ✅ (176) | ❌ MISSING | ❌ MISSING |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ❌ MISSING | ❌ MISSING |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ❌ MISSING | ❌ MISSING |
| `Medikalcim` | ✅ (664) | ✅ (664) | ✅ (663) | ✅ (663) | ✅ (663) | ❌ MISSING | ❌ MISSING |
| `Poylin` | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ✅ (154) | ❌ MISSING | ❌ MISSING |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ❌ MISSING | ❌ MISSING |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (1/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ❌ MISSING | ✅ (616) | ✅ (616) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,879) | ✅ (1,879) | ❌ MISSING | ✅ (1,879) | ✅ (1,879) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ❌ MISSING | ✅ (120) | ✅ (120) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/IETT` | ❌ MISSING | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ✅ (11,886) | ✅ (11,886) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ❌ MISSING | ✅ (246) | ✅ (246) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ❌ MISSING | ✅ (164) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/TUHIM` | ❌ MISSING | ✅ (59) | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (11,409) |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ❌ MISSING | ✅ (131) | ✅ (131) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (18) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (39) | ✅ (32) | ❌ MISSING | ✅ (41) | ✅ (38) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (16) | ✅ (13) | ❌ MISSING | ✅ (4) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (2) | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ✅ (5,626) | ✅ (5,626) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Services/EnuygunWindyCar` | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ❌ MISSING | ❌ MISSING |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ❌ MISSING | ✅ (5) | ✅ (5) | ❌ MISSING | ❌ MISSING |
| `Services/YurticiKargo` | ✅ (6) | ✅ (6) | ❌ MISSING | ✅ (6) | ✅ (6) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Akakce` | ✅ (64) | ✅ (64) | ❌ MISSING | ✅ (64) | ✅ (64) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Arabam` | ✅ (48) | ✅ (50) | ❌ MISSING | ✅ (50) | ✅ (50) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Decathlon` | ✅ (87) | ✅ (85) | ❌ MISSING | ✅ (91) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ❌ MISSING | ✅ (90) | ✅ (90) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ❌ MISSING | ✅ (44) | ✅ (44) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Lastikcim` | ✅ (30) | ✅ (30) | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Mondial` | ✅ (48) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Renault` | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ❌ MISSING | ✅ (194) | ✅ (194) | ❌ MISSING | ❌ MISSING |
| `VehiclePrices/Toyota` | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 08_Communication — 7-Day CSV Matrix (1/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AmazonPrime` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Apple` | ✅ (545) | ❌ MISSING | ❌ MISSING | ✅ (545) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `AppleTVPlus` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Beymen` | ✅ (11,818) | ❌ MISSING | ❌ MISSING | ✅ (11,897) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (1,569) | ❌ MISSING | ❌ MISSING | ✅ (1,599) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DisneyPlus` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GAIN` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GIBIRNet` | ✅ (22) | ❌ MISSING | ❌ MISSING | ✅ (22) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `GSMIletisim` | ✅ (4,469) | ❌ MISSING | ❌ MISSING | ✅ (4,470) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HBOMax` | ✅ (2) | ❌ MISSING | ❌ MISSING | ✅ (2) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Huawei` | ✅ (584) | ❌ MISSING | ❌ MISSING | ✅ (584) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Kablonet` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MUBI` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milleni` | ✅ (7) | ❌ MISSING | ❌ MISSING | ✅ (7) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `NetGSM` | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Netflix` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (4,470) |
| `PozitifTeknoloji` | ✅ (1,283) | ❌ MISSING | ❌ MISSING | ✅ (1,278) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Samsung` | ✅ (363) | ❌ MISSING | ❌ MISSING | ✅ (307) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Spotify` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Superonline` | ✅ (140) | ❌ MISSING | ❌ MISSING | ✅ (140) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TVPlus` | ✅ (3) | ❌ MISSING | ❌ MISSING | ✅ (3) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tabii` | ✅ (1) | ❌ MISSING | ❌ MISSING | ✅ (1) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Tivibu` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkNet` | ✅ (14) | ❌ MISSING | ❌ MISSING | ✅ (14) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TurkTelekom` | ✅ (428) | ❌ MISSING | ❌ MISSING | ✅ (428) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Turkcell` | ✅ (228) | ❌ MISSING | ❌ MISSING | ✅ (228) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Vodafone` | ✅ (111) | ❌ MISSING | ❌ MISSING | ✅ (111) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Xiaomi` | ✅ (553) | ❌ MISSING | ❌ MISSING | ✅ (551) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `YouTubePremium` | ✅ (5) | ❌ MISSING | ❌ MISSING | ✅ (5) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 09_Recreation — 7-Day CSV Matrix (2/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnkaraVHO` | ✅ (155) | ❌ MISSING | ❌ MISSING | ✅ (155) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ArnavutkoyBelediyesi` | ✅ (27) | ❌ MISSING | ❌ MISSING | ✅ (27) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Avansas` | ✅ (498) | ❌ MISSING | ❌ MISSING | ✅ (498) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Biletinial` | ✅ (1,093) | ❌ MISSING | ❌ MISSING | ✅ (1,935) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DR` | ✅ (97,844) | ❌ MISSING | ❌ MISSING | ✅ (103,018) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Decathlon` | ✅ (3,041) | ❌ MISSING | ❌ MISSING | ✅ (3,053) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Diyanet` | ✅ (54) | ❌ MISSING | ❌ MISSING | ✅ (28) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunBuketi` | ✅ (1,685) | ❌ MISSING | ❌ MISSING | ✅ (1,730) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `DugunCom` | ✅ (254) | ❌ MISSING | ❌ MISSING | ✅ (267) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Getir` | ❌ MISSING | ❌ MISSING | ✅ (111) | ✅ (111) | ✅ (111) | ✅ (110) | ✅ (110) |
| `Grupanya` | ✅ (63) | ❌ MISSING | ❌ MISSING | ✅ (63) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HisarTurizm` | ✅ (992) | ❌ MISSING | ❌ MISSING | ✅ (991) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IVHO` | ✅ (695) | ❌ MISSING | ❌ MISSING | ✅ (695) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `IstanbulAkvaryum` | ✅ (26) | ❌ MISSING | ❌ MISSING | ✅ (26) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Jolly` | ✅ (619) | ❌ MISSING | ❌ MISSING | ✅ (590) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `KidZania` | ✅ (6) | ❌ MISSING | ❌ MISSING | ✅ (6) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Korayspor` | ✅ (8) | ❌ MISSING | ❌ MISSING | ✅ (8) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MACFit` | ✅ (4) | ❌ MISSING | ❌ MISSING | ✅ (4) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Milli_Piyango` | ✅ (58) | ❌ MISSING | ❌ MISSING | ✅ (59) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Nezih` | ✅ (12,273) | ❌ MISSING | ❌ MISSING | ✅ (12,230) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (14,500) |
| `Petchef` | ✅ (344) | ❌ MISSING | ❌ MISSING | ✅ (350) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petlebi` | ✅ (8,917) | ❌ MISSING | ❌ MISSING | ✅ (8,925) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Petzzshop` | ✅ (3,068) | ❌ MISSING | ❌ MISSING | ✅ (3,001) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SPX` | ✅ (1,252) | ❌ MISSING | ❌ MISSING | ✅ (1,373) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `SporIstanbul` | ✅ (82) | ❌ MISSING | ❌ MISSING | ✅ (82) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Sportive` | ✅ (1,349) | ❌ MISSING | ❌ MISSING | ✅ (1,340) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `TemizMama` | ✅ (223) | ❌ MISSING | ❌ MISSING | ✅ (222) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `ToyzzShop` | ✅ (10,078) | ❌ MISSING | ❌ MISSING | ✅ (10,078) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `VetArt` | ✅ (21) | ❌ MISSING | ❌ MISSING | ✅ (21) | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Zuhal_Muzik` | ✅ (4,682) | ❌ MISSING | ❌ MISSING | ✅ (4,682) | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 10_Education — 7-Day CSV Matrix (12/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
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

<details><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (0/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ❌ MISSING | ✅ (28) | ✅ (28) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ❌ MISSING | ✅ (4) | ✅ (4) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ❌ MISSING | ✅ (15) | ✅ (15) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ❌ MISSING | ✅ (19) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ❌ MISSING | ✅ (13) | ✅ (13) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ❌ MISSING | ✅ (23) | ✅ (23) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (198) | ✅ (199) | ❌ MISSING | ✅ (198) | ✅ (199) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (497) | ✅ (472) | ❌ MISSING | ✅ (471) | ✅ (475) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (166) | ✅ (175) | ❌ MISSING | ✅ (167) | ✅ (164) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (30) | ✅ (32) | ❌ MISSING | ✅ (30) | ✅ (30) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (24) | ✅ (18) | ❌ MISSING | ✅ (18) | ✅ (19) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (73) | ✅ (69) | ❌ MISSING | ✅ (70) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (497) | ✅ (492) | ❌ MISSING | ✅ (487) | ✅ (490) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (493) | ✅ (488) | ❌ MISSING | ✅ (488) | ✅ (486) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (49) | ✅ (48) | ❌ MISSING | ✅ (48) | ✅ (48) | ❌ MISSING | ❌ MISSING |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (145) | ✅ (143) | ❌ MISSING | ✅ (144) | ✅ (148) | ❌ MISSING | ❌ MISSING |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ❌ MISSING | ✅ (7) | ✅ (7) | ❌ MISSING | ❌ MISSING |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ❌ MISSING | ✅ (1) | ✅ (1) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ❌ MISSING | ✅ (54) | ✅ (54) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ❌ MISSING | ✅ (25) | ✅ (25) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Burger King` | ✅ (96) | ✅ (92) | ❌ MISSING | ✅ (109) | ✅ (97) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Domino's` | ✅ (73) | ✅ (73) | ❌ MISSING | ✅ (73) | ✅ (73) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ❌ MISSING | ✅ (59) | ✅ (59) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Köfteci Yusuf` | ✅ (20) | ✅ (20) | ❌ MISSING | ✅ (20) | ✅ (20) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ❌ MISSING | ✅ (72) | ✅ (72) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ❌ MISSING | ✅ (35) | ✅ (35) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ❌ MISSING | ✅ (91) | ✅ (91) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ❌ MISSING | ✅ (11) | ✅ (11) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Simit Sarayı` | ✅ (51) | ✅ (45) | ❌ MISSING | ✅ (48) | ✅ (52) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Starbucks` | ✅ (108) | ✅ (101) | ❌ MISSING | ✅ (103) | ✅ (108) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Tavuk Dünyası` | ✅ (56) | ✅ (56) | ❌ MISSING | ✅ (56) | ✅ (56) | ❌ MISSING | ❌ MISSING |
| `Restaurants/Terra Pizza` | ✅ (89) | ✅ (87) | ❌ MISSING | ✅ (88) | ✅ (88) | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (9/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) | ✅ (324) |
| `EarthquakeInsurance/DASK` | ✅ (14) | ❌ MISSING | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ❌ MISSING | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ❌ MISSING | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) | ✅ (39) |
| `MoneyTransferFees/YapiKredi` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ❌ MISSING | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) | ✅ (245) |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (40/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-11-26` | `2026-11-27` | `2026-11-28` | `2026-11-29` | `2026-11-30` | `2026-12-01` | `2026-12-02` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (495) | ✅ (492) | ✅ (497) | ✅ (486) | ✅ (498) | ✅ (485) | ✅ (496) |
| `Cosmetics/BeymenBeauty` | ✅ (19,552) | ✅ (19,560) | ✅ (19,499) | ✅ (19,369) | ✅ (19,151) | ✅ (19,137) | ✅ (19,179) |
| `Cosmetics/Dermoeczanem` | ✅ (11,266) | ✅ (11,273) | ✅ (11,276) | ✅ (11,275) | ✅ (11,276) | ✅ (11,272) | ✅ (11,262) |
| `Cosmetics/Dermomarket` | ✅ (12,699) | ✅ (12,676) | ✅ (12,666) | ✅ (12,642) | ✅ (12,486) | ✅ (12,561) | ✅ (12,544) |
| `Cosmetics/Eveshop` | ✅ (8,263) | ✅ (8,270) | ✅ (8,282) | ✅ (8,282) | ✅ (8,283) | ✅ (8,283) | ✅ (8,293) |
| `Cosmetics/Flormar` | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) | ✅ (354) |
| `Cosmetics/GoldenRose` | ✅ (1,941) | ✅ (1,941) | ✅ (1,940) | ✅ (1,940) | ✅ (1,940) | ✅ (1,936) | ✅ (1,934) |
| `Cosmetics/Gratis` | ✅ (12,326) | ✅ (13,347) | ✅ (13,362) | ✅ (13,361) | ✅ (13,361) | ✅ (13,565) | ✅ (13,580) |
| `Cosmetics/Kozmela` | ✅ (7,785) | ✅ (7,905) | ✅ (7,933) | ✅ (7,933) | ✅ (7,933) | ✅ (8,278) | ✅ (8,318) |
| `Cosmetics/LOccitane` | ✅ (435) | ✅ (435) | ✅ (435) | ✅ (442) | ✅ (442) | ✅ (442) | ✅ (444) |
| `Cosmetics/M&S` | ✅ (93) | ✅ (88) | ✅ (86) | ✅ (84) | ✅ (80) | ✅ (83) | ✅ (84) |
| `Cosmetics/Pazarium` | ✅ (453) | ✅ (451) | ✅ (456) | ✅ (452) | ✅ (447) | ✅ (448) | ✅ (447) |
| `Cosmetics/Rossmann` | ✅ (9,080) | ✅ (9,101) | ✅ (9,294) | ✅ (9,302) | ✅ (9,281) | ✅ (9,211) | ✅ (9,213) |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) |
| `Getir` | ❌ MISSING | ❌ MISSING | ✅ (1,269) | ✅ (1,269) | ✅ (1,272) | ✅ (1,261) | ✅ (1,261) |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `Hairdresser/KolayRandevu` | ✅ (69) | ✅ (67) | ✅ (67) | ✅ (66) | ✅ (66) | ✅ (71) | ✅ (72) |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ✅ (7,544) |
| `PersonalEffects/AtasunOptik` | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (169) | ✅ (168) | ✅ (170) | ✅ (169) |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) |
| `PersonalEffects/CivilBaby` | ✅ (200) | ✅ (183) | ✅ (179) | ✅ (176) | ✅ (176) | ✅ (218) | ✅ (216) |
| `PersonalEffects/Derimod` | ✅ (519) | ✅ (519) | ✅ (506) | ✅ (505) | ✅ (500) | ✅ (501) | ✅ (514) |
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
| `01_Food` | `Gurmar` | ❌ EMPTY |
| `01_Food` | `Hakmar` | ❌ MISSING |
| `01_Food` | `HappyCenter` | ❌ MISSING |
| `01_Food` | `Migros` | ❌ MISSING |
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
| `06_Health` | `Diagnostic&Surgical Services` | ❌ MISSING |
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

</details>


---

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-01)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `03_Clothing` | `Mudo` | 1,988 | 1,745 | -243 | **-12.2%** | ⚠️ Partial Loss |

</details>
