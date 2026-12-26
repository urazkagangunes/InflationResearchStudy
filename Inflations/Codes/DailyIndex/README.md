# Daily-index inflation

`daily_index_inflation.py` calculates monthly inflation from a daily price index of every store. It is a second method next to `turkey_inflation.py`: it imports that file's price parser and does not change its results or the scheduled monthly job.

```
python Inflations/Codes/DailyIndex/daily_index_inflation.py                  # every month
python Inflations/Codes/DailyIndex/daily_index_inflation.py --month 2026-11  # one month
python Inflations/Codes/DailyIndex/daily_index_inflation.py --as-of 2026-12-17   # ignore later price files
```

Needs `pandas` and `numpy`. The first run reads every price file. Later runs only reread stores with new files (cache: `~/.cache/inflation_daily_index`, or set `DAILY_INDEX_CACHE`).

## Method

1. **Store index.** Each day is compared with the store's first day of that month, and those first days are chained month to month. Products are matched by name. Price ratios outside 1/1.8 … 1.8 are dropped. Each TÜİK subclass gets a geometric mean (Jevons), and subclasses are combined with TÜİK's 2026 weights. Gaps of up to 45 days are interpolated.
2. **Clothing** compares the average price of *all* listed items per 7-digit item. Following only the same clothes tracks them into markdowns and misses the new season's prices.
3. **Division.** Stores are combined by number of branches (`weights_food.csv`, `weights_nonfood.csv`). A store needs data on at least 50 % of the days. It is dropped as a broken scraper if its matched products halve or double **and** its price moves by more than 10 % in the month.
4. **Headline.** Divisions are combined with TÜİK's weights. A division without data is left out and the weights are renormalised. Rent is part of division 04.

## Output (`Inflations/Datas/Final_Reports/`)

`daily_index_monthly.csv` has one row per month, `daily_index_monthly_divisions.csv` one row per month and division.

| Column | Meaning |
|---|---|
| `mom_avg` | Average price level of the month against the month before (TÜİK's definition). **Use this one.** |
| `mom_first` | 1st of the next month against the 1st of the month (the ASYU 2026 paper's windows) |
| `mom_chained` | Chained daily inflation, `(1 + d1)(1 + d2)…(1 + dn) − 1`, from the 1st of the month to the 1st of the next. `d` is the inflation of one day over all divisions. For the current month it stops at the last day (`days_chained`). |
| `coverage_*` | Share of the TÜİK basket with data, in % |
| `food_stores_*` | Food stores used |
| `quality_*` | `ok`; `weak`: fewer than 10 food stores, or a month in the scraping gap (June–August 2026); `unusable`: fewer than 3, or under 30 % of the basket; `provisional`: the month is not complete |

## Results, March–December 2026

In %, with price files up to 22 December 2026 (`--as-of 2026-12-22`).

| Month | Monthly average | 1st to 1st | Chained | Basket (average / chained) | Note |
|---|---|---|---|---|---|
| 2026-03 | 0.31 | 1.82 | 1.90 | 11 % / 44 % | chained and 1st-to-1st only; monthly average unusable |
| 2026-04 | 1.60 | 1.71 | 1.81 | 44 % / 52 % |  |
| 2026-05 | 1.27 | 1.66 | 1.67 | 52 % / 59 % |  |
| 2026-06 | 0.76 | -2.25 | -2.27 | 59 % / 59 % | scraping gap; do not use chained or 1st-to-1st |
| 2026-07 | -0.53 | -0.07 | 0.01 | 59 % / 59 % | scraping gap; do not use |
| 2026-08 | -0.83 | 1.09 | 1.08 | 59 % / 59 % | scraping gap; chained and 1st-to-1st weak, average unusable |
| 2026-09 | 2.51 | 2.42 | 2.37 | 59 % / 91 % |  |
| 2026-10 | 3.21 | 2.16 | 2.11 | 80 % / 80 % | 8 of 13 divisions |
| 2026-11 | 1.23 | 1.03 | 1.05 | 80 % / 100 % | average: 8 divisions; chained and 1st-to-1st: all 13 |
| 2026-12 | 0.49 | – | -0.05 | 100 % / 100 % | to 22 December, provisional |

## Differences from `turkey_inflation.py`

| | `turkey_inflation.py` | This tool |
|---|---|---|
| Stores | equal weight | weighted by branches |
| Clothing | same items over time | all listed items |
| Rent | average listing price per city | same listings over time |

## Chained inflation

`mom_chained` compounds each day's inflation, so it covers the same period as `mom_first` and is nearly equal to it. Small differences come from reweighting the divisions every day. It is not the same measure as TÜİK's monthly average (`mom_avg`).

It is also not `chained_cpi_mom` in `turkey_inflation.py`. That one compares each day's prices directly with the day before, which drifts when promotions start and end. Here each day is compared with the first day of the month, and the daily changes are read from that index.

## Limits

- `quality` only counts stores and basket share. An `ok` month can still be far from TÜİK: single divisions often are.
- **October and November 2026** use one fixed store selection, the one from the AI303 December 2026 forecast report, so the division figures match it. The headline is 3.21 % and 1.23 %. It covers 8 of 13 divisions: a division needs data on 90 % of the days of both months. `--no-published` selects stores month by month, as for every other month.
- **One store can move a month.** In April 2026 clothing depends on whether Colins counts as a broken scraper.
- Rent comes from asking prices, which rarely change while a listing is online, so it probably reads too low.
- Some branch counts are estimates (see the `source` and `notes` columns of the weight files).
