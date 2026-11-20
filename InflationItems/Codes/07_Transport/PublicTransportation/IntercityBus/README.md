# Metro intercity bus quotes

Run `python metro_bus_scraper.py --source metro --output-root <category07-Datas> --evidence-root <private-run-evidence>`. The output-root argument is the category07 Datas root, not this source folder. The CSV destination is `PublicTransportation/IntercityBus/MetroTurizm/metro_bus_YYYY-MM-DD.csv`, COICOP **0732104**.

Keep `quote_config.json` beside this entry point. It delegates to the shared implementation in `../../Services/additional_services_scraper.py`; include that module when deploying. Dependencies: `requests`, `beautifulsoup4` (shared dependency list: `../../Services/requirements.txt`). Moving the entry point does not change the cohort, parser, price calculation or validation.

Metro's fixed cohort is recorded in `quote_config.json`: tomorrow, one adult, first available departure from 12:00 to before 18:00, at most five seat-map checks per route. The price is the cheapest selectable regular seat on that departure. The real journey date, departure time, bus class and trip number are included in `product_name`; the filename always uses today's **observation** date. The booking page also appends early-morning trips from the following day; these are explicitly rejected. No seat is selected, held or purchased. Seat restrictions, supply and fare can change before checkout. Because the chosen service can differ by day, compare like-for-like route/time/class conditions when constructing an index.

The published observations come from the official [Metro Turizm booking search](https://online.metroturizm.com.tr/BuyTicket.aspx) and a read-only available-seat map. Neither the search nor the map selects or reserves a seat. Complete response HTML, hashes, journey identities and available-seat counts are retained in the external evidence directory.

A run crossing Istanbul midnight or producing different contents for an existing same-day CSV is rejected. Identical repeats are idempotent. Both configured routes must have a validated available departure; missing data is not replaced with a previous date or another route.

Offline semantic checks: `python ../../Services/test_additional_services.py`.
