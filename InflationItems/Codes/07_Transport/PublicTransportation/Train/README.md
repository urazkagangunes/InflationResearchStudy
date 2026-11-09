# TCDD intercity fares

Install in a virtual environment:

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python trainScrape.py
```

The collector uses the ordinary anonymous TCDD booking page in headless Chromium.
It does not require copied Authorization/Cookie/XSRF/captcha-session values.
There is no CAPTCHA solver or automatic interaction with security challenges.
**If TCDD requires human verification, unattended collection remains blocked.**
The script exits with code 2 and records the reason instead of writing an empty
CSV or reusing an older fare. A code change cannot guarantee uninterrupted access.
Both the local browser and the class server required verification on 2026-11-09;
live fare extraction could not be verified that day.

## Sampling and output

- Collection date is the current date in `Europe/Istanbul`.
- Search date is **tomorrow**, with the site's default one-adult passenger count.
  This keeps morning trains in the sample when the scheduled job runs at 17:00.
- Each row is the minimum displayed base fare across the route's priced results.
  This excludes discounts, beds/couchettes and other extras; it is not every fare
  class or every rail route. A displayed price is not a seat-availability guarantee.
- As in the previous collector, the default sample is the first 40 distinct pairs
  in TCDD's station metadata order. That order can change; for a stable basket,
  explicitly configure and repeat `--route 'ANKARA GAR|ESKİŞEHİR'` arguments.
- Prices are accepted only when the result station names and departure date match
  the request. Unknown layouts and nonpositive prices fail rather than guessing.
- The single daily CSV is
  `InflationItems/Datas/07_Transport/PublicTransportation/Train/tcdd_trains_YYYY-MM-DD.csv`.
  Columns: `product_name,price,category_number,sub_category_number`; codes `7/0731102`.
  An existing file with different contents is never overwritten.
- `--diagnostics-dir PATH` receives `tcdd_status.json`, including collection/travel
  dates, requested/observed routes, fare definition, failure reason and row count.
  The default is the OS temporary directory's `inflation-tcdd` subfolder. No cookies,
  tokens or browser profiles are exported.
- Successful routes before a later failure may produce a partial CSV. Always check
  the status report: exit 0 means all requested searches completed and at least one
  fare was found; exit 1 means failed/empty/partial; exit 2 means security-blocked.

Example bounded diagnostic search (does not alter the schedule):

```sh
python trainScrape.py --route 'ANKARA GAR|ESKİŞEHİR' --diagnostics-dir ./diagnostics
python -m unittest discover -s tests -v
```

The scheduler must pass explicit arguments to `main([...])` when importing this
module and preserve its return code. It must not retain the old four-variable
credential precheck. Keep diagnostics outside the published Datas folders.
