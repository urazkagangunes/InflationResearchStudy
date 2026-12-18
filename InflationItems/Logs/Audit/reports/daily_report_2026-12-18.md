# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard
> **Audit Date:** `2026-12-18` | **Updated At:** `2026-12-18 19:35:19` | **Overall Success:** `157/328` (**47.9%**) | **Total Items Collected:** `293,834`

🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-2026-12-18) | [📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | [🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)

📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | [`daily_audit_history.csv`](./daily_audit_history.csv)


---

## 1. 💹 Inflation Summary (`2026-12-18`)

> **At a Glance:** TÜİK-weighted headline inflation is **-0.25%** today (`1d`), **-0.04%** this week (`7d`), **+0.74%** over 30 days (`30d`).

> 🔗 **Chained Daily CPI:** **Index:** `100.58` (base `2026-11-24=100`) | **Cumulative:** `+0.58%` | **Month-to-Date (`2026-12`):** `+0.52%`

> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)

| Metric | Daily (1d)<br>`vs 2026-12-17` | Weekly (7d)<br>`vs 2026-12-11` | Monthly (30d)<br>`vs 2026-11-18` |
| :--- | :---: | :---: | :---: |
| **Headline CPI** *(TÜİK-Weighted, incl. Rent)* | **-0.25%** | **-0.04%** | **+0.74%** |
| **Product CPI** *(TÜİK-Weighted, excl. Rent)* | -0.29% | -0.06% | +0.66% |
| **Simple Average** *(Carli — equal product weight)* | -0.17% | -0.20% | +0.52% |
| **Basket Total Change** *(Dutot — sum of prices)* | -0.18% | -0.23% | -0.30% |
| **Rent Only** *(Housing `0411`)* | -0.02% | +0.03% | +1.20% |
| **Chained CPI** *(compounded daily `1d` links)* | **-0.25%** | **+0.16%** | N/A |
| **Matched Products** *(same item on both dates)* | 255,821 | 242,256 | 229,249 |
| **TÜİK Basket Coverage** *(share of CPI weight)* | 73.5% | 73.4% | 69.3% |
| **Subcategory Coverage** *(COICOP subcategories)* | 271/428 (63.3%) | 270/428 (63.1%) | 257/428 (60.0%) |
| **Price Changes** *(Up / Down / Same)* | 🔺 1.4% Up · 🔻 1.6% Down · ➖ 97.0% Same | 🔺 5.7% Up · 🔻 4.5% Down · ➖ 89.8% Same | 🔺 15.9% Up · 🔻 10.2% Down · ➖ 73.9% Same |

<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>


_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._


