# Additional category 07 tariffs

Run using Python 3.10+ and `pip install -r requirements.txt`:

```sh
python run_tariffs.py --output-root /path/to/InflationItems/Datas --evidence-root /path/outside/repo/evidence
```

Use repeated `--source PetrolOfisi`, `--source IsikSurucu`, `--source TUVTURK`, or
`--source YurticiKargo` to limit the run. Default is all four. The scraper uses
today in Turkey (UTC+3). `--date` is accepted only when it equals today.

Each successful source writes its own daily UTF-8 BOM CSV to
`07_Transport/AdditionalTariffs/<Source>/<source>_YYYY-MM-DD.csv` under the supplied
Datas root. Columns are `product_name,price,category_number,sub_category_number`.
Prices use a decimal point and TRY. Category `07` and all seven-digit COICOP
codes remain strings. A failed source writes a failure receipt, not an empty or
stale CSV. Different existing same-day observations are never overwritten.

| Source | COICOP | Observation |
| --- | --- | --- |
| [Petrol Ofisi](https://www.petrolofisi.com.tr/akaryakit-fiyatlari) | 0722101, 0722201 | Provincial V/Max diesel and unleaded 95, TRY per litre, VAT included. Homepage fuel-price date must equal today. This is the provider's published provincial price, not an individual station transaction. |
| [Işık Sürücü Kursu](https://www.isikpsikoteknik.com/kurs-ucretleri) | 0724302 | Sivas initial A1/A2/A/B/manual-automatic/accessible licence course fees. Current-year statement required; VAT included. Exam fees, licence taxes and card charges excluded. This is one provider/locality, not a national average. |
| [TÜVTÜRK](https://www.tuvturk.com.tr/hizmetlerimiz/muayene-hizmetleri/arac-muayene-fiyatlari) | 0724304 | Current-year vehicle inspection and emissions tariff, VAT included. Source's complete vehicle groups retained, including combined commercial/private groups. Late fees and card-payment service fees excluded. Next.js inert JSON is parsed, never executed. |
| [Yurtiçi Kargo](https://www.yurticikargo.com/tr/online-servisler/fiyat-hesapla) | 0741201 | Live standard parcel quotes: Ankara/Çankaya to İstanbul/Kadıköy, İstanbul/Kadıköy to İzmir/Konak, İzmir/Konak to Ankara/Çankaya; 1 kg and 5 kg; one 10x10x10 cm parcel. List-price total includes pickup, delivery, VAT and postal contribution. Internet campaign discount is excluded. No booking is submitted. |

The filename is the **observation date**, not a claim that an annual tariff was
introduced that day. Published validity year/date, public quote parameters,
response bodies, SHA-256 hashes, HTTP status, totals and timestamps are retained
in `--evidence-root/YYYY-MM-DD/<Source>/receipt.json` and adjacent snapshots.
Do not commit evidence captures or runtime logs. Source structure, year, VAT,
selected-service or expected coverage changes fail closed for review.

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
