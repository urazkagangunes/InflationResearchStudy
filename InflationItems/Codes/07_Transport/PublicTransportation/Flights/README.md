# Live flight quotes

Run `python flight_quotes.py --source domestic international --output-root <category07-Datas> --evidence-root <private-run-evidence>`. Dependencies: `beautifulsoup4`, `playwright` and its Chromium installation (`python -m playwright install chromium`). Keep `flight_quote_config.json` beside the script.

| Series | COICOP | Destination | Fixed search conditions |
|---|---|---|---|
| Enuygun domestic | 0733101 | PublicTransportation/Flights/EnuygunDomestic | İstanbul (IST or SAW) to Ankara (ESB) and İzmir (ADB); next-day departure, one adult, one-way, direct, economy, TRY. |
| Enuygun international | 0733201 | PublicTransportation/Flights/EnuygunInternational | İstanbul (IST or SAW) to Berlin (BER); same next-day one-adult one-way direct economy conditions. |

These sources open ordinary public dated search pages in a fresh, unmodified headless Chromium context. Only fares from a newly observed uncached search response are eligible. Individual cached fares, business cabins and fares requiring an unperformed extended search are **excluded**, with identifiers/reasons recorded in evidence. This is a qualifying set of live offers, not a claim that every airline or fare is covered. The display filter may return a cached view of that same new search; the collector uses the original uncached response and requires its exact price to agree with the displayed card. Every retained selection button must be visible and enabled. The visible search header must show one passenger, economy and one-way. No flight is selected, held or booked.

Each product name retains the actual departure date/time, flight number, airports, booking class and included baggage. `price` is the exact TRY total shown by that search for one adult (not the rounded display text, a calendar estimate or a promotional landing-page minimum). Optional extras are not added and final checkout conditions are not verified. The source often reports `available_seats=0` on enabled selectable offers; this is retained as raw evidence but is not interpreted as a precise inventory count. Compare consistent route, airline, time, class and baggage when building an index.

The source-generated result timestamp must be within 30 minutes of the run, the journey must be tomorrow, and cached/alternative-date whole results are rejected. Both configured domestic routes must succeed before the domestic CSV is written. Empty results, incomplete reported direct-flight counts, wrong currency, mismatched prices or an unselectable retained fare fail that source. All raw search responses, rendered HTML, source timestamps and excluded fares remain in the external evidence directory.

Offline semantic checks: `python ../../Services/test_additional_services.py` (does not contact providers or create research CSVs). Shared dependency list: `../../Services/requirements.txt`.
