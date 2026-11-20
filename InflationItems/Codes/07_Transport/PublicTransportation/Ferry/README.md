# IDO ferry tariffs

The collector reads the official [IDO fare tables](https://www.ido.com.tr/tr/tarife/ucret-tarifesi)
using ordinary Playwright Chromium. It retains the established sample: the
**first fare column** of each passenger/vehicle table for Sirkeci–Harem and
Eskihisar–Topçular. Other app, card and round-trip columns are not substituted
for that column. The published tariff is not a live booking or purchase.

```sh
python ferryScrape.py --output-dir /isolated/07_Transport/PublicTransportation/Ferry --evidence-dir /private/ferry-evidence
python -B test_ferry.py
```

Dependencies are `beautifulsoup4`, `playwright`, and Chromium
(`python -m playwright install chromium`). The default output follows
`INFLATION_DATA_ROOT` (overall Datas directory) or the repository's Datas root.
`INFLATION_DIAGNOSTICS_ROOT` can select the evidence directory. Successful runs
write `ido_fares_YYYY-MM-DD.csv` with four columns:
`product_name,price,category_number,sub_category_number`.

Product names preserve the actual **route, passenger/vehicle service, source
class and payment/direction column**. Thus 100 TRY and 450 TRY motorcycles on
different routes remain two distinct services. Positive values use decimal
TRY. Source free/unavailable cells are not invented as prices. A changed route,
table layout, unparseable price, duplicate observation or Istanbul midnight
rollover fails collection. Existing different same-day data cannot be overwritten;
identical repeats are idempotent. Importing the module makes no requests.

## Classification

The [UNSD COICOP 2018 definition of 07.3.4.0](https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/2094/07_3_4_0)
includes passengers and **accompanied private vehicles**. Consequently, the
project's `0734001` ferry item covers passenger fares and clearly identified
motorcycle, passenger car/minivan and SUV crossings. Vehicle fares are not
automatically freight charges.

Explicit goods/commercial classes and combined car/minibus/truck or
bus/caravan classes do not identify a separate household/private-vehicle
observation. Their amounts are retained with **subcategory `0`**, awaiting a
defensible narrower classification. No alternate goods-delivery code or
private-car-only price is invented. An unfamiliar vehicle label is also `0`.

The reviewed 2026-11-20 first-column sample has 18 positive observations:
6 passenger, 4 accompanied-private-vehicle, and 8 commercial/mixed rows
retained with `0`. These counts describe that observation, not hardcoded prices
or a promise of unchanged future coverage. `ferry_status.json` reports these
counts, warnings, response/output hashes and the full source context.
Expected unknown classifications do not discard the CSV or cause scraper
failure; the server's collection status can report the warning separately.

## Historical classification repair

`repair_ferry_history.py` first creates an external preview, original-byte
backups and proposed files. It considers only ISO-dated active ferry CSVs,
leaving Archive and yearless legacy filenames alone. It preserves row order,
all price strings, dates, existing route context and category values. Blank
price placeholders are retained with code `0`; no price is filled in.

Route/payment context is never inferred from today's page for an older date.
An unqualified file can gain names from a dated source snapshot only when the
snapshot's Istanbul observation date matches the filename and its **entire
ordered legacy-name/price vector** matches. Otherwise its names stay unchanged.
Older names with insufficient route detail remain a known matching limitation.

```sh
python repair_ferry_history.py --data-root /repo/InflationItems/Datas/07_Transport/PublicTransportation/Ferry --review-root /private/ferry-review --audit-file classification_migration_2026-11-20.json
```

To attach same-day provenance, additionally pass `--snapshot-html` and
`--snapshot-receipt`. Review `preview.json` and the proposed files before
explicitly applying that exact preview with `--apply-reviewed`. Apply verifies
all source/proposal/backup hashes and unchanged price strings before any write;
each replacement is atomic. Reapplying the same preview writes nothing.

The classification audit records 44 ISO files / 1,240 retained rows, including
1,000 positive prices and 240 historical empty-price placeholders. Of these,
584 positive passenger/private-vehicle fares retain `0734001`; 416 positive
commercial/mixed observations and the 240 empty placeholders use `0`. Only the
18 names in the 2026-11-20 file gain independently observed same-day context.
The audit JSON's status distinguishes preview from applied verification.
