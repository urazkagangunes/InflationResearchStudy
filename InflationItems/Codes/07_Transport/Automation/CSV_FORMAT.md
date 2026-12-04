# Category 7 and 11 CSV contract

Every price file has exactly these four comma-separated UTF-8 columns, in order:

```csv
product_name,price,category_number,sub_category_number
```

`price` is a positive, finite, plain decimal with a dot separator, without currency symbols, thousands separators or marketplace offer-count text. Preserve original precision; do not infer a different amount because a price looks unusual. Category 7 may be represented as `7` or `07`, as accepted by the project. Unknown subcategory codes use `0`; existing verified codes retain their value. Values containing commas must be CSV-quoted.

Akakce now uses `VehiclePrices/akakce_output.py` for both direct script execution and the scheduled adapter. For example, `138.899,00 TL +6 FİYAT` becomes `138899.00`, while the historical `417,32 TL +10 FİYAT` remains `417.32`, without guessing that the source meant a larger amount. Product names, model/size details and the reviewed ATV classification exception are retained. Raw output goes to a separate evidence file, never the published CSV. The daily validator rejects extra columns, decorated/scientific-format prices and blank/noninteger subcategory fields.

## Historical repair on 2026-12-04

`repair_csv_format.py` is a dry run unless `--apply` is passed. Applying requires a backup ZIP outside `Datas`. It recognizes only the inspected old schemas, checks explicit observation dates against filenames and refuses rename collisions. Only use `--legacy-year` after confirming the missing year. For this migration, the owner explicitly confirmed that the old month/day transport filenames refer to **2026**. Archived category 11 filenames used the old `%y-%m-%d` producer, now changed to `%Y-%m-%d`. Nested transport `Datas` files are consolidated under the existing source folder.

The audit covered 2,732 CSVs, including inactive archives. It repaired 529 files, including 35 decorated-price Akakce files (2,240 rows), and normalized 312 dated paths. All files now have the exact four-column schema and an ISO date in the filename. Before/after hashes, changes and independent verification are in `csv_format_migration_2026-12-04.json`. Original versions remain in Git history and the operator's backup ZIP.

The 620 non-price/zero-price/unnamed entries excluded from positive-price CSVs are preserved verbatim with their original path, row number and reason in `csv_format_quarantine_2026-12-04.jsonl`. They include legacy headings and wrapped explanatory text, missing/unpublished ferry and taxi prices, and free bicycle fares. They are not silently changed into zero or invented prices. Two separate island fares are split into two rows; card qualifiers are used only when the old CSV contains the explicit heading, otherwise the label says that the qualifier was not recorded. Headerless IDO files retain their first passenger observation.

## Remaining data-quality limitations

Format validity is not proof of a reliable price observation or a stable product identity. Six originally empty files remain header-only; no historical observations were fabricated. Nine old category 11 restaurant/venue archives and one old train file retain duplicate names where source identifiers cannot be reconstructed. These duplicates, unknown classification codes, foreign-currency labels, suspicious historical values and incomplete service details require analysis-specific treatment; they were not assigned guessed identities, exchange rates or prices. Legacy duplicate ferry/taxi labels retain explicit tariff-row distinctions, which are not a guarantee of route-level comparability. The current collectors keep the stronger source-aware identity rules described in `PRODUCT_IDENTITY.md`.
