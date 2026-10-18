# Collection notes – CPI category 11

These notes record the collection decisions that the project README leaves open. The data feeds an inflation calculation for Turkey, so every source is a Turkish website and every price is in Turkish lira (TRY).

## Running

```powershell
python Code/run_all.py                    # full run; restaurants take about 25 minutes, accommodation about 2
python Code/run_all.py --quick            # about 30 menus and 2 hotel cities, to check that everything works
python Code/run_all.py --audit audit.csv  # also list every collected item and why it was or was not used
python Code/run_all.py --data-root C:\temp\test_data   # test run that leaves Data untouched
```

From Python: `from run_all import run_all; report = run_all()`. The exit code is 0 only when no category failed. While canteens are deferred, the exit code is always 1.

`--audit audit.csv` writes menu items to `audit.csv`, and hotels and dormitory fees to `audit-accommodation.csv` next to it.

Tests (no network): `python -m unittest discover -s tests -t .` from inside `Code`.

## Status by category

| Categories | Status |
| --- | --- |
| 11 full-service restaurant categories (1111130–1111156) | Collected from Menüm.co and Menulux |
| Çiğ köfte, Pizza, Hamburger (limited service) | Collected from Menüm.co |
| Toast, Simit, Tea (canteens) | **Deferred.** Always reported as failed: no source is configured. Classification rules are ready in their `adapter.py` files. |
| Hotel accommodation fee | Collected from Enuygun's hotel search, 10 cities |
| Private and public dormitory fee (university) | Collected from fee tables published by 4 foundation and 2 state universities |

## Sources

* **Menüm.co** (`menum.co`): a Turkish QR-menu platform. Its public sitemap (`menum.co/sitemap.xml`, about 5,500 menus) is the list of menus to sample from. Each menu page embeds its products as JSON, which is read without executing JavaScript.
* **Menulux** (`*.qr.menulux.com`): a Turkish QR-menu platform. Five reviewed public menus are read through the same guest API the menu page itself uses (`restaurant_scraper/sources/menulux.py`).

Both parsers come from the earlier `PythonProject4/hizmet_fiyatlari` package and keep its 39 tests.

**Yemeksepeti was not used.** In the earlier project it returned HTTP 403 "Access denied" after 15 restaurants.

