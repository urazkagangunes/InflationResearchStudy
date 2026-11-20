# Additional transport services

Run `python additional_services_scraper.py --output-root <category07-Datas> --evidence-root <private-run-evidence>`.
Use `--source ikea`, `--source etas` or `--source metro` to isolate a provider. Dependencies: `requests`, `beautifulsoup4`. Keep `quote_config.json` beside the script.

Each successful provider writes its own four-column UTF-8 CSV with the **observation date in Europe/Istanbul**. Dates are never relabelled and a failed fetch/parser writes no CSV. Response HTML, hashes, timestamps and calculation details go to the separate evidence directory.

| Source | COICOP | Destination | Observation definition |
|---|---|---|---|
| [IKEA](https://www.ikea.com.tr/nakliye-hizmeti) | 0749201 | GoodsDelivery/IKEA | Delivery charge for a fixed 10,000 TRY basket of eligible ordinary furniture, calculated from the freshly retrieved published percentage/minimum tariff; six store/pickup-point and distance conditions. |
| [ETAŞ Nakliyat](https://www.etasnakliyat.com/nakliyat-fiyatlari/) | 0749101 | Moving/EtasNakliyat | Three published Istanbul apartment packages (1+1, 2+1, 3+1), including collection/dismantling/assembly/moving, as described by the provider. |
| [Metro Turizm](https://online.metroturizm.com.tr/BuyTicket.aspx) | 0732104 | IntercityBus/MetroTurizm | Live **next-day** one-adult one-way searches: İstanbul Bayrampaşa to Ankara and İzmir. Verify a selectable empty seat before recording its price. |

IKEA and ETAŞ observations are **published provider tariffs**, not completed purchases or binding fresh estimates. IKEA's special sofa fees, glass/fragile packaging and clearance items are excluded. ETAŞ's calculator estimates, price ranges, district table, external lifts and conditional contact discount are excluded. ETAŞ does not state VAT, a full quote specification or a dated update for these three packages; its adjacent district table displays a separate date. Retain these distinctions when analysing the series.

Metro's fixed cohort is recorded in `quote_config.json`: tomorrow, one adult, first available departure from 12:00 to before 18:00, at most five seat-map checks per route. The price is the cheapest selectable regular seat on that departure. The real journey date, departure time, bus class and trip number are included in `product_name`; the filename always uses today's **observation** date. The booking page also appends early-morning trips from the following day; these are explicitly rejected. No seat is selected, held or purchased. Seat restrictions, supply and fare can change before checkout. Because the chosen service can differ by day, compare like-for-like route/time/class conditions when constructing an index.

The collector rejects a run that crosses Istanbul midnight, and refuses to overwrite a different existing same-day file. Identical reruns are idempotent. Evidence folders should be unique per run if retaining every run's provenance is required.

No price is embedded in the program. The 10,000 TRY basket is a fixed measurement condition, and delivery is `max(basket * published_percentage / 100, published_minimum)`. Unexpected table/rule counts, ambiguous packages, non-positive prices and empty results fail the source. No CAPTCHA bypass, cached fare substitution or historical data copying is used.

## Live flight quotes

Run `python flight_quotes.py --source domestic international --output-root <category07-Datas> --evidence-root <private-run-evidence>`. Dependencies: `beautifulsoup4`, `playwright` and its Chromium installation (`python -m playwright install chromium`). Keep `flight_quote_config.json` beside the script.

| Series | COICOP | Destination | Fixed search conditions |
|---|---|---|---|
| Enuygun domestic | 0733101 | Flights/EnuygunDomestic | İstanbul (IST or SAW) to Ankara (ESB) and İzmir (ADB); next-day departure, one adult, one-way, direct, economy, TRY. |
| Enuygun international | 0733201 | Flights/EnuygunInternational | İstanbul (IST or SAW) to Berlin (BER); same next-day one-adult one-way direct economy conditions. |

These sources open ordinary public dated search pages in a fresh, unmodified headless Chromium context. Only fares from a newly observed uncached search response are eligible. Individual cached fares, business cabins and fares requiring an unperformed extended search are **excluded**, with identifiers/reasons recorded in evidence. This is a qualifying set of live offers, not a claim that every airline or fare is covered. The display filter may return a cached view of that same new search; the collector uses the original uncached response and requires its exact price to agree with the displayed card. Every retained selection button must be visible and enabled. The visible search header must show one passenger, economy and one-way. No flight is selected, held or booked.

Each product name retains the actual departure date/time, flight number, airports, booking class and included baggage. `price` is the exact TRY total shown by that search for one adult (not the rounded display text, a calendar estimate or a promotional landing-page minimum). Optional extras are not added and final checkout conditions are not verified. The source often reports `available_seats=0` on enabled selectable offers; this is retained as raw evidence but is not interpreted as a precise inventory count. Compare consistent route, airline, time, class and baggage when building an index.

The source-generated result timestamp must be within 30 minutes of the run, the journey must be tomorrow, and cached/alternative-date whole results are rejected. Both configured domestic routes must succeed before the domestic CSV is written. Empty results, incomplete reported direct-flight counts, wrong currency, mismatched prices or an unselectable retained fare fail that source. All raw search responses, rendered HTML, source timestamps and excluded fares remain in the external evidence directory.

Offline semantic checks: `python test_additional_services.py` (does not contact providers or create research CSVs).

## Fixed vehicle-rental prequote

Run `python rental_quotes.py --source enuygun_windycar --output-root <category07-Datas> --evidence-root <private-run-evidence>`. Dependencies: `requests`, `beautifulsoup4`, `playwright` and Chromium (`python -m playwright install chromium`). The output is `VehicleRental/EnuygunWindyCar/enuygun_windycar_YYYY-MM-DD.csv`, COICOP **0724401**.

The fixed basket is **WindyCar, İstanbul Yenikapı, office reference 535**, collecting and returning at that same office. The vehicle is **Hyundai i20 or similar, economy, gasoline, automatic**. For observation day D, pickup is D+1 at 10:00 and return is D+2 at 10:00: one day, a 30-year-old driver, no extra driver or selected optional services. The model is a rental class example, not a guaranteed delivered model. Current mileage, minimum licence age and deposit conditions are fetched and included in the product name/evidence.

The scraper opens the ordinary public search and quote-detail pages, then stops **before driver information, payment, booking or vehicle allocation**. The CSV price is the platform's displayed **prequote total**. Its search/detail totals, one-day/daily totals, price breakdown and charge-now plus office-payment components must agree. The separate security deposit is checked and recorded but **excluded** from the rental price. Fuel consumption, tolls and optional extras are not added.

VAT is **not itemised or explicitly confirmed** by this quote. The product name states that the VAT breakdown is unavailable; evidence records `vat_verified=false` and `final_payment_quote=false`. This is not an invoice or guaranteed final checkout price. Provider eligibility and credit checks still apply, and the offer can change before booking. Any provider-internal cache flag is preserved as evidence, rather than treated as proof of a newly retrieved supplier rate.

The search must echo the configured location, pickup/return dates and driver age, use TRY, and carry a same-day request timestamp within 15 minutes. The office reference/address, delivery method, one-day duration, vehicle class/fuel/transmission, unchanged search/detail offer ID and reconciled price are validated. Conditional campaigns, selected extras, missing conditions, changed quote totals or incomplete pagination fail the source. Istanbul midnight rollover and conflicting same-day output are rejected. Raw responses, rendered details, conditions, hashes and the receipt are stored outside the repository under the evidence root.
