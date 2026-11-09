# Intercity train fares

The default source is **Trensaat.com**, an independent information website.
It publishes general route fares without requiring a booking session or CAPTCHA.
These are **published informational prices, not verified live TCDD sale quotes**.
The source provides no fare verification/effective date. The CSV date records when
the page was read; it does not assert that TCDD confirmed the price that day.

```sh
python -m pip install -r requirements.txt
python trainScrape.py
python trainScrape.py --route 'Ankara|Eskişehir' --diagnostics-dir ./diagnostics
python -m unittest discover -s tests -v
```

## Default sample and validation

- A fixed sample of 14 directed intercity routes from the site's
  [high-speed train index](https://www.trensaat.com/hizli-tren/) covers Ankara,
  Eskişehir, İstanbul, Konya and Sivas. This is a sample, not all Turkish trains.
- Each row is the site's full economy fare in TRY for that route. Child/student
  discounts, commuter rail and zero/missing values are excluded.
- The page title, article heading, adult-economy list item and explanatory
  paragraph must identify the same route and agree on the price. Missing fields,
  changed layouts and conflicting values are rejected, not guessed.
- On 2026-11-09, 13/14 routes passed these internal checks. Ankara–Sivas was rejected:
  the title said 1,000 TL while the list and paragraph said 515 TL. This internal
  check does not establish the official fare's freshness or accuracy.
- Collection uses ordinary HTTP requests, a delay between pages and a bounded
  execution time. Access denials and rate limits stop further requests.
- The collection date uses `Europe/Istanbul`. Existing differing daily CSVs are
  never overwritten. No previous day's prices are used as a fallback.

Output:

```text
InflationItems/Datas/07_Transport/PublicTransportation/Train/trensaat_YYYY-MM-DD.csv
product_name,price,category_number,sub_category_number
```

Product names explicitly identify Trensaat's published price. Category codes are
`7/0731102`. The `--diagnostics-dir` receives `train_status.json` with source URLs,
observation timestamps, content hashes, price evidence, rejected routes and the
source limitations. Its default is the OS temporary directory's `inflation-train`.
The server includes this report in its collection status.

Exit codes: 0 = all requested routes collected; 1 = partial, empty or failed;
2 = access blocked with no collected prices. A partial run may still produce a
usable CSV for the accepted routes; check the report before publication.

## Optional direct TCDD source

```sh
python -m playwright install chromium
python trainScrape.py --source tcdd --route 'ANKARA GAR|ESKİŞEHİR'
```

This mode uses TCDD's ordinary anonymous browser search with one adult and
**tomorrow's** departures, so a 17:00 run still samples morning trains. It takes
the minimum displayed base fare across verifiable priced departures for each
route. Extras, beds/couchettes and discounts are excluded. Without explicit routes,
it retains the previous collector's first-40-pairs station-metadata sample.

Direct-source output is `tcdd_trains_YYYY-MM-DD.csv` in the same Train directory;
it is never labeled as Trensaat data. No copied credentials or CAPTCHA solver is
used. If human verification is required, the collector reports it and exits 2;
unattended TCDD access is not guaranteed. Both PC and server were blocked on
2026-11-09. Browser-parser tests use synthetic fixtures, not live fare validation.

The server adapter must call `main([...])` with explicit output/diagnostic paths,
preserve the return code, and read `train_status.json`. Diagnostics belong outside
the published Datas folders. The 17:00 Europe/Istanbul schedule is configured by
the server runner, not this module.