| Code | Category | Weight | Scrapers | Daily (1d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Weekly (7d)<br><sub>Inflation · Weight Cov · Subcategories</sub> | Monthly (30d)<br><sub>Inflation · Weight Cov · Subcategories</sub> |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `01` | Gıda ve alkolsüz içecekler | 24.44% | 22/24 | **-0.32%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+0.18%**<br><sub>100.0% wt · 130/130 subcats</sub> | **+2.25%**<br><sub>100.0% wt · 130/130 subcats</sub> |
| `02` | Alkollü içecekler, tütün ve tütün ürünleri | 2.75% | 16/16 | **+0.62%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.29%**<br><sub>100.0% wt · 6/6 subcats</sub> | **+1.81%**<br><sub>100.0% wt · 6/6 subcats</sub> |
| `03` | Giyim ve ayakkabı | 7.90% | 0/24 | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> | N/A<br><sub>0.0% wt · 0/62 subcats</sub> |
| `04` | Konut, su, elektrik, gaz ve diğer yakıtlar | 11.40% | 0/21 | **-0.02%**<br><sub>59.3% wt · 1/14 subcats</sub> | **+0.03%**<br><sub>59.3% wt · 1/14 subcats</sub> | **+1.20%**<br><sub>59.3% wt · 1/14 subcats</sub> |
| `05` | Mobilya, mefruşat ve ev ekipmanları | 7.92% | 29/32 | **-0.48%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-1.05%**<br><sub>100.0% wt · 54/54 subcats</sub> | **-0.92%**<br><sub>100.0% wt · 54/54 subcats</sub> |
| `06` | Sağlık | 2.79% | 19/20 | **+0.00%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.10%**<br><sub>100.0% wt · 19/19 subcats</sub> | **+0.50%**<br><sub>100.0% wt · 19/19 subcats</sub> |
| `07` | Ulaştırma | 16.62% | 35/36 | **-0.00%**<br><sub>100.0% wt · 34/34 subcats</sub> | **-0.10%**<br><sub>99.6% wt · 33/34 subcats</sub> | **-0.61%**<br><sub>74.4% wt · 23/34 subcats</sub> |
| `08` | Bilgi ve iletişim | 3.10% | 0/30 | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> | N/A<br><sub>0.0% wt · 0/11 subcats</sub> |
| `09` | Eğlence, dinlence, spor ve kültür | 4.34% | 0/31 | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> | N/A<br><sub>0.0% wt · 0/30 subcats</sub> |
| `10` | Eğitim hizmetleri | 2.02% | 0/12 | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> | N/A<br><sub>0.0% wt · 0/6 subcats</sub> |
| `11` | Lokantalar ve konaklama hizmetleri | 11.13% | 32/33 | **-0.85%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.16%**<br><sub>100.0% wt · 20/20 subcats</sub> | **-0.02%**<br><sub>100.0% wt · 17/20 subcats</sub> |
| `12` | Sigorta ve finansal hizmetler | 1.07% | 4/9 | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.00%**<br><sub>100.0% wt · 7/7 subcats</sub> | **+0.36%**<br><sub>100.0% wt · 7/7 subcats</sub> |
| `13` | Kişisel bakım, sosyal koruma ve diğer | 4.49% | 0/40 | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> | N/A<br><sub>0.0% wt · 0/35 subcats</sub> |

</details>


---

## 2. 📈 13 Categories Daily Status Table
| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`01_Food`** | 22 / 24 | 91.7% | 92,527 rows | 🟡 **Partial Success** | [📄 `01_Food_daily_status.csv`](./categories/01_Food_daily_status.csv) |
| **`02_Alcohol_Tobacco`** | 16 / 16 | 100.0% | 4,057 rows | 🟢 **Complete (100%)** | [📄 `02_Alcohol_Tobacco_daily_status.csv`](./categories/02_Alcohol_Tobacco_daily_status.csv) |
| **`03_Clothing`** | 0 / 24 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `03_Clothing_daily_status.csv`](./categories/03_Clothing_daily_status.csv) |
| **`04_Housing`** | 0 / 21 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `04_Housing_daily_status.csv`](./categories/04_Housing_daily_status.csv) |
| **`05_Furnishings`** | 29 / 32 | 90.6% | 148,437 rows | 🟡 **Partial Success** | [📄 `05_Furnishings_daily_status.csv`](./categories/05_Furnishings_daily_status.csv) |
| **`06_Health`** | 19 / 20 | 95.0% | 23,986 rows | 🟡 **Partial Success** | [📄 `06_Health_daily_status.csv`](./categories/06_Health_daily_status.csv) |
| **`07_Transport`** | 35 / 36 | 97.2% | 21,686 rows | 🟡 **Partial Success** | [📄 `07_Transport_daily_status.csv`](./categories/07_Transport_daily_status.csv) |
| **`08_Communication`** | 0 / 30 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `08_Communication_daily_status.csv`](./categories/08_Communication_daily_status.csv) |
| **`09_Recreation`** | 0 / 31 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `09_Recreation_daily_status.csv`](./categories/09_Recreation_daily_status.csv) |
| **`10_Education`** | 0 / 12 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `10_Education_daily_status.csv`](./categories/10_Education_daily_status.csv) |
| **`11_Restaurants`** | 32 / 33 | 97.0% | 3,113 rows | 🟡 **Partial Success** | [📄 `11_Restaurants_daily_status.csv`](./categories/11_Restaurants_daily_status.csv) |
| **`12_Insurance`** | 4 / 9 | 44.4% | 28 rows | 🔴 **Critical Missing** | [📄 `12_Insurance_daily_status.csv`](./categories/12_Insurance_daily_status.csv) |
| **`13_Personal_Care`** | 0 / 40 | 0.0% | 0 rows | 🔴 **Critical Missing** | [📄 `13_Personal_Care_daily_status.csv`](./categories/13_Personal_Care_daily_status.csv) |

---

## 3. 🗓️ 7-Day CSV Tracking Matrices
The tables below directly display the current contents of `categories/*_daily_status.csv` files:

