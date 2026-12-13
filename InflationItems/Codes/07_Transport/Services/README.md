# Transport services

Run `python additional_services_scraper.py --output-root <category07-Datas> --evidence-root <private-run-evidence>`.
Use `--source ikea` or `--source etas` to isolate a provider. Dependencies: `requests`, `beautifulsoup4`. Public passenger transport entry points are in the sibling `PublicTransportation/Flights` and `PublicTransportation/IntercityBus` directories.

Each successful provider writes its own four-column UTF-8 CSV with the **observation date in Europe/Istanbul**. Dates are never relabelled and a failed fetch/parser writes no CSV. Response HTML, hashes, timestamps and calculation details go to the separate evidence directory.

| Source | COICOP | Destination | Observation definition |
|---|---|---|---|
| [IKEA](https://www.ikea.com.tr/nakliye-hizmeti) | 0749201 | Services/IKEA | Delivery charge for a fixed 10,000 TRY basket of eligible ordinary furniture, calculated from the freshly retrieved published percentage/minimum tariff; six store/pickup-point and distance conditions. |
| [ETAŞ Nakliyat](https://www.etasnakliyat.com/nakliyat-fiyatlari/) | 0749101 | Services/EtasNakliyat | Three published Istanbul apartment packages (1+1, 2+1, 3+1), including collection/dismantling/assembly/moving, as described by the provider. |

IKEA and ETAŞ observations are **published provider tariffs**, not completed purchases or binding fresh estimates. IKEA's special sofa fees, glass/fragile packaging and clearance items are excluded. ETAŞ's calculator estimates, price ranges, district table, external lifts and conditional contact discount are excluded. ETAŞ does not state VAT, a full quote specification or a dated update for these three packages; its adjacent district table displays a separate date. Retain these distinctions when analysing the series.

The collector rejects a run that crosses Istanbul midnight, and refuses to overwrite a different existing same-day file. Identical reruns are idempotent. Evidence folders should be unique per run if retaining every run's provenance is required.

No price is embedded in the program. The 10,000 TRY basket is a fixed measurement condition, and delivery is `max(basket * published_percentage / 100, published_minimum)`. Unexpected table/rule counts, ambiguous packages, non-positive prices and empty results fail the source. No CAPTCHA bypass, cached fare substitution or historical data copying is used.

## Vehicle-rental prequotes at a fixed office

Run `python rental_quotes.py --source enuygun_windycar --output-root <category07-Datas> --evidence-root <private-run-evidence>`. Dependencies: `requests`, `beautifulsoup4`, `playwright` and Chromium (`python -m playwright install chromium`). The output is `Services/EnuygunWindyCar/enuygun_windycar_YYYY-MM-DD.csv`, COICOP **0724401**.

The sample uses **WindyCar, İstanbul Yenikapı, office reference 535** for both pickup and return. For observation day D, pickup is D+1 at 10:00 and return is D+2 at 10:00, with a 30-year-old driver and no extra driver or optional services. The car names are examples. The provider may supply a similar model.

Since 2026-12-12 the collector discovers all available vehicles returned by the WindyCar filter. It scrolls until the number of results matches the reported inventory, using the site’s page size. Each page is saved for replay. The three economy gasoline automatics tracked since 2026-12-09 (Hyundai i20, Hyundai i10 and Renault Clio) retain their original identities. Additional models, classes, fuels and transmissions are separate observations. Mileage allowance, minimum licence age and deposit are also part of the product name. Match the same product across days. A different vehicle does not fill a missing model's time series.

The scraper opens the ordinary public search and quote-detail pages, then stops **before driver information, payment, booking or vehicle allocation**. The CSV price is the platform's displayed **prequote total**. Its search/detail totals, one-day/daily totals, price breakdown and charge-now plus office-payment components must agree. The separate security deposit is checked and recorded but **excluded** from the rental price. Fuel consumption, tolls and optional extras are not added.

VAT is **not itemised or explicitly confirmed** by this quote. The product name states that the VAT breakdown is unavailable; evidence records `vat_verified=false` and `final_payment_quote=false`. This is not an invoice or guaranteed final checkout price. Provider eligibility and credit checks still apply, and the offer can change before booking. Any provider-internal cache flag is preserved as evidence, rather than treated as proof of a newly retrieved supplier rate.

The collector locates the same product in each fresh public search even if the order changes. After initial discovery each lookup scrolls only as far as its target. The detail must refer to the exact offer and to the first or matching page of that search. It retries an initial search timeout once. Each result must echo the location, dates and driver age, use TRY and have a same-day timestamp within 15 minutes. A valid observation requires matching office, delivery, vehicle, offer ID, terms and displayed totals. Duplicate identities, conditional campaigns, selected extras, separate office payments and unconfirmed prices are excluded.

A **partial** receipt (exit 1) preserves verified rows if any core model is missing, an offer fails verification or a later page is unavailable, inconsistent or out of order. Check `missing_core_models`, `rejected_candidates`, `failures` and the catalog counts (`catalog_pages`, `catalog_seen`, `catalog_total`) separately. If no price is verified, the date changes in Istanbul or an existing same-day file conflicts, the collector refuses to write. Raw responses, rendered details, conditions, hashes and receipts remain outside the repository.

Offline semantic checks: `python test_additional_services.py` and `python -m unittest discover -s tests`. The former also checks the shared Metro parser and moved flight module; the latter checks rental conditions. Neither contacts providers or creates research CSVs.
