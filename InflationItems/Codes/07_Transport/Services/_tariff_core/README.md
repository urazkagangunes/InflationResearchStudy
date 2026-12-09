# Shared category 07 tariff collectors

Run using Python 3.10+ and `pip install -r requirements.txt`:

```sh
python run_tariffs.py --output-root /path/to/InflationItems/Datas --evidence-root /path/outside/repo/evidence
```

Use repeated `--source PetrolOfisi`, `--source Opet`, `--source IsikSurucu`,
`--source TUVTURK`, or `--source YurticiKargo` to limit the run. Default is all five. The scraper uses
today in Turkey (UTC+3). `--date` is accepted only when it equals today.

Each successful source writes its own daily UTF-8 BOM CSV under the supplied
Datas root. PetrolOfisi and Opet use
`07_Transport/FuelAndTariffs/<Source>/<source>_YYYY-MM-DD.csv`; IsikSurucu, TUVTURK
and YurticiKargo use `07_Transport/Services/<Source>/<source>_YYYY-MM-DD.csv`.
Without `--output-root`, the repository's `InflationItems/Datas` is used.
Columns are `product_name,price,category_number,sub_category_number`.
Prices use a decimal point and TRY. Category `07` and all seven-digit COICOP
codes remain strings. A failed source writes a failure receipt, not an empty or
stale CSV. Different existing same-day observations are never overwritten.

Source-specific entry points are also available under the category's Codes
folder: `FuelAndTariffs/{Opet,PetrolOfisi}/scraper.py` and
`Services/{IsikSurucu,TUVTURK,YurticiKargo}/scraper.py`. For example, from
`InflationItems/Codes/07_Transport`:

```sh
python FuelAndTariffs/Opet/scraper.py --output-root /path/to/InflationItems/Datas --evidence-root /path/outside/repo/evidence
python Services/TUVTURK/scraper.py --output-root /path/to/InflationItems/Datas --evidence-root /path/outside/repo/evidence
```

These thin entry points share the parser, validation and evidence handling in
`Services/_tariff_core`; they add no separate price logic. Their `--output-root`
is the overall Datas directory, not a category or source directory.

| Source | COICOP | Observation |
| --- | --- | --- |
| [Petrol Ofisi](https://www.petrolofisi.com.tr/akaryakit-fiyatlari) | 0722101, 0722201 | Provincial V/Max diesel and unleaded 95, TRY per litre, VAT included. Homepage fuel-price date must equal today. This is the provider's published provincial price, not an individual station transaction. |
| [Opet](https://www.opet.com.tr/akaryakit-fiyatlari) | 0722101, 0722201 | Complete provincial list from the public `allprices` API: A100 unleaded 95, A121 UltraForce diesel and A128 EcoForce diesel, kept as separate products. Provider-recommended pump prices in TRY/litre, VAT included; individual stations may charge differently. Heating fuels and kerosene are excluded. |
| [Işık Sürücü Kursu](https://www.isikpsikoteknik.com/kurs-ucretleri) | 0724302 | Sivas initial A1/A2/A/B/manual-automatic/accessible licence course fees. Current-year statement required; VAT included. Exam fees, licence taxes and card charges excluded. This is one provider/locality, not a national average. |
| [TÜVTÜRK](https://www.tuvturk.com.tr/hizmetlerimiz/muayene-hizmetleri/arac-muayene-fiyatlari) | 0724304 | Current-year vehicle inspection and emissions tariff, VAT included. Source's complete vehicle groups retained, including combined commercial/private groups. Late fees and card-payment service fees excluded. Next.js inert JSON is parsed, never executed. |
| [Yurtiçi Kargo](https://www.yurticikargo.com/tr/online-servisler/fiyat-hesapla) | 0741201 | Live standard parcel quotes: every directional intercity pair among Ankara/Çankaya, İstanbul/Kadıköy, İzmir/Konak, Bursa/Osmangazi and Antalya/Muratpaşa; 1, 2, 5 and 10 kg; one 10x10x10 cm parcel. 20 routes × 4 weights = 80 separately requested quotes. List-price total includes pickup, delivery, VAT and postal contribution. Internet campaign discount excluded; no booking. |

The cargo sample expanded on 2026-12-09 from 3 routes × 2 weights. Every original
route/weight identity remains, so compare common baskets across the transition.
Reverse routes are separately queried, never copied. The geocoder must resolve
each city/county to one ID pair; spacing/accents are normalised. The source can
encode binary floating-point tails in component prices; subtotals reconcile at
kuruş precision, while a one-kuruş disagreement still fails. Missing/error quotes
fail the source instead of silently reducing the configured 80-basket coverage.

The filename is the **observation date**, not a claim that an annual tariff was
introduced that day. Published validity year/date, public quote parameters,
response bodies, SHA-256 hashes, HTTP status, totals and timestamps are retained
in `--evidence-root/YYYY-MM-DD/<Source>/receipt.json` and adjacent snapshots.
Do not commit evidence captures or runtime logs. Source structure, year, VAT,
selected-service or expected coverage changes fail closed for review.

Opet uses fresh requests to the same public `fuelprices/allprices`, `provinces`
and `lastupdate` endpoints used by its official price page. Region identities
and all three transport products must be complete. The official FuelPrice
component's inert source is checked for the VAT-inclusive table and TL/L unit.
It currently displays A100/A121, while A128 EcoForce is an additional diesel
record in the same API; the same diesel unit and VAT basis is applied to A128
and this distinction is retained in the receipt. No JavaScript is executed.
The provider's global last-update date is recorded separately from collection
time, may precede observation, and must be valid and not in the future. A daily
file does not claim every price changed that day. API product IDs and prices
are fetched anew; pasted responses and previous CSVs are never inputs.

The public cargo endpoint is the one used by the provider's calculator. At
implementation, `price-calculation.js` called `/service/geodistricts` and
`/service/postpricing`; its `productTotalCalculate()` sums base price plus
selected services and their VAT. The scraper reproduces that calculation with
decimal arithmetic and checks it against the response subtotal. Requests are
bounded, spaced 250 ms apart, and do not bypass authentication or challenges.

Offline parser and output safety tests use small synthetic fixtures, not real
or cached collection prices. Run from this directory:

```sh
python -B -m unittest discover -s tests -v
```