<details open><summary><b>📂 01_Food — 7-Day CSV Matrix (22/24 Active)</b> — <a href='./categories/01_Food_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A101` | ✅ (8,608) | ✅ (8,608) | ✅ (8,608) | ✅ (8,620) | ✅ (8,618) | ✅ (8,618) | ✅ (8,595) |
| `Arden` | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ✅ (3,571) | ✅ (3,574) |
| `Basdas` | ✅ (2,698) | ✅ (2,682) | ✅ (2,680) | ✅ (2,686) | ✅ (2,690) | ✅ (2,691) | ✅ (2,691) |
| `Baskent` | ✅ (92) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `BizimMarket` | ✅ (1,560) | ✅ (1,595) | ✅ (1,578) | ✅ (1,565) | ✅ (1,596) | ✅ (1,588) | ✅ (1,579) |
| `Cagri` | ✅ (7,069) | ✅ (7,074) | ✅ (7,066) | ✅ (7,073) | ✅ (7,079) | ✅ (7,076) | ✅ (7,083) |
| `CarrefourSA` | ✅ (3,937) | ✅ (4,808) | ✅ (4,903) | ✅ (4,874) | ✅ (5,047) | ✅ (5,095) | ✅ (5,070) |
| `Getir` | ✅ (6,213) | ✅ (6,227) | ✅ (6,230) | ✅ (4,203) | ✅ (3,845) | ✅ (6,253) | ❌ MISSING |
| `Gurmar` | ✅ (3,396) | ✅ (3,396) | ✅ (3,323) | ✅ (3,281) | ✅ (3,315) | ✅ (3,394) | ✅ (3,413) |
| `Hakmar` | ✅ (1,153) | ✅ (1,150) | ✅ (1,150) | ✅ (1,150) | ✅ (1,149) | ✅ (1,147) | ✅ (1,161) |
| `Hapeloglu` | ✅ (4,848) | ✅ (4,863) | ✅ (4,823) | ✅ (4,887) | ✅ (4,919) | ✅ (4,948) | ✅ (4,938) |
| `HappyCenter` | ✅ (5,967) | ✅ (5,960) | ✅ (5,960) | ✅ (5,960) | ✅ (5,968) | ✅ (6,002) | ✅ (6,006) |
| `Ideal` | ✅ (2,690) | ✅ (2,681) | ✅ (2,675) | ✅ (2,669) | ✅ (2,672) | ✅ (2,674) | ✅ (2,665) |
| `Kale` | ✅ (3,304) | ✅ (3,305) | ✅ (3,306) | ✅ (3,312) | ✅ (3,307) | ✅ (3,314) | ✅ (3,314) |
| `Kim` | ✅ (2,200) | ✅ (2,201) | ✅ (2,165) | ✅ (2,169) | ✅ (2,175) | ✅ (2,190) | ✅ (2,236) |
| `Macrocenter` | ✅ (8,089) | ✅ (8,242) | ✅ (7,739) | ✅ (7,763) | ✅ (7,809) | ✅ (7,720) | ✅ (7,558) |
| `Marketzade` | ✅ (2,774) | ✅ (2,774) | ✅ (2,770) | ✅ (2,744) | ✅ (2,744) | ✅ (2,744) | ✅ (2,744) |
| `Migros` | ✅ (7,913) | ✅ (7,955) | ✅ (7,955) | ✅ (8,055) | ✅ (8,055) | ✅ (8,040) | ✅ (8,134) |
| `Mopas` | ✅ (5,386) | ✅ (5,416) | ✅ (5,370) | ✅ (5,396) | ✅ (5,273) | ✅ (5,345) | ✅ (5,438) |
| `Pazarama` | ✅ (11,143) | ✅ (11,150) | ✅ (11,159) | ✅ (11,154) | ✅ (11,155) | ✅ (11,155) | ❌ MISSING |
| `Sariyer` | ✅ (6,332) | ✅ (6,308) | ✅ (6,261) | ✅ (6,227) | ✅ (6,260) | ✅ (6,275) | ✅ (6,269) |
| `Tarım Kredi Kooperatif` | ✅ (82) | ✅ (82) | ✅ (82) | ❌ MISSING | ✅ (65) | ✅ (65) | ✅ (65) |
| `sehzade` | ✅ (8,115) | ✅ (8,069) | ✅ (8,024) | ✅ (8,050) | ✅ (8,019) | ✅ (8,186) | ✅ (8,182) |
| `sok_market` | ✅ (1,704) | ✅ (1,704) | ✅ (1,704) | ✅ (1,716) | ✅ (1,716) | ✅ (1,718) | ✅ (1,721) |


</details>

<details open><summary><b>📂 02_Alcohol_Tobacco — 7-Day CSV Matrix (16/16 Active)</b> — <a href='./categories/02_Alcohol_Tobacco_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AlkolFiyatlari` | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) | ✅ (333) |
| `AntalyaHurses` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (56) | ✅ (56) | ✅ (56) |
| `AydinHavadisleri` | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) | ✅ (322) |
| `BirGun` | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) | ✅ (566) |
| `Butikicki` | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) | ✅ (96) |
| `EnUcuzFiyatlari` | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `HaberGazetesi` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `IyiSarap` | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) | ✅ (507) |
| `KarekodMetro` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `KarekodMigros` | ✅ (590) | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (659) | ✅ (659) |
| `KarekodSigara` | ✅ (142) | ✅ (142) | ✅ (143) | ✅ (144) | ✅ (144) | ✅ (144) | ✅ (144) |
| `MilliGazete` | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) | ✅ (104) |
| `Pazarama` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `PiyasaDetay` | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) | ✅ (132) |
| `RizeTakip` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `TekelList` | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) | ✅ (848) |
| `WOWTURKEY` | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (52) | ✅ (56) |


</details>

