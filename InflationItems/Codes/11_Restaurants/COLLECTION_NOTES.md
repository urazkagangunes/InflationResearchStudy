# Collection notes

These notes record the choices that the project README (`README(3).md`) leaves open. The data feeds an inflation calculation for Turkey, so every source is Turkish, every price is in Turkish lira (TL), and every business is in Türkiye.

The earlier category-based project (one folder per CPI category, Menüm.co and Menulux QR menus, Enuygun's ten-city hotel sample) is kept unchanged in `Archive/` with all its data. It is not run any more.

## Running

```powershell
python Codes/run_all.py                          # full run, about 10 minutes
python Codes/run_all.py --quick                  # reads only 6 Domino's product pages
python Codes/run_all.py --only "Domino's" Enuygun   # providers whose path contains one of these
python Codes/run_all.py --audit audit.csv        # also list every item read and what happened to it
python Codes/run_all.py --data-root C:\temp\test # test run that leaves Datas untouched
```

The exit code is 0 only when no provider failed.

Tests (no network): `python -m unittest discover -s tests -t .` from inside `Codes`.

## Layout

| Codes/ | Datas/ |
| --- | --- |
| `Restaurants/<restaurant>/scraper.py` | `Restaurants/<restaurant>/<restaurant>_<yyyy-mm-dd>.csv` |
| `Canteens/<campus provider>/scraper.py` | `Canteens/<campus provider>/<campus provider>_<yyyy-mm-dd>.csv` |
| `Accommodations/Hotels/<booking site>/<city>/scraper.py` | `Accommodations/Hotels/<booking site>/<city>/<city>_<yyyy-mm-dd>.csv` |
| `Accommodations/Dormitories/<dormitory>/scraper.py` | `Accommodations/Dormitories/<dormitory>/<dormitory>_<yyyy-mm-dd>.csv` |

Shared code is in `Codes/scraper_common/`:
* `classification.py`: codes and item rules
* `yemeksepeti.py`, `dominos.py`, `hotels.py` with `enuygun.py`, `dormitories.py`: the sources
* `output.py`: CSV writing and validation
* `providers.py`: provider discovery

Each `scraper.py` defines `collect(context)` and names its source. The folder name is the provider name. Windows-invalid characters would become `_`, but none of the current names has one. The run date is taken once, in Europe/Istanbul time, at the start of the run.

## Result statuses

* **success:** at least one price, and the source was read completely.
* **empty:** the source was read completely and nothing matched. A header-only CSV is saved. Examples: a hotel not offered for the stay date, a university fee table for an earlier academic year.
* **failed:** the result is unknown. No file is written, and an existing file for the same date is kept. This happens when a page or search fails, a site refuses access, the menu is incomplete, the scraper crashes, or validation fails.

Validation checks that every row has `category_number` 11 and a `sub_category_number` that exists in `CPI_category_11.csv` and fits the provider:
* restaurants: a code of class 111, but not the deferred canteen codes, except a provider's approved `EXTRA_CODES` (only Simit Sarayı: 1112113)
* dedicated university canteens/cafeterias: only toast 1112108, simit 1112113 and tea 1112120
* hotels: 1120101
* dormitories: 1120301 or 1120398

It also checks that every price is a positive number and that no two rows share a `product_name`.

**Access policy (unchanged):**
* One transparent User-Agent and at least 5 seconds between requests.
* No proxies, identity rotation or CAPTCHA solving, and no calls to internal JavaScript services found by reading a site's code.
* HTTP 403/429 or an access-check page stops that host for the rest of the run, for every provider that uses it.

## Campus canteens and published restaurant menus (20 November 2026)

Three dedicated providers fill the service-specific gaps using official public HTML, with no new dependencies:

| Provider | Source and scope | Classification |
| --- | --- | --- |
| `AkdenizUniversitesi` | [Akdeniz University canteen price list](https://sosyaltesis.akdeniz.edu.tr/tr/fiyat_listesi-16159); toast variants and plain tea only | 1112108, 1112120 |
| `BingolUniversitesi` | [Bingöl SKS campus Börek ve Pide outlet](https://sks.bingol.edu.tr/birimlerimize-bagli-tesisler-kantin-ve-kafeterya-fiyat-listeleri/kampus-borek-ve-pide-fiyat-listesi/); the separate plain Simit row only, not the combined Poğaça–Simit label on another page | 1112113 |
| `Publin` | [Publin's own restaurant menu](https://publin.com.tr/publin-menu/); the Biralar section, with explicit serving sizes; non-alcoholic beers excluded | 1111156 |

These are **published menu/tariff observations**, not transaction/checkout prices. The CSV date is the collection date. Akdeniz's page displayed a last-update date of 7 September 2026 when checked on 20 November 2026; the scraper reads that date dynamically and reports it in the log/audit. Publin and Bingöl do not publish an effective/update date, so its absence is explicitly logged, not inferred from collection time. The sources did not state an expiry date. A published value can remain unchanged across daily observations; this alone does not prove that an establishment charged the same amount in person.

`python Codes/run_all.py --only Publin AkdenizUniversitesi BingolUniversitesi --data-root <isolated-output> --audit <audit.csv>` uses the normal runner. Each provider makes one GET through the shared polite client. Missing/ambiguous prices, changed table/section structure, future Akdeniz update dates or missing required items fail without creating a result CSV. There is no saved-price fallback. Source URLs and available update dates are included in the audit's `published` field.

These campus providers have their own three-code allowlist. General restaurant classification still excludes 1112; the pre-existing Simit Sarayı exception is unchanged. `scraper_common/published_menus.py` contains the source parsers; `tests/test_published_menus.py` exercises source-setting boundaries, adjacent table columns, malformed/ambiguous prices, missing serving sizes and preservation of existing files on failure.

## Restaurants

The README's ten suggested chains. **Simit Sarayı** is collected as a normal restaurant (decided 28 October 2026). Canteen codes stay deferred, with one approved exception: Simit Sarayı's plain simit (an item named exactly "Simit") gets Simit (canteens) 1112113, the README's default for the chain. This is set by `EXTRA_CODES` and `NAME_CODES` in its `scraper.py`, and validation accepts 1112113 for this provider only. Filled, sweet and packaged simits are not plain simit and are left out. Its sandwiches (including simit sandwiches), cakes and drinks get their own codes.

| Restaurant | Source | Why this source |
| --- | --- | --- |
| Domino's | dominos.com.tr product pages | The site publishes prices (schema.org `Offer` and the page's product data) |
| McDonald's | Yemeksepeti branch q65k (İstanbul, Acıbadem) | The site shows no prices, and robots.txt of siparis.mcdonalds.com.tr forbids crawling |
| Burger King | Yemeksepeti branch r1m8 (İstanbul, Şişli) | burgerking.com.tr lists products without prices |
| Komagene | Yemeksepeti branch sh4q (İstanbul, Maltepe) | komagene.com.tr loads prices from an internal service through JavaScript |
| Oses Çiğ Köfte | Yemeksepeti branch rb37 (İstanbul, Gaziosmanpaşa) | oses.com.tr lists products without prices |
| Köfteci Yusuf | Yemeksepeti branch u1kt (İstanbul, Sefaköy) | kofteciyusuf.com shows a Cloudflare access check |
| Tavuk Dünyası | Yemeksepeti branch t4ng (İstanbul, Kurtköy) | Its ordering site loads the menu through JavaScript |
| Starbucks | Yemeksepeti branch e9hs (İstanbul, Esentepe) | starbucks.com.tr lists its menu without prices |
| Simit Sarayı | Yemeksepeti branch has6 (İstanbul, Fatih) | simitsarayi.com lists products without prices |
| Little Caesars | Yemeksepeti branch jcjd (İstanbul, Kağıthane) | littlecaesars.com.tr redirects every page to /maintenance. Replaces **Pizza Hut** (28 October 2026), which has had no restaurants in Türkiye since Yum! Brands ended the franchise in early 2025; Pizza Hut's folders were removed from Codes/ and Datas/ (it never had data). |

**Yemeksepeti:**
* A public branch page (`/restaurant/<code>/<slug>`, allowed by robots.txt) contains the whole menu as the data the page renders from. One page is read per chain per run.
* Prices are the branch's regular delivery menu prices, VAT included. Platform vouchers are not applied.
* Sometimes the page arrives without its data, for the browser to load later (seen once on 28 October 2026). It is then asked for again, up to 3 times, 30 seconds apart, before the provider fails.
* Chains price branches differently, so each chain always uses the same branch. If a branch disappears, the provider fails with "shows no restaurant" or "no longer active". Choose another branch, change `URL` in its `scraper.py`, and note the change here, because it is a break in that series.
* Getir Yemek's robots.txt forbids `/restaurant/`. Trendyol Go only lists restaurants after an address is chosen. Both were therefore not used.

**Domino's:** every pizza in `sitemap-pizzalar.xml`, plus the products from `sitemap-yanurunler.xml` whose names classify (drinks, ayran, coffee, desserts).
* The price is used only when the schema.org `Offer` and the page's product data agree.
* It is the default configuration (pizzas: the size the site preselects, usually small, medium for pan pizzas; named in `product_name`) at the national price list (store code 44444, before an address is chosen).
* Larger sizes are shown only as surcharges and are not recorded.
* A product page that cannot be read fails the provider, so a partial menu is never saved.

### Classifying menu items

Each item gets the code of what it is, not the provider's default category (README):
* a McDonald's burger is 1111237
* its cola is 1111153, its milkshake 1111153, its sundae 1111144
* a Köfteci Yusuf soup is 1111130

The rules are in `scraper_common/classification.py`. They are the patterns of the earlier category adapters, without the old full-service/limited-service split.

### Product mapping policy and corrections (20 November 2026)

The project owner explicitly reaffirmed the **existing product-based mapping** on 20 November 2026. The basket labels retain their full-service/limited-service wording, but the project does not reassign a drink or dessert merely because a provider's default is a limited-service code. These delivery-menu observations do not independently establish table service at the branch. Simit Sarayı's existing plain-simit exception is also retained as a project mapping choice; it is not evidence that this ordinary branch is a university or school canteen. The separate Akdeniz and Bingöl providers supply actual campus-canteen observations.

Real product-type errors are corrected independently of that service-setting choice:

* Algida Magnum Sandwich and Algida Max Classics Kakao are ice cream, so they are desserts (1111144), not a sandwich meal or hot cocoa. Their collection audit reason is `matched_named_ice_cream`.
* Explicitly uncooked/unbaked or cooking-at-home products, including `Mantı (Pişirilmemiş)`, are outside the served-meal sample (`raw_food`). This does not exclude ready-to-eat çiğ köfte.
* Donation and test catalogue entries, including `testbağışpizzası`, are outside regular consumption observations (`non_consumption`). Both exclusions are retained in the normal per-item audit and summary counts; no made-up zero category is emitted.

`repair_classification.py` is a bounded, idempotent historical repair helper. It only recognises the four reviewed product names and their source/brand context, not every historical row through today's general classifier. By default it writes a dry-run JSON receipt. `--apply` also requires an external backup directory and a new receipt path. It retains full original CSV backups before mutation and records every changed/excluded original row, unchanged price, source filename, observation date and reason in the receipt. Retained names, prices and row order are preserved; untouched files keep their original bytes. UTF-8 BOM and line-ending style are retained when rewriting affected files. `Archive/` and filenames without an ISO date suffix are excluded.

```powershell
python Codes/repair_classification.py --data-root <path-to-Datas/11_Restaurants> --receipt <new-preview.json>
python Codes/repair_classification.py --data-root <path-to-Datas/11_Restaurants> --receipt <new-audit.json> --backup-root <external-backups> --apply
```

The versioned `classification_repairs_2026-11-20.json` records the applied historical correction; original excluded prices remain inspectable there instead of being silently discarded. The helper refuses to overwrite an existing receipt, including on an idempotent second pass.

1. **Product name:** exactly one code must match; two make the item ambiguous and it is left out.
2. **Menu section** (`SECTION_CODES` in each restaurant's `scraper.py`): for items whose names do not say what they are. Examples: "Whopper" under "Burgerler", "Kendini Beğenmiş Tavuk" under "Beyaz Etler" (hot meals), "McFlurry" under "Tatlılar".
3. **Section overrides** (`SECTION_OVERRIDES`): a section whose items all get one code, even when a name rule matches something else, or are all left out (code `None`). Little Caesars uses it so that every item under "Orta Boy Pizzalar" is a pizza ("Yanar Döner" is a pizza, not a kebab) and its "Ekstra Lezzetler" section (breads, fries, a döner snack) is left out. Set offers in such a section are still left out.

Left out:
* **set menus and combos:** "Menü", "Kombo", "Fırsat", "İkili", "2'li", "Happy Meal", or a section such as "Menüler" or "Fırsatlar". Yemeksepeti's own `isBundle` flag is not used, because it also marks single plates served with sides.
* add-ons, sauces and spices
* raw meat sold by weight
* coffee beans and capsules
* items with no target code: fries, nuggets, onion rings, salads, starters, toast

Run with `--audit` to see every item and its result, then adjust a pattern and add a test in `tests/test_restaurants.py`.

`product_name` is `<brand> | <product> | <menu section> | <source>`, for example `Burger King | Whopper® | Burgerler | yemeksepeti.com branch r1m8`. When one menu lists the same name at two prices, both are kept and numbered.

## Hotels (1120101)

**Changed 28 October 2026 at the professor's request.** Hotels are no longer a hand-picked list of properties. They are grouped by **booking site**, and each site's scrapers collect every hotel that site offers in a city: `Hotels/<booking site>/<city>/`. This replaces the README's `Hotels/<city>/<hotel>/` layout for hotels. The earlier 20 per-hotel scrapers and their data (including the Swissôtel and Ankara HiltonSA days carried over from the old archive) were moved unchanged to `Archive/Hotels by property (until 2026-10-28)/`.

**Booking sites.** The professor asked for two or three. Only **Enuygun** can be read under the access policy (checked 28 October 2026), so it is the only site for now:

| Site | Result |
| --- | --- |
| Enuygun | used: robots.txt allows `/otel/search-core/` |
| Booking.com | robots.txt allows search pages, but every request gets a JavaScript bot-check page (HTTP 202). Getting past it would break the access policy. |
| Etstur (Odamax redirects there) | robots.txt forbids dated searches (`*check_out=*`, `*?adult*`); its undated city pages show no hotel prices |
| Hotels.com, Agoda, Trip.com, Expedia, Kayak, Otelz, Jolly, Setur | robots.txt forbids their hotel search |
| Tatilbudur | HTTP 403 |
| Trivago | prices only through an internal JavaScript service |

A second site goes in `Codes/Accommodations/Hotels/<site>/<city>/scraper.py` next to Enuygun's, with the same cities and price basis.

**Cities (10):** İstanbul, İzmir, Antalya, Ankara, Trabzon (the README's five regions), plus Bursa, Konya, Gaziantep, Diyarbakır and Erzurum. Each is one of Enuygun's province regions, set in its `scraper.py`.

| City folder | Enuygun region id |
| --- | --- |
| Istanbul | 1531 |
| Izmir | 1557 |
| Antalya | 462 |
| Ankara | 374 |
| Trabzon | 3332 |
| Bursa | 6079 |
| Konya | 7981 |
| Gaziantep | 1324 |
| Diyarbakir | 959 |
| Erzurum | 1090 |

**Which hotels** (`scraper_common/hotels.py`):
* The city's list is read in Enuygun's relevance order (sales, popularity, reviews), 100 hotels a page, until a page comes back short, which means the whole list was read.
* At most 5 pages, so 500 hotels a city. On 28 October 2026 İstanbul, İzmir and Antalya reached the cap (they list thousands of properties). The other seven cities were read to the end. The run message says "whole list" or "first 500 by relevance".
* A hotel that appears twice, because the ranking shifted between pages, is priced once.
* Hotels, motels, pensions and apart-hotels count. Hostels, campsites, villas and bungalows do not (`PROPERTY_EXCLUDE`, `NAME_EXCLUDE`).
* A city is saved completely or not at all: if any page fails, the city **fails** and no file is written.

**Price basis (the same for every city):**
* 2 adults, no children, 1 night
* check-in 30 days after the run date
* a private room (shared or dormitory rooms are excluded)
* bookable and not a members-only price
* total with taxes included as Enuygun displays it, in TRY

**Rows:** one per hotel, its cheapest acceptable offer. Room, board and cancellation terms differ between hotels and runs, so `product_name` records them. Example:

`Grand Mercure Ankara | Ankara | Standard Room With 1 Double Bed, City View | Sadece Oda, non-refundable | check-in 2026-11-27, 1 night, 2 adults | enuygun.com/otel/detay/grand-mercure-ankara-420486/ | taxes included`

The check-in date is in `product_name`, so names change every day. To compare runs, match on the Enuygun address (it holds the hotel id).

On 28 October 2026: 2,195 hotels priced. City medians were between 3,319 TL (Trabzon) and 5,829 TL (Diyarbakır) a night.

## Dormitories (1120301 private, 1120398 public)

One provider per university, from the fee tables on their own websites (unchanged from the earlier project):
* **Public (state):** İstanbul Teknik Üniversitesi, Ankara Üniversitesi
* **Private (foundation):** Bilkent, İstanbul Beykent, Özyeğin and Başkent Üniversitesi

**Price:** TRY per person per month.
* A semester counts as 4.5 months and an academic year as 9.
* A whole-room price with a per-person breakdown uses the breakdown.
* Deposits, guest rooms and daily or summer rates are left out.

A fee table for an earlier academic year is not used: the provider is reported as **empty** until the university updates its page. KYK is still missing, because no official page publishes its tariff.

## Known limitations

* Each Yemeksepeti chain is one Istanbul branch. Chain prices differ between branches and cities.
* Domino's is the national web price for the preselected size, so other sizes are not covered.
* Hotels are one night a month ahead. The weekday of that night moves with the run date.
* Hotels come from one booking site (Enuygun). İstanbul, İzmir and Antalya are capped at their first 500 hotels by relevance, and the set can shift a little between runs as the ranking changes.

## Data carried over from the archive (28 October 2026)

Rows from `Archive/Data` that match a current provider and the same price basis were copied into `Datas/`. The archive itself is unchanged.
* **Dormitories, 17–27 October:** all six universities, split by university from the old public/private files. The fee basis and `product_name` are identical.
* **Hotels:** only two of the five hotels were in the old 50-hotels-per-city sample (these files are now in `Archive/Hotels by property (until 2026-10-28)/`, see Hotels):
  * Swissôtel Büyük Efes: 10 days, 17–27 October
  * Ankara HiltonSA: 5 days (18, 23, 24, 26, 27 October)
  The basis is the same (Enuygun, 2 adults, 1 night, check-in run date + 30, cheapest offer). The hotel name was changed to the official one and "taxes included" was added, as the current scraper writes it.
* **Not carried over:** the restaurant data. It comes from about 200 small QR-menu venues on Menüm.co and Menulux, not the chains collected now. The one chain among them, an "OSES ÇİĞKÖFTE" Menüm.co menu, is a different branch and source from the Yemeksepeti branch used now.

Files dated 28 October come from the new scrapers; the archived files of that day were not used.
