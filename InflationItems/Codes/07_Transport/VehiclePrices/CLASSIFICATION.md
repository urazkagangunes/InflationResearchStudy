# Vehicle classification rules

The supplied Turkish seven-digit leaf list controls the permitted categories.
`InflationItems/Codes/price_csv.py` supplies the shared mappings. Leading zeros
may be omitted in existing CSVs; `723002` denotes `0723002`. Code `0` means the
leaf is unresolved or absent from the supplied list, not a zero or invalid price.

The review dated 2026-11-20 corrects three specific cases:

- Brake-fluid and oil-change services, including combined oil-change/filter
  labour, use vehicle maintenance `0723002`. Standalone part fitting still uses
  `0723001`. [UNSD maintenance definition](https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/2094/07_2_3_0)
- The T-Rax generic microfiber cloth, SKU `252-SBT043`, has no category 7 leaf.
  Its retailer description lists home, car and office use. Vehicle-specific
  cleaners, polishes, repair products and automotive cleaning tools remain
  accessories; they are explicitly within the parent classification.
  [UNSD accessories definition](https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/2094/07_2_1_3)
- Akakce titles explicitly naming an ATV or quad receive `0` until their exact
  Turkish leaf is established. This is a conservative unresolved mapping, not a
  claim that every ATV is excluded from motorcycles. A storefront category alone
  is insufficient, and classifications used by other countries do not establish
  the project's national seven-digit mapping.
  [UNSD motorcycles definition](https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/2094/07_1_2_0)

The existing unknown codes for the LPG/bifuel Renault, tyre storage and Arabam
used-car listings are retained. A fuel-purchase code cannot classify a car
purchase, and a new-car leaf cannot be assumed for a used car. Full decisions,
all 34 current Lastikcim product reviews, and source URLs are retained in
`classification_review_2026-11-20.json`.

The automation marketplace adapter uses `is_unresolved_atv(name)` only for
Akakce; other brand collectors are not automatically zeroed. The narrow
`transport_code_correction(row, source)` also supports a reviewed historical
migration without reclassifying unrelated records. Category 2 behavior remains
unchanged.

Run the offline regressions from this directory:

```sh
python -B -m unittest test_classification -v
```

Historical corrections must preserve filenames, dates, product names, prices,
row order, extra legacy columns, BOM and line endings. Change only the reviewed
subcategory cells, preserve an original-byte backup, and verify that a second
pass produces no further changes. An empty historical file is not repaired by
inventing observations.
