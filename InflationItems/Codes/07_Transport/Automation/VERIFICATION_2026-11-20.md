# Collection verification — 2026-11-20

All newly introduced sources were executed on the Windows PC first and then
on the class Linux server in isolated candidate applications. The candidate
runs did not replace the production daily export. All new CSVs passed column,
positive decimal price, unique name, category/code and actual-date checks.

| New source | Published rows | Subcategory |
|---|---:|---|
| Petrol Ofisi | 164 | 0722101, 0722201 |
| Işık Sürücü Kursu | 6 | 0724302 |
| TÜVTÜRK | 5 | 0724304 |
| Yurtiçi Kargo | 6 | 0741201 |
| IKEA | 6 | 0749201 |
| ETAŞ Nakliyat | 3 | 0749101 |
| Metro Turizm | 2 | 0732104 |
| Enuygun domestic flights | 54 | 0733101 |
| Enuygun international flights | 5 | 0733201 |
| Enuygun / Windy Car | 1 | 0724401 |
| Publin | 11 | 1111156 |
| Akdeniz Üniversitesi canteen | 7 | 1112108, 1112120 |
| Bingöl Üniversitesi campus outlet | 1 | 1112113 |

These 13 source CSVs contain 271 observations. They cover the 14 missing leaf
codes identified by the 2026-11-19 baseline audit, and add a genuine campus
canteen source for simit. This is a coverage statement for the added sources;
it does not assert that every pre-existing source succeeded on the server.

Bus and flight journey dates are **2026-11-21**. Rental pickup is 2026-11-21
10:00 and return is 2026-11-22 10:00 at the same office. All filenames use the
**2026-11-20 observation date**. The later live server flight run supplied 54
valid domestic quotes, versus 34 in the PC test; each run independently matched
its own uncached response to enabled, visible UI offers. The published flight
files use the verified server observations.

Published tariffs, current search offers and rental prequotes have different
meanings. See the source READMEs: annual/course/menu publication dates are not
relabelled as new prices; IKEA is a calculation from the current published rule
for a fixed basket; ETAŞ is a published package price; flight prices are listed
search totals; rental is a pre-driver-information quote whose VAT component is
not expressly disclosed. No booking or payment was made.

The updated route collectors also produced 5,626 Minibus and 19 taksi-dolmus
rows on both PC and server, identical in content. The Taxi run correctly
reported **partial** coverage because IBB publishes an empty fare template for
D13-D14 (Yeşilköy/Florya–Taksim). No price was invented for it. Including these
two CSVs, the new-day publication is **15 files / 5,916 rows**.

Historical normalization changed 73 Minibus and 39 ISO-dated Taxi CSVs, with
all positive prices and their order independently verified against backups.
The migration is idempotent. Its per-file counts and before/after hashes are in
`../PublicTransportation/route_migration_2026-11-20.json`; zero-heading treatment
and legacy filename limits are documented in `../PublicTransportation/ROUTE_FORMAT.md`.

Offline regression suites passed **57 tests**: 17 fixed tariffs, 10 transport
services/flights, 8 rental, 13 route output/parser and 9 published menus.
Additional checks validated the job registry and isolation of interrupted
diagnostic JSON. Four previously added restaurant providers (Anzelha, Aşkana
Mantı, Pizza Bulls and Terra Pizza) also passed the candidate server run before
refreshing the deployed category 11 discovery tree.

## Daily completion and folder migration

The remaining daily collection adds **52 CSVs / 18,805 rows**, including Opet.
Together with the 15 files above, 2026-11-20 has **67 CSVs / 24,721 rows**:
35 category-7 files and 32 category-11 files. All 34 transport and 20
restaurant/accommodation leaf codes in the supplied taxonomy have at least
one observation. This does not imply that every product or provider is covered.
EPDKPetrol had no 2026-11-20 records when checked; Little Caesars redirected
its configured menu to a city page. Neither source was filled with older data.
The Taxi unpublished-route limitation above still applies.

Opet was independently collected on PC and Linux: both produced the same
246-row CSV hash (82 provider region groups, each with one gasoline and two
diesel entries). The observation date and provider update date are retained
separately in private receipts; no pasted historical JSON was republished.

Category-7 code/data now use `FuelAndTariffs`, `PublicTransportation`,
`VehiclePrices` and `Services`; see `../README.md`. All **404 relocated CSVs**
were verified byte-for-byte, and the 15 previously published files for today
retained their Git blob hashes. Nine historical Arabam files were moved from
the former Akakce folder to Arabam without changing their names or contents.

The Opet candidate completed successfully through the actual daily adapter.
The new registry has **37 jobs**; the existing daily **17:00 Europe/Istanbul**
schedule is retained. **68 Linux regression tests passed**, including output
routing, quote validation, menus, routes and the Akakce price suffix regression.
Akakce's `+N FİYAT` / `TEK FİYAT` labels are excluded from prices; all 64 actual
daily raw records were checked. Source names and prices were preserved.

The 54 unclassified rows are 49 used-car adverts, one Renault LPG entry and
four Euromaster storage entries; no unsupported leaf code was assigned.
Ferry retains both source-published `Motosiklet` observations (100 and 450 TRY),
matching the existing duplicate-label pattern rather than inventing new labels.