<details><summary><b>📂 03_Clothing — 7-Day CSV Matrix (0/24 Active)</b> — <a href='./categories/03_Clothing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Altınyıldız` | ✅ (3,457) | ✅ (3,482) | ✅ (3,475) | ✅ (3,488) | ✅ (3,510) | ✅ (3,517) | ❌ MISSING |
| `Avva` | ✅ (1,609) | ✅ (1,630) | ✅ (1,604) | ✅ (1,604) | ✅ (1,604) | ✅ (1,614) | ❌ MISSING |
| `Bershka/ProductData` | ✅ (5,633) | ✅ (5,640) | ✅ (5,632) | ✅ (5,640) | ✅ (5,649) | ✅ (5,479) | ❌ MISSING |
| `Civil` | ✅ (10,288) | ✅ (10,319) | ✅ (10,225) | ✅ (10,307) | ✅ (10,281) | ✅ (9,251) | ❌ MISSING |
| `Colins` | ✅ (5,798) | ✅ (5,771) | ✅ (5,734) | ✅ (5,771) | ✅ (5,743) | ✅ (5,798) | ❌ MISSING |
| `Defacto` | ✅ (8,588) | ✅ (8,606) | ✅ (8,448) | ✅ (8,609) | ✅ (8,755) | ✅ (8,922) | ❌ MISSING |
| `DryCenter` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `DryCleanExpress` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `H&M` | ✅ (18,590) | ✅ (18,673) | ✅ (18,786) | ✅ (18,642) | ✅ (16,703) | ✅ (16,707) | ❌ MISSING |
| `Koton` | ✅ (28,715) | ✅ (28,691) | ✅ (28,274) | ✅ (28,346) | ✅ (28,224) | ✅ (28,237) | ❌ MISSING |
| `LCWaikiki` | ✅ (18,303) | ✅ (18,187) | ✅ (18,126) | ✅ (18,389) | ✅ (18,340) | ✅ (18,455) | ❌ MISSING |
| `Loft` | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ✅ (4,785) | ❌ MISSING |
| `Lufian` | ✅ (2,537) | ✅ (2,564) | ✅ (2,536) | ✅ (2,591) | ✅ (2,614) | ✅ (2,605) | ❌ MISSING |
| `Mudo` | ✅ (1,636) | ✅ (1,839) | ✅ (1,627) | ✅ (1,954) | ✅ (2,112) | ✅ (2,161) | ❌ MISSING |
| `Pazarama` | ✅ (6,588) | ✅ (6,604) | ✅ (6,624) | ✅ (6,590) | ✅ (6,634) | ✅ (6,631) | ❌ MISSING |
| `PullandBear` | ✅ (2,463) | ✅ (2,470) | ✅ (2,444) | ✅ (2,500) | ✅ (2,534) | ✅ (2,538) | ❌ MISSING |
| `Stradivarius` | ✅ (3,995) | ✅ (3,806) | ✅ (3,813) | ✅ (4,002) | ✅ (3,980) | ✅ (4,029) | ❌ MISSING |
| `Temiz` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ❌ MISSING |
| `TerzilerOdasi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ❌ MISSING |
| `Vakko` | ✅ (7,296) | ✅ (7,279) | ✅ (7,261) | ✅ (7,256) | ✅ (7,274) | ✅ (7,345) | ❌ MISSING |
| `Zara` | ✅ (7,276) | ✅ (7,243) | ✅ (7,245) | ✅ (7,286) | ✅ (7,274) | ✅ (7,334) | ❌ MISSING |
| `adL` | ✅ (2,864) | ✅ (2,780) | ✅ (2,756) | ✅ (2,776) | ✅ (2,791) | ✅ (2,814) | ❌ MISSING |
| `addax` | ✅ (1,663) | ✅ (1,663) | ✅ (1,663) | ✅ (1,650) | ✅ (1,636) | ✅ (1,640) | ❌ MISSING |
| `beymenclub` | ✅ (1,865) | ✅ (1,859) | ✅ (1,843) | ✅ (1,842) | ✅ (1,841) | ✅ (1,835) | ❌ MISSING |


</details>

<details><summary><b>📂 04_Housing — 7-Day CSV Matrix (0/21 Active)</b> — <a href='./categories/04_Housing_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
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

<details open><summary><b>📂 05_Furnishings — 7-Day CSV Matrix (29/32 Active)</b> — <a href='./categories/05_Furnishings_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ConstructionSuppliesMarkets/AfeksYapiMarket` | ✅ (12,540) | ✅ (12,540) | ✅ (12,540) | ✅ (12,539) | ✅ (12,537) | ✅ (12,537) | ✅ (12,537) |
| `ConstructionSuppliesMarkets/Bauhaus` | ✅ (31,063) | ✅ (31,785) | ✅ (31,409) | ✅ (31,785) | ✅ (31,407) | ✅ (30,849) | ❌ MISSING |
| `ConstructionSuppliesMarkets/Ereyon` | ✅ (1,340) | ✅ (1,337) | ✅ (1,336) | ✅ (1,342) | ✅ (1,345) | ✅ (1,341) | ✅ (1,341) |
| `ConstructionSuppliesMarkets/FiltasYapi` | ✅ (299) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) |
| `ConstructionSuppliesMarkets/HanCivata` | ✅ (1,082) | ✅ (1,082) | ✅ (1,082) | ✅ (1,083) | ✅ (1,084) | ✅ (1,084) | ✅ (1,084) |
| `ConstructionSuppliesMarkets/Hausmart` | ✅ (245) | ✅ (244) | ✅ (244) | ✅ (244) | ✅ (250) | ✅ (249) | ✅ (249) |
| `ConstructionSuppliesMarkets/Koctas` | ✅ (6,484) | ✅ (6,523) | ✅ (6,377) | ✅ (6,712) | ✅ (3,279) | ✅ (6,311) | ✅ (5,328) |
| `ConstructionSuppliesMarkets/LoyaMakina` | ✅ (1,639) | ✅ (1,651) | ✅ (1,651) | ✅ (1,652) | ✅ (1,651) | ✅ (1,651) | ✅ (1,651) |
| `ConstructionSuppliesMarkets/Nalburadam` | ✅ (2,309) | ✅ (2,309) | ✅ (2,309) | ✅ (2,316) | ✅ (2,314) | ✅ (2,314) | ✅ (2,317) |
| `ConstructionSuppliesMarkets/Nalburcuk` | ✅ (19,057) | ✅ (19,060) | ✅ (18,484) | ✅ (19,059) | ✅ (19,059) | ✅ (19,062) | ✅ (19,060) |
| `ConstructionSuppliesMarkets/Nalburtek` | ✅ (5,169) | ✅ (5,169) | ✅ (5,169) | ✅ (5,167) | ✅ (5,168) | ✅ (5,169) | ✅ (5,188) |
| `ConstructionSuppliesMarkets/SanatYapiOnline` | ✅ (1,926) | ✅ (1,939) | ✅ (1,939) | ✅ (1,941) | ✅ (1,992) | ✅ (1,992) | ✅ (2,006) |
| `ConstructionSuppliesMarkets/TasciYapiMarket` | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) | ✅ (1,502) |
| `ConstructionSuppliesMarkets/Yapıyoz` | ✅ (674) | ✅ (673) | ✅ (671) | ✅ (672) | ✅ (672) | ✅ (672) | ✅ (672) |
| `ConstructionSuppliesMarkets/yapimaks` | ✅ (8,294) | ✅ (8,285) | ✅ (8,281) | ✅ (8,280) | ✅ (8,278) | ✅ (8,304) | ✅ (8,299) |
| `Getir` | ✅ (909) | ✅ (907) | ✅ (904) | ✅ (905) | ✅ (905) | ✅ (904) | ❌ MISSING |
| `HomeGoods/Armut` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `HomeGoods/Bellona` | ✅ (1,447) | ✅ (1,447) | ✅ (1,447) | ✅ (1,456) | ✅ (1,458) | ✅ (1,458) | ✅ (1,447) |
| `HomeGoods/Chakra` | ✅ (981) | ✅ (1,013) | ✅ (1,021) | ✅ (1,036) | ✅ (1,028) | ✅ (1,020) | ✅ (1,011) |
| `HomeGoods/EnglishHome` | ✅ (4,791) | ✅ (4,842) | ✅ (4,648) | ✅ (4,632) | ✅ (4,681) | ✅ (4,618) | ✅ (4,639) |
| `HomeGoods/Ikea` | ✅ (19,938) | ✅ (19,938) | ✅ (19,938) | ✅ (19,928) | ✅ (20,052) | ✅ (20,053) | ✅ (20,209) |
| `HomeGoods/Istikbal` | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,302) | ✅ (1,305) | ✅ (1,289) | ✅ (1,253) |
| `HomeGoods/Karaca` | ✅ (19,923) | ✅ (19,442) | ✅ (19,313) | ✅ (19,443) | ✅ (19,338) | ✅ (19,667) | ✅ (19,630) |
| `HomeGoods/LCW Home` | ✅ (1,956) | ✅ (1,733) | ✅ (1,635) | ✅ (2,018) | ✅ (2,084) | ✅ (1,863) | ✅ (1,813) |
| `HomeGoods/MadameCoco` | ✅ (3,799) | ✅ (3,768) | ✅ (3,626) | ✅ (3,742) | ✅ (3,742) | ✅ (3,657) | ✅ (3,642) |
| `HomeGoods/MediaMarkt` | ✅ (491) | ✅ (486) | ✅ (481) | ✅ (476) | ✅ (474) | ✅ (485) | ✅ (488) |
| `HomeGoods/OnlineKombi` | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) | ✅ (85) |
| `HomeGoods/Tchibo` | ✅ (549) | ✅ (543) | ✅ (540) | ✅ (532) | ✅ (529) | ✅ (527) | ✅ (520) |
| `HomeGoods/Vestel` | ✅ (315) | ✅ (315) | ✅ (315) | ✅ (316) | ✅ (311) | ✅ (311) | ✅ (311) |
| `HomeGoods/Vivense` | ✅ (26,576) | ✅ (26,576) | ✅ (26,575) | ✅ (27,069) | ✅ (26,821) | ✅ (26,614) | ✅ (28,431) |
| `HomeGoods/jysk` | ✅ (3,394) | ✅ (3,395) | ✅ (3,391) | ✅ (3,405) | ✅ (3,402) | ✅ (3,402) | ✅ (3,409) |
| `Pazarama` | ✅ (36,591) | ✅ (36,609) | ✅ (36,650) | ✅ (36,670) | ✅ (36,705) | ✅ (36,700) | ❌ MISSING |


