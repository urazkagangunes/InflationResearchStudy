# Shared category 7 and 11 server adapters

These are the versioned copies of the existing server's `run_daily.py` and
`collect_one.py`. Deploy them at the application root alongside `repository/`,
`category11/Codes/`, `category11/CPI_category_11.csv`, `taxonomy.csv` and
`source-manifest.json`. They are not intended to run directly in this Codes
subfolder. Use the application's existing virtual environment.

The existing daily timer starts collection at **17:00 Europe/Istanbul**. These
adapters do not install or change a system timer and do not push to Git. Each
run gets an isolated repository copy, source logs, source validation and dated
exports. Failed sources remain explicit in `COLLECTION_STATUS.json`.

In addition to the established jobs, category 11 discovers the new Canteens
and Publin providers. Category 7 routes source code and CSVs through
`FuelAndTariffs`, `PublicTransportation`, `VehiclePrices` and `Services`.
New-source receipts are included in collection status;
HTML responses remain in the private run's `raw/` directory. Minibus has a
900-second job budget because its sequential IBB route requests exceed the old
300-second server budget. Network requests still have bounded timeouts.

For deployment verification, copy the application to an isolated candidate
root before using `run_daily.py --only <source IDs>`. **Do not use `--only` on
the production application to test changes**: its export would replace that
day's `latest.zip`. Candidate testing may set `INFLATION_CATEGORY11_ONLY` to
comma-separated provider path/name filters; production leaves it unset and
runs all discovered category 11 providers.

Source IDs added here: `PetrolOfisi`, `Opet`, `IsikSurucu`, `TUVTURK`, `YurticiKargo`,
`IKEA`, `EtasNakliyat`, `MetroTurizm`, `EnuygunDomestic`,
`EnuygunInternational`, `EnuygunWindyCar`. Their individual measurement
definitions and limitations are documented alongside each collector. Bus and
flight sources use next-day journeys; the rental uses next-day pickup and a
one-day return. CSV filenames always identify the observation day. The flight
and rental sources require Playwright and its Chromium browser, already used
by the existing application.

Malformed or interrupted new-source receipts are reported as diagnostic
warnings and partial jobs, rather than stopping unrelated collectors. The
Taxi job can publish valid prices with a partial status when the provider
explicitly supplies an unpublished-tariff template; see `ROUTE_FORMAT.md`.
