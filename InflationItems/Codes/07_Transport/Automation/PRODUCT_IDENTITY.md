# Product identity policy (2026-12-04)

Daily CSVs retain the four columns `product_name,price,category_number,sub_category_number` and the observation date in their filename. A price change or a new observation date must not itself create a new product name. Units, service conditions, locations, brands and verified variants remain separate.

## Arabam

Names use the listing's structured model (including engine/trim), model year, fuel, transmission, engine capacity, power, drive and **50,000 km bands**: 0–49,999; 50,000–99,999; etc. Advertising titles, exact mileage and URL slugs are not matching keys.

One listing ID contributes once per day. Prices for identical complete identities are combined using the **daily median** (even-sized groups use the mean of their two middle prices). A conflicting repeated listing fails validation. Raw listing observations and contributing IDs/prices are retained in the private evidence directory. The published CSV contains one row per cohort. Subcategory codes are retained; this change does not guess the unresolved used-car fuel classification.

If a structured attribute is unavailable, the name explicitly says it is unknown and keeps the listing ID. Such rows are not pooled with other ads or complete specifications. Attribute ranges published by the source are retained as ranges, not converted into guessed exact values. Incomplete rows should be excluded from cohort inflation estimation until their specifications can be verified.

Normal collection:

```sh
python VehiclePrices/arabam_scraper.py --output-dir OUTPUT --evidence-dir EVIDENCE
# Ordinary local browser fallback if direct requests are refused:
python VehiclePrices/arabam_scraper.py --browser --output-dir OUTPUT --evidence-dir EVIDENCE
```

No CAPTCHA bypass is implemented. Browser access and HTTP access may differ by environment. Successful parsing does not guarantee future site availability.

## Other repaired names

* EPDK: remove observation/source-date suffixes from identity, retaining province, company, fuel and unit. Existing source-date freshness checks remain.
* Hotels: represent check-in as an offset from observation day (currently +30 days), keeping hotel, room, occupancy, duration, board and refund terms. Actual requested dates remain in requests and run diagnostics.
* Flights and Metro: use the observed journey-day offset (currently +1 day), preserving route, departure time, flight/trip identifier, fare class and baggage/bus class.
* Rental: +1-day pickup / +2-day return, preserving clock time, model/class, office, mileage allowance, driver and deposit conditions. Actual dates remain in quote receipts.
* University dormitories: remove the fee amount from the name; retain the fee basis and monthly divisor. Academic year is run metadata, while current-period validation still rejects outdated tables.

## Historical migration and limits

`repair_product_names.py` defaults to a dry run and rejects newly introduced identity collisions. Use `--repository`, `--report` and optionally `--arabam-evidence` (verified, same-day structured documents indexed by day/listing ID). `--apply` writes the inspected migration. Running it again makes no further changes.

Historical prices and classification codes are unchanged except the explicitly requested Arabam daily medians and duplicate-listing removal. Arabam metadata were recovered from 50 original, receipt-hashed pages across 25 days, joined on listing ID, model, year and mileage with a matching observed price. Missing historical attributes are never inferred from today's listing or its advertising text. Nine title-only files from October 7–15 (346 rows) cannot be reliably reconstructed from available evidence and remain unchanged. The original versions are available in Git history.

The inactive `Archive` folders are outside this migration. Current restaurant menus, fixed tariffs and other vehicle/product names were reviewed; quantities, variants and source/branch identity were retained. This is a repair of known matching defects, not proof that every source is suitable for an inflation index. Used-car cohort medians still reflect changing sample composition and unobserved condition; they are not quality-adjusted inflation estimates. Rolling travel dates also change the service date and can introduce weekday/seasonal effects even at a fixed lead time.