</details>

<details open><summary><b>📂 06_Health — 7-Day CSV Matrix (19/20 Active)</b> — <a href='./categories/06_Health_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AduHastanesi` | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) | ✅ (69) |
| `AntalyaDisKlinik` | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) | ✅ (27) |
| `Armut` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Baymedikal` | ✅ (560) | ✅ (560) | ✅ (560) | ✅ (556) | ✅ (556) | ✅ (557) | ✅ (557) |
| `Fizyoterapistimiz` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Getir` | ✅ (47) | ✅ (48) | ✅ (48) | ✅ (51) | ✅ (51) | ✅ (52) | ❌ MISSING |
| `GozumOptik` | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) | ✅ (31) |
| `IstanbulLaboratuvarlari` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `KSHFT` | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) | ✅ (8,046) |
| `KasTipMerkezi` | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) | ✅ (16) |
| `Kav_Ttb` | ✅ (7,762) | ✅ (7,762) | ✅ (7,762) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) | ✅ (7,761) |
| `LensMarket` | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) | ✅ (135) |
| `LensOptik` | ✅ (177) | ✅ (177) | ✅ (177) | ✅ (177) | ✅ (179) | ✅ (179) | ✅ (179) |
| `LensOptikal` | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (103) | ✅ (105) |
| `Lensci` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `Medikalcim` | ✅ (799) | ✅ (799) | ✅ (799) | ✅ (799) | ✅ (799) | ✅ (793) | ✅ (793) |
| `Poylin` | ✅ (158) | ✅ (158) | ✅ (158) | ✅ (158) | ✅ (158) | ✅ (158) | ✅ (158) |
| `Selcukecza` | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) | ✅ (5,679) |
| `SgkKatilimPayi` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `ido_org` | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) | ✅ (294) |


