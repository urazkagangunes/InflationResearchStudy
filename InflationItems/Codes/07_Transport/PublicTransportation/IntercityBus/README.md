# Metro intercity bus quotes

Run `python metro_bus_scraper.py --source metro --output-root <category07-Datas> --evidence-root <private-run-evidence>`. The output-root argument is the category07 Datas root, not this source folder. The CSV destination is `PublicTransportation/IntercityBus/MetroTurizm/metro_bus_YYYY-MM-DD.csv`, COICOP **0732104**.

Keep `quote_config.json` beside this entry point. It delegates to the shared implementation in `../../Services/additional_services_scraper.py`; include that module when deploying. Dependencies: `requests`, `beautifulsoup4` (shared dependency list: `../../Services/requirements.txt`). Moving the entry point does not change the cohort, parser, price calculation or validation.

Metro's fixed cohort is recorded in `quote_config.json`: tomorrow, one adult, İstanbul Bayrampaşa to Ankara and İzmir. Since 2026-12-09 the collector checks **all departures from 00:00 to before 24:00**, chronologically up to **30 seat maps per route**. Each available departure is a separate observation, priced at its cheapest selectable regular seat. Previously only the first available 12:00–18:00 departure was retained; those product identities are unchanged. The expanded sample may have more rows without implying a price change.

The product name retains the +1-day lead time, departure clock time, bus class and trip number. Actual dates remain in evidence; the filename is today's **observation** date. Following-day overflow trips and alternate stops are rejected. Duplicate trip identities are not weighted twice; conflicting duplicates fail. No seat is selected, held or purchased. Compare matching route/time/class conditions when constructing an index.

The published observations come from the official [Metro Turizm booking search](https://online.metroturizm.com.tr/BuyTicket.aspx) and a read-only available-seat map. Neither the search nor the map selects or reserves a seat. Complete response HTML, hashes, journey identities and available-seat counts are retained in the external evidence directory.

A run crossing Istanbul midnight or producing different contents for an existing same-day CSV is rejected. Identical repeats are idempotent. Both routes must have a validated available departure. Evidence records candidate, checked and published counts per route. Reaching the 30-map budget reports a partial result; it never claims full coverage. Missing data is not replaced with a previous date or another route.

Offline semantic checks: `python ../../Services/test_additional_services.py`.