**Access policy:**
* One transparent User-Agent and at least 5 seconds between requests.
* No proxies, identity rotation or CAPTCHA solving.
* HTTP 403 or 429, or an access-check page, stops that source for the rest of the run. The categories it serves are then reported as failed (see *Result statuses*).
* The menu list (Menüm.co's sitemap) decides a whole source, so a connection failure there is tried 3 times, 90 seconds apart, before the source is given up: about 4.5 minutes in all. A refusal (403/429) is never retried.

## Geographic scope

The scope is Turkey-wide, as far as the two platforms cover it.
* Neither platform lets you filter by city, so the sample is not geographically representative.
* Menus not priced in TRY are excluded.
* Menüm.co pages naming a Northern Cyprus location (KKTC, Lefkoşa, Girne, Gazimağusa, Güzelyurt) are excluded, because those businesses also price in TRY.

## Price basis

* **Value:** the price published on the menu at collection time, in TRY, VAT included as displayed. Turkish menus show consumer prices. Items explicitly marked "+KDV" or "KDV hariç" (VAT excluded) are excluded.
* **Unit:** one menu item as listed: portion, glass, bottle or size. Size details stay in `product_name` (for example "ABSOLUT VODKA 35 CL", "V Margherita (Pizza / Orta Boy)").
* **Excluded:**
  * service charges and cover charges
  * products whose price depends on chosen options or variants
  * add-ons (ekstra, ilave, sos)
  * set menus and combos (menü, kombo, "&", "+"). Breakfast is the exception, because a breakfast is itself a set.
* **Discounts:** a Menüm.co price is used only when the displayed price and the page's data agree.

## Service setting (full service, limited service, canteen)

Each CPI subcategory fixes both the product and where it is bought. Menus have no service-model field, so the setting is inferred from the business name and menu address (`restaurant_scraper/venues.py`):

* **canteen:** kantin, yemekhane, kafeterya, cafeteria, sosyal tesis, orduevi, lokal. These contribute nothing until a canteen source is chosen, because only educational canteens are a target.
* **retail:** butchers, delicatessens, markets, greengrocers and nut shops (raw meat by the kilo, fruit). These are read but never classified, unless the name also says restaurant, café, burger and so on, as in "Kasap Burger".
* **limited_service:** çiğ köfte, burger, pizza, döner, büfe, fast food, kokoreç, tantuni, tost and simit shops, express and take-away businesses.
* **full_service:** every other restaurant, lokanta, café, bistro and pastane.

So a pizza from a pizzeria counts as "Pizza (limited-service)". A pizza in a full-service restaurant is not collected, because no target exists for it.

## Classification

Each category folder under `Code/` has an `adapter.py` listing its matching rules: product-name patterns, menu-section patterns, exclusions and, for çiğ köfte, the venue's specialty. `restaurant_scraper/rules.py` applies them in three tiers, considering only categories of the venue's setting:

1. **Product name:** "Mercimek Çorbası" is a soup.
2. **Venue specialty:** "Normal dürüm" at a çiğ köfte shop is çiğ köfte.
3. **Menu section:** "Kıymalı" listed under "PİDE" is a pide. Side dishes (fries, salads) never enter through this tier.

Within a tier exactly one category must match. Two or more make the item **ambiguous**, and it is left out. "Döner ekmek arası" is an example: it could be a kebab or a sandwich. An item whose name identifies a product of another setting is not reassigned through its section; for example, a hamburger listed under "Ana Yemekler" on a full-service menu.

`product_name` is `business | product | menu reference`, for example `Katre Kebap | Adana Kebap | menum.co/katre-kebap`. When the section did the classifying, it is added in brackets: `PİDEGAH | KIYMALI (PİDE) | menum.co/pidegah`. When one menu lists the same name at different prices, the platform's product ID is added (`Pizza V #48213`). `category_number` (`11`) and `sub_category_number` (for example `1111130`) always come from `CPI_category_11.csv`, never from the menu.

To check or adjust the rules, run with `--audit`. Every item is then listed with the category it got or the reason it was left out:
* `ambiguous`: two categories matched.
* `other_setting`: the product belongs to a target in another service setting.
* `addon`: a sauce, extra or other add-on.
* `unmatched`: no category matched.

Edit the category's `adapter.py`, then add a test in `tests/test_classify.py`.

## Stale menus

QR menus stay online after a business stops updating them, and neither platform says when a price last changed. Old prices would bias an inflation measure downwards.

**How the check works** (`restaurant_scraper/staleness.py`):
1. Each venue is compared with the other venues of the same run on standard items, matched by their whole plain name:
   * **drinks:** tea, Turkish coffee, ayran, cola (incl. Pepsi), Fanta, Sprite, water, soda, americano, espresso, latte, cappuccino, lemonade, şalgam
   * **dishes:** mercimek soup, menemen, sahanda and sucuklu yumurta, kahvaltı tabağı, fries, sigara böreği, çoban salata, lahmacun, kıymalı and kaşarlı pide, karışık and kaşarlı tost, Adana kebap, ızgara köfte, hamburger, cheeseburger, margarita pizza, sütlaç, künefe
2. For each item sold by at least 8 venues, the run median is computed.
3. A venue's ratio is the median of its own price divided by that run median, across its standard items.
4. A venue below **0.35** is excluded entirely, as long as it has at least 2 such items.

For example, a menu with tea at 2.50 TL against a 30 TL median scores 0.08 and is excluded, while a cheap tea house at 15 TL scores 0.5 and is kept. With yearly inflation around 30%, 0.35 corresponds roughly to prices 2–3 years old.

In the full run of 16 October 2026 (300 Menüm.co menus), 101 of 208 venues could be assessed and 25 were excluded. Excluded examples: menemen at 13 TL against a 190 TL median, lahmacun at 20 TL against 120 TL, a hamburger at 60 TL against 370 TL.

**Limits:**
* Venues with fewer than 2 comparable items are kept unassessed, so stale menus among them can slip through.
* Menus last updated only a year ago are not detected.

## Sampling and run size

The menus read on each run are chosen from the Menüm.co sitemap in three pools:
* 120 menus whose names suggest a meal restaurant (lokanta, kebap, pide, ...)
* 80 other full-service menus, mostly cafés
* 100 çiğ köfte, pizza and burger businesses

Each pool is ordered by a hash of the menu address. Repeated runs therefore revisit the same menus, which keeps prices comparable over time, while newly listed menus mix in. The pools are read in turn, so a run that stops early still covers all three.

About 40% of listed menus turn out to be empty. The budgets and thresholds are in `restaurant_scraper/config.py`.

## Result statuses

* **success:** at least one price, and every source for the category was read completely.
* **empty:** every source finished normally and nothing matched. The CSV has only the header row.
* **failed:** the result is unknown or incomplete. No file is written, and an existing file for the same date is kept. This happens when:
  * a source stopped (refusal, or the network failed) or could not list its menus;
  * a hotel city search or a university fee page failed;
  * no source is configured, the scraper crashed, or validation failed.

A day is saved completely or not at all. A partial sample (only Menulux venues, or a missing university) would put a change of venues into the price series. The message still says how many prices were collected and why they were not saved, for example: `incomplete sources (menum: menu list unavailable: ...); 9 prices collected, not saved`.

A source stopping fails only the categories it serves: Menüm.co serves full- and limited-service restaurants, Menulux only full-service ones (`settings` in `restaurant_scraper/scraper.py`).

## Known limitations

* The sample consists of businesses that publish a QR menu on these two platforms. It is not a statistically designed sample of Turkish restaurants.
* The service setting is inferred from business names. A sit-down burger restaurant counts as limited service.
* Only five Menulux menus are reviewed. Adding more means adding their public `https://<name>.qr.menulux.com/` addresses to `CURATED_URLS` in `restaurant_scraper/sources/menulux.py`. If one is a limited-service venue, also add `LIMITED_SERVICE` to `MenuluxSource.settings` in `restaurant_scraper/scraper.py`.

## Accommodation (CPI class 112)

The accommodation scraper (`accommodation_scraper/`) reads each category's `adapter.py`:
* `KIND = "hotel"`: a list of cities.
* `KIND = "dormitory"`: a list of official fee pages.

It uses the same access policy as the restaurant scraper: one transparent User-Agent and 5 seconds between requests. A refusal stops that site only.

## Hotel accommodation fee (1120101)

**Source:** [Enuygun](https://www.enuygun.com/otel/), a Turkish travel site.
* Enuygun's search page sends the stay to `/otel/search-core/search` and shows the JSON answer. The scraper sends the same anonymous request, with no login, token or cookie. robots.txt allows this path.
* Other Turkish sites were checked and not used:
  * **Etstur:** robots.txt forbids dated searches. Odamax now redirects to Etstur.
  * **Tatilbudur, Obilet:** robots.txt forbids their hotel pages.
  * **Tatilsepeti:** robots.txt forbids its search links.
  * **Coral:** access-check page.
  * **Gezinomi:** prices only through an internal server call that changes with each deployment.
  * **Otelz:** robots.txt forbids its search pages and API.
  * **Jolly:** robots.txt forbids its hotel search (`/Hotel/Search`).

**The stay priced** (`accommodation_scraper/config.py`): 2 adults and no children, 1 night, checking in 30 days after the run date. The run of 16 October 2026 prices the night of 15 November 2026. The check-in weekday therefore moves with the run date.

**Cities** (`adapter.py`): İstanbul, Ankara, İzmir, Antalya, Bursa, Muğla, Trabzon, Gaziantep, Nevşehir and Konya. Each is one of Enuygun's province-level regions, given by its region ID.

**Hotels per city:** 50, in Enuygun's relevance order (sales, popularity and reviews), so repeated runs mostly revisit the same well-known hotels. Sorting by price would favour the cheapest pensions.

**Price:** Enuygun's search shows each hotel's cheapest offer for the room requested. That offer is used if it passes all of these checks:
* a private room: not shared, dormitory or bunk bed
* exactly 2 adults
* bookable, and not a members-only price
* priced in TRY
* in a hotel, motel, pension or apart-hotel in Turkey: not a hostel, campsite, villa or bungalow

The price is the total for the stay, taxes included ("vergiler dahil"), divided by the number of nights. Board ("Sadece Oda", "Kahvaltı Dahil", sometimes half board or all inclusive) and cancellation terms differ between hotels, so both are written into `product_name`:

`Hilton Istanbul Kozyatagi | İstanbul | Standart İki Ayrı Yataklı Şehir Manzarası Oda | Sadece Oda, refundable | check-in 2026-11-15, 1 night, 2 adults | enuygun.com/otel/detay/hilton-istanbul-kozyatagi-427869/`

On 16 October 2026: 495 hotels priced, with city medians between 2,900 and 4,600 TL a night. One hotel was left out because its cheapest offer was a shared room.

## Dormitory fees (1120301 private, 1120398 public)

**Sources:** fee tables published on the universities' own websites, listed in each category's `adapter.py`:

| Category | Universities | Fee as published |
| --- | --- | --- |
| Public | İstanbul Teknik Üniversitesi | per month |
| Public | Ankara Üniversitesi | per month |
| Private | Bilkent Üniversitesi | per semester |
| Private | Özyeğin Üniversitesi | per academic year (fall and spring) |
| Private | Başkent Üniversitesi | per academic year |
| Private | İstanbul Beykent Üniversitesi | per month, over a 10-month stay |

**Private** means dormitories of foundation (non-state) universities. Başkent's page itself calls its dormitory a private student dormitory ("özel öğrenci yurdu"). Private dormitory businesses were not used: the listing sites checked (yurtlarfiyatlar.com, yurtkampus.com, kampusum.co) give prices only on request.

**KYK (GSB) dormitories are not included.** The ministry announced the 2026–2027 fees in the news (1,000–1,590 TL a month by dormitory type), but no official page lists the tariff. Add it to the public adapter as a source once one exists.

**Price:** TRY per person per month.
* A fee published for a longer period is divided by the months it covers: a semester counts as 4.5 months and an academic year as 9. The divisor is fixed, so it does not affect price changes between runs.
* A fee given for a whole room with a per-person breakdown, such as "13.680 TL (4.560+4.560+4.560)", uses the breakdown.
* Deposits, guest rooms and daily or summer rates are left out.

`product_name` keeps the published fee and the conversion:

`Bilkent Üniversitesi | Merkez Kampüs Yurtları | Çift Kişilik Odalar 2K Karyolalı, standart | 102.800 TL per semester ÷ 4.5 months, per person | 2026-2027 | yurtlar.bilkent.edu.tr/tr/ucretler`

**Outdated tables:** each page must name the academic year in progress or the next one. A page still showing an earlier year is not used, because its fees would understate the current price. The run reports it in the category's message, but the category is still saved from the other universities: this is a standing rule until the university updates its page, not a failed read.

**Failed pages:** if any university's page cannot be read or has no fee table, the category fails and nothing is saved for that run (see *Result statuses*).

**Changing a source:** a source names the fee column, the dormitory-name column (or a fixed name) and the columns to leave out of the room description (`accommodation_scraper/dormitories.py`). When a university changes its page layout, its source stops returning fees and the run reports "no fee table found". Trimmed copies of each table are kept in `tests/fixtures/dormitories/` for the tests.

## Accommodation limitations

* Hotels are a sample of what Enuygun lists, ranked by Enuygun, for one night a month ahead. Seasonal and weekday patterns of that night affect the level.
* Each hotel's cheapest offer can switch between room types or board from run to run. `product_name` records which one was priced.
* Dormitory fees change about once a year. Only six universities are covered, and KYK is missing until its tariff is published.