</details>

<details open><summary><b>📂 07_Transport — 7-Day CSV Matrix (35/36 Active)</b> — <a href='./categories/07_Transport_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuelAndTariffs/EGO` | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) | ✅ (616) |
| `FuelAndTariffs/EPDKLPG` | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) | ✅ (1,880) |
| `FuelAndTariffs/ESHOT` | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) | ✅ (120) |
| `FuelAndTariffs/IETT` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `FuelAndTariffs/KGM` | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) | ✅ (11,886) |
| `FuelAndTariffs/Opet` | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (246) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/PetrolOfisi` | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) | ✅ (164) |
| `FuelAndTariffs/TUHIM` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (59) |
| `FuelAndTariffs/Trugo` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `FuelAndTariffs/ZES` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Pazarama` | ✅ (23,220) | ✅ (23,218) | ✅ (23,287) | ✅ (23,297) | ✅ (23,226) | ✅ (23,218) | ❌ MISSING |
| `PublicTransportation/Boat` | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) | ✅ (131) |
| `PublicTransportation/Ferry` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) |
| `PublicTransportation/Flights/EnuygunDomestic` | ✅ (36) | ✅ (48) | ✅ (37) | ✅ (53) | ✅ (47) | ✅ (45) | ✅ (50) |
| `PublicTransportation/Flights/EnuygunInternational` | ✅ (13) | ✅ (16) | ✅ (13) | ✅ (15) | ✅ (13) | ✅ (16) | ✅ (17) |
| `PublicTransportation/IntercityBus/MetroTurizm` | ✅ (42) | ✅ (42) | ✅ (37) | ✅ (36) | ✅ (37) | ✅ (38) | ✅ (40) |
| `PublicTransportation/Minibus` | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) | ✅ (5,626) |
| `PublicTransportation/Taxi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `PublicTransportation/Train` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Services/EnuygunWindyCar` | ✅ (4) | ✅ (5) | ✅ (5) | ✅ (6) | ✅ (6) | ✅ (3) | ✅ (1) |
| `Services/EtasNakliyat` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `Services/IKEA` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/IsikSurucu` | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) | ✅ (6) |
| `Services/TUVTURK` | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) | ✅ (5) |
| `Services/YurticiKargo` | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) | ✅ (80) |
| `VehiclePrices/Akakce` | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) | ✅ (63) |
| `VehiclePrices/Arabam` | ✅ (46) | ✅ (49) | ✅ (50) | ✅ (44) | ✅ (48) | ✅ (47) | ✅ (48) |
| `VehiclePrices/Decathlon` | ✅ (95) | ✅ (95) | ✅ (95) | ✅ (95) | ✅ (95) | ✅ (95) | ✅ (95) |
| `VehiclePrices/Euromaster` | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) | ✅ (90) |
| `VehiclePrices/Honda` | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) | ✅ (44) |
| `VehiclePrices/Hyundai` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `VehiclePrices/Lastikcim` | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (30) | ✅ (32) | ✅ (32) | ✅ (32) |
| `VehiclePrices/Mondial` | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) | ✅ (56) |
| `VehiclePrices/Renault` | ✅ (24) | ✅ (24) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `VehiclePrices/Salcano` | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) | ✅ (194) |
| `VehiclePrices/Toyota` | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) | ✅ (22) |


</details>

<details><summary><b>📂 08_Communication — 7-Day CSV Matrix (0/30 Active)</b> — <a href='./categories/08_Communication_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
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
| `Pazarama` | ✅ (8,314) | ✅ (8,304) | ✅ (8,302) | ✅ (8,317) | ✅ (8,323) | ✅ (8,325) | ❌ MISSING |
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

<details><summary><b>📂 09_Recreation — 7-Day CSV Matrix (0/31 Active)</b> — <a href='./categories/09_Recreation_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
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
| `Getir` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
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
| `Pazarama` | ✅ (28,564) | ✅ (28,547) | ✅ (28,573) | ✅ (28,582) | ✅ (28,583) | ✅ (28,583) | ❌ MISSING |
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

<details><summary><b>📂 10_Education — 7-Day CSV Matrix (0/12 Active)</b> — <a href='./categories/10_Education_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Kolejo` | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ✅ (620) | ❌ MISSING |
| `MajorChains_Primary` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |
| `OkulComTr_Lise` | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ✅ (182) | ❌ MISSING |
| `OkulComTr_Ortaokul` | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ✅ (112) | ❌ MISSING |
| `OkulComTr_Preschool` | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ✅ (73) | ❌ MISSING |
| `Open_Education` | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ✅ (116) | ❌ MISSING |
| `Preschool_Education` | ❌ MISSING | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ❌ MISSING |
| `Prestigious_HighSchools` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ❌ MISSING |
| `Primary_Education` | ❌ MISSING | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ✅ (60) | ❌ MISSING |
| `Private_Primary_School` | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ✅ (133) | ❌ MISSING |
| `Private_University` | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ✅ (2,306) | ❌ MISSING |
| `Top_Foundation_Universities` | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ✅ (40) | ❌ MISSING |


</details>

