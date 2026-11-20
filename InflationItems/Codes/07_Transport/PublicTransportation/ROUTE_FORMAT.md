# Minibus and taksi-dolmus CSVs

Both collectors read IBB's public route tariff tables and publish the actual
Europe/Istanbul observation date under their existing Minibus/Taxi folders.
The Taxi source specifically selects **TAKSİ DOLMUŞ**, so its COICOP code is
`0732106`. It does not collect ordinary metered taxis (`0732201`). The existing
folder is retained for compatibility.

The shared `route_output.py` writes exactly
`product_name,price,category_number,sub_category_number`: one-line product
names, decimal TRY amounts without currency text, category `7`, and seven-digit
subcategory strings. `INFLATION_DATA_ROOT` optionally selects the Datas root;
the default is this repository's `InflationItems/Datas`.

Every positive tariff observation is retained, including equal prices and
different prices under the same route/stop label. Repeated labels receive a
deterministic `tarife satırı N` suffix, in source order. The suffix distinguishes
observations whose underlying fare condition is not specified by the source;
it does not claim they are distinct products or supply missing stop information.
Whitespace is collapsed, but route text and prices are not inferred.

A missing or malformed route table fails collection. The site's exact blank
`TL`/`KM` template is reported separately as an unpublished tariff: other valid
fares are retained, but the process exits with status 1 (partial coverage).
Set `INFLATION_DIAGNOSTICS_ROOT` to save `route_status.json`; the same diagnostic
is always printed. On 2026-11-20 this affected D13-D14 (Yeşilköy/Florya–Taksim),
while the other 19 published taksi-dolmus fares were valid. The server exports
these valid observations and includes the missing route in collection status.
CSV publication is atomic and cannot overwrite an existing dated file.

## Historical conversion

`normalize_route_history.py` checks the whole migration before writing and
requires an external backup with `--apply`. It verifies ordered positive prices,
names, row counts and normalization idempotence. Backups include original bytes
and a per-file SHA-256/count manifest. Re-running against normalized data makes
no changes.

On 2026-11-20, 73 Minibus files and 39 ISO-dated four-column Taxi files were
normalized. All positive observations were retained. The 1,938 excluded zero
rows were source headings, not fares. For 35 old two-column Minibus files,
their exact route/count signature matched the known zero-price headings in
detailed historical files. Their absent stop details and years were not
invented: existing legacy filenames were retained. Old two-column Taxi files
were outside this migration; their incomplete records remain unchanged.

Example (from this directory):

```sh
python normalize_route_history.py --data-root ../../../Datas/07_Transport/PublicTransportation
python normalize_route_history.py --data-root ../../../Datas/07_Transport/PublicTransportation --backup-root /private/route-backup --apply
python -m unittest test_route_output
```