<details open><summary><b>📂 11_Restaurants — 7-Day CSV Matrix (32/33 Active)</b> — <a href='./categories/11_Restaurants_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Accommodations/Dormitories/Ankara Üniversitesi` | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) | ✅ (28) |
| `Accommodations/Dormitories/Başkent Üniversitesi` | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) | ✅ (4) |
| `Accommodations/Dormitories/Bilkent Üniversitesi` | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) | ✅ (15) |
| `Accommodations/Dormitories/Özyeğin Üniversitesi` | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) | ✅ (19) |
| `Accommodations/Dormitories/İstanbul Beykent Üniversitesi` | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) | ✅ (13) |
| `Accommodations/Dormitories/İstanbul Teknik Üniversitesi` | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Ankara` | ✅ (173) | ✅ (176) | ✅ (174) | ✅ (181) | ✅ (180) | ✅ (183) | ✅ (184) |
| `Accommodations/Hotels/Enuygun/Antalya` | ✅ (486) | ✅ (484) | ✅ (483) | ✅ (481) | ✅ (482) | ✅ (499) | ✅ (496) |
| `Accommodations/Hotels/Enuygun/Bursa` | ✅ (156) | ✅ (156) | ✅ (157) | ✅ (163) | ✅ (156) | ✅ (154) | ✅ (166) |
| `Accommodations/Hotels/Enuygun/Diyarbakir` | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (26) | ✅ (27) | ✅ (28) |
| `Accommodations/Hotels/Enuygun/Erzurum` | ✅ (20) | ✅ (20) | ✅ (19) | ✅ (18) | ✅ (19) | ✅ (19) | ✅ (23) |
| `Accommodations/Hotels/Enuygun/Gaziantep` | ✅ (57) | ✅ (57) | ✅ (54) | ✅ (56) | ✅ (54) | ✅ (59) | ✅ (60) |
| `Accommodations/Hotels/Enuygun/Istanbul` | ✅ (491) | ✅ (495) | ✅ (497) | ✅ (494) | ✅ (494) | ✅ (498) | ✅ (499) |
| `Accommodations/Hotels/Enuygun/Izmir` | ✅ (484) | ✅ (486) | ✅ (479) | ✅ (487) | ✅ (480) | ✅ (498) | ✅ (498) |
| `Accommodations/Hotels/Enuygun/Konya` | ✅ (42) | ✅ (43) | ✅ (40) | ✅ (46) | ✅ (42) | ✅ (45) | ✅ (48) |
| `Accommodations/Hotels/Enuygun/Trabzon` | ✅ (146) | ✅ (141) | ✅ (139) | ✅ (149) | ✅ (138) | ✅ (143) | ✅ (150) |
| `Canteens/AkdenizUniversitesi` | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) | ✅ (7) |
| `Canteens/BingolUniversitesi` | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) | ✅ (1) |
| `Restaurants/Anzelha` | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) | ✅ (54) |
| `Restaurants/Aşkana Mantı` | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) | ✅ (25) |
| `Restaurants/Burger King` | ✅ (94) | ✅ (100) | ✅ (91) | ✅ (88) | ✅ (103) | ✅ (103) | ✅ (103) |
| `Restaurants/Domino's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (73) | ✅ (73) |
| `Restaurants/Komagene` | ✅ (59) | ✅ (59) | ✅ (59) | ✅ (51) | ✅ (59) | ✅ (60) | ✅ (60) |
| `Restaurants/Köfteci Yusuf` | ✅ (18) | ✅ (18) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) | ✅ (20) |
| `Restaurants/Little Caesars` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `Restaurants/McDonald's` | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) | ✅ (72) |
| `Restaurants/Oses Çiğ Köfte` | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) | ✅ (35) |
| `Restaurants/Pizza Bulls` | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) | ✅ (91) |
| `Restaurants/Publin` | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) | ✅ (11) |
| `Restaurants/Simit Sarayı` | ✅ (51) | ✅ (50) | ✅ (52) | ✅ (51) | ✅ (75) | ✅ (50) | ✅ (53) |
| `Restaurants/Starbucks` | ✅ (103) | ✅ (101) | ✅ (107) | ✅ (111) | ✅ (117) | ✅ (107) | ✅ (110) |
| `Restaurants/Tavuk Dünyası` | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) | ✅ (55) |
| `Restaurants/Terra Pizza` | ✅ (89) | ✅ (89) | ✅ (87) | ✅ (89) | ✅ (89) | ✅ (88) | ✅ (89) |


</details>

<details open><summary><b>📂 12_Insurance — 7-Day CSV Matrix (4/9 Active)</b> — <a href='./categories/12_Insurance_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `AnnualCreditCardFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `EarthquakeInsurance/DASK` | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) | ✅ (14) |
| `HealthInsurance/TamamlayiciSaglik` | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `HealthInsurance/TurkiyeFinans` | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) | ✅ (2) |
| `HomeInsurance/TurkiyeFinans` | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) | ✅ (3) |
| `MoneyTransferFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MoneyTransferFees/YapiKredi` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |
| `MotorVehicleInsurance/EnuygunSigorta` | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) | ✅ (9) |
| `OtherBankingFees/DenizBank` | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING | ❌ MISSING |


</details>

<details open><summary><b>📂 13_Personal_Care — 7-Day CSV Matrix (0/40 Active)</b> — <a href='./categories/13_Personal_Care_daily_status.csv'>CSV File</a></summary>


| Scraper / Source | `2026-12-12` | `2026-12-13` | `2026-12-14` | `2026-12-15` | `2026-12-16` | `2026-12-17` | `2026-12-18` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Cosmetics/Avon` | ✅ (495) | ✅ (507) | ✅ (490) | ✅ (464) | ✅ (492) | ✅ (497) | ❌ MISSING |
| `Cosmetics/BeymenBeauty` | ✅ (19,329) | ✅ (19,311) | ✅ (19,225) | ✅ (19,382) | ✅ (19,382) | ✅ (19,361) | ❌ MISSING |
| `Cosmetics/Dermoeczanem` | ✅ (11,295) | ✅ (11,295) | ✅ (11,295) | ✅ (11,306) | ✅ (11,305) | ✅ (11,303) | ❌ MISSING |
| `Cosmetics/Dermomarket` | ✅ (12,481) | ✅ (12,431) | ✅ (12,298) | ✅ (12,317) | ✅ (12,230) | ✅ (12,190) | ❌ MISSING |
| `Cosmetics/Eveshop` | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,343) | ✅ (8,389) | ✅ (8,394) | ❌ MISSING |
| `Cosmetics/Flormar` | ✅ (356) | ✅ (356) | ✅ (356) | ✅ (357) | ✅ (357) | ✅ (357) | ❌ MISSING |
| `Cosmetics/GoldenRose` | ✅ (1,927) | ✅ (1,927) | ✅ (1,927) | ✅ (1,926) | ✅ (1,926) | ✅ (1,924) | ❌ MISSING |
| `Cosmetics/Gratis` | ✅ (12,296) | ✅ (12,291) | ✅ (12,289) | ✅ (12,475) | ✅ (12,106) | ✅ (12,180) | ❌ MISSING |
| `Cosmetics/Kozmela` | ✅ (8,194) | ✅ (8,194) | ✅ (8,193) | ✅ (8,157) | ✅ (8,176) | ✅ (8,152) | ❌ MISSING |
| `Cosmetics/LOccitane` | ✅ (465) | ✅ (467) | ✅ (467) | ✅ (467) | ✅ (468) | ✅ (470) | ❌ MISSING |
| `Cosmetics/M&S` | ✅ (85) | ✅ (83) | ✅ (85) | ✅ (88) | ✅ (88) | ✅ (89) | ❌ MISSING |
| `Cosmetics/Pazarium` | ✅ (421) | ✅ (423) | ✅ (419) | ✅ (416) | ✅ (412) | ✅ (410) | ❌ MISSING |
| `Cosmetics/Rossmann` | ✅ (9,366) | ✅ (9,344) | ✅ (9,332) | ✅ (9,365) | ✅ (9,372) | ✅ (9,365) | ❌ MISSING |
| `Cosmetics/Watsons` | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ✅ (9,553) | ❌ MISSING |
| `Daycare/ChildcareServices` | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ✅ (8) | ❌ MISSING |
| `Daycare/Daycare` | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ✅ (12) | ❌ MISSING |
| `Daycare/KreslerCom` | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ✅ (10) | ❌ MISSING |
| `Getir` | ✅ (1,260) | ✅ (1,260) | ✅ (1,261) | ✅ (1,262) | ✅ (1,264) | ✅ (1,264) | ❌ MISSING |
| `Hairdresser/BerberlerOdasi` | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ✅ (18) | ❌ MISSING |
| `Hairdresser/KolayRandevu` | ✅ (74) | ✅ (74) | ✅ (69) | ✅ (74) | ✅ (76) | ✅ (76) | ❌ MISSING |
| `Hairdresser/KuaforlerOdasi` | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ✅ (21) | ❌ MISSING |
| `Jewelry/Altinbas` | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ✅ (32) | ❌ MISSING |
| `Jewelry/Gold` | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ✅ (24) | ❌ MISSING |
| `Jewelry/SaatVeSaat` | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ✅ (300) | ❌ MISSING |
| `Pazarama` | ✅ (15,358) | ✅ (15,370) | ✅ (15,364) | ✅ (15,370) | ✅ (15,420) | ✅ (15,429) | ❌ MISSING |
| `PersonalEffects/AtasunOptik` | ✅ (170) | ✅ (169) | ✅ (169) | ✅ (170) | ✅ (170) | ✅ (170) | ❌ MISSING |
| `PersonalEffects/Bagmori` | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ✅ (2,898) | ❌ MISSING |
| `PersonalEffects/CivilBaby` | ✅ (224) | ✅ (223) | ✅ (222) | ✅ (226) | ✅ (223) | ✅ (210) | ❌ MISSING |
| `PersonalEffects/Derimod` | ✅ (531) | ✅ (530) | ✅ (521) | ✅ (534) | ✅ (531) | ✅ (531) | ❌ MISSING |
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
| `01_Food` | `Pazarama` | ❌ MISSING |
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
| `05_Furnishings` | `Getir` | ❌ MISSING |
| `05_Furnishings` | `Pazarama` | ❌ MISSING |
| `06_Health` | `Getir` | ❌ MISSING |
| `07_Transport` | `Pazarama` | ❌ MISSING |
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
| `11_Restaurants` | `Restaurants/Little Caesars` | ❌ MISSING |
| `12_Insurance` | `AnnualCreditCardFees/DenizBank` | ❌ MISSING |
| `12_Insurance` | `HealthInsurance/TamamlayiciSaglik` | ❌ MISSING |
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

<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; 10% vs. 2026-12-17)</b></summary>


| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `05_Furnishings` | `ConstructionSuppliesMarkets/Koctas` | 6,311 | 5,328 | -983 | **-15.6%** | ⚠️ Partial Loss |

</details>
