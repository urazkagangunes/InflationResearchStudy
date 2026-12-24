"""
02_weekend_vs_weekday_cpi.py — Weekend-Only vs Weekday-Only vs All-Days CPI & Day-of-Week Repricing

Uses the exact TÜİK-weighted CPI engine from `Inflations/Codes/turkey_inflation.py`
(_load_day, _monthly_change, _compute_metrics, _tuik_cpi, _rebuild_chain) to compare:
  1. All Days Monthly CPI (official baseline)
  2. Weekend-Only Monthly CPI (Saturday & Sunday scrapes only)
  3. Weekday-Only Monthly CPI (Monday–Friday scrapes only)
  4. Day-of-Week Repricing Frequency (Mon..Sun): share of matched products repricing
     on each day of the week, % increased, % decreased, and median non-zero change
     (testing BPP / Warner-Barsky intraweek price-setting patterns).

Outputs (Inflations/Datas/Research/):
  - weekend_vs_weekday_cpi.csv
  - day_of_week_repricing.csv
"""

from __future__ import annotations

import logging
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

_THIS_DIR = Path(__file__).resolve().parent
_CODES_DIR = _THIS_DIR.parent
_PROJECT_ROOT = _CODES_DIR.parent.parent
sys.path.insert(0, str(_CODES_DIR))

import turkey_inflation as ti  # noqa: E402

_OUT_DIR = _PROJECT_ROOT / "Inflations" / "Datas" / "Research"
_DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("weekend_cpi")


def _finalize_bucket(parts: list[pd.DataFrame], rent_acc: dict[str, list[float]], days: list[str]) -> dict | None:
    if not parts or not days:
        return None
    cat = pd.concat(parts, ignore_index=True)
    acc = (
        cat.groupby(ti._MONTH_KEYS, as_index=False)
        .agg(
            product_key=("product_key", "first"),
            item_code=("item_code", "first"),
            price=("price", "mean"),
        )
    )
    return {
        "prices": acc,
        "rent": {c: sum(v) / len(v) for c, v in rent_acc.items()},
        "n_days": len(days),
        "last_day": max(days),
        "chained": None,
    }


def _fast_daily_repricing(df_cur: pd.DataFrame, df_prev: pd.DataFrame) -> dict | None:
    """Fast vectorized consecutive-day repricing stats using the exact log-symmetric 80% band."""
    a = df_prev[["store", "canonical_key", "price"]].drop_duplicates(["store", "canonical_key"])
    b = df_cur[["store", "canonical_key", "price"]].drop_duplicates(["store", "canonical_key"])
    m = a.merge(b, on=["store", "canonical_key"], suffixes=("_0", "_1"))
    if m.empty:
        return None
    ratio = (m["price_1"] / m["price_0"]).values
    mask = (ratio >= (1.0 / 1.8)) & (ratio <= 1.8)
    ratio = ratio[mask]
    if len(ratio) == 0:
        return None
    rel = (ratio - 1.0) * 100.0
    inc = rel > 1e-6
    dec = rel < -1e-6
    nz = rel[inc | dec]
    return {
        "n_matched": int(len(rel)),
        "pct_changed": float((inc.sum() + dec.sum()) / len(rel) * 100.0),
        "pct_increased": float(inc.mean() * 100.0),
        "pct_decreased": float(dec.mean() * 100.0),
        "median_nonzero_pct": float(np.median(nz)) if len(nz) else 0.0,
        "mean_rel_pct": float(np.mean(rel)),
    }


def load_month_buckets(
    month: str,
    until: datetime,
    workers: int,
    prev_day_df: pd.DataFrame | None,
    prev_day_str: str | None,
    dow_records: list[dict],
) -> tuple[dict[str, dict | None], pd.DataFrame | None, str | None]:
    start = datetime.strptime(month + "-01", "%Y-%m-%d")
    last = min(ti._month_end(month), until)
    days = [(start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range((last - start).days + 1)]
    if not days:
        return {"all": None, "weekend": None, "weekday": None}, prev_day_df, prev_day_str

    logger.info("Loading %s (%d calendar days) with %d workers...", month, len(days), workers)
    parts: dict[str, list[pd.DataFrame]] = {"weekend": [], "weekday": []}
    rents: dict[str, dict[str, list[float]]] = {"all": {}, "weekend": {}, "weekday": {}}
    day_lists: dict[str, list[str]] = {"all": [], "weekend": [], "weekday": []}
    keep_cols = ti._MONTH_KEYS + ["product_key", "item_code", "price"]

    with ProcessPoolExecutor(max_workers=workers) as ex:
        for date_str, df, rent in ex.map(ti._load_day, days):
            dt = datetime.strptime(date_str, "%Y-%m-%d")
            wd = dt.weekday()  # 0=Mon .. 5=Sat, 6=Sun
            is_weekend = wd >= 5
            sub_b = "weekend" if is_weekend else "weekday"

            for b in ("all", sub_b):
                for city, price in rent.items():
                    rents[b].setdefault(city, []).append(price)

            if df.empty:
                continue

            day_lists["all"].append(date_str)
            day_lists[sub_b].append(date_str)
            slim = df[keep_cols]
            parts[sub_b].append(slim)

            # Fast consecutive-day repricing frequency
            if prev_day_df is not None and prev_day_str is not None:
                gap = (dt - datetime.strptime(prev_day_str, "%Y-%m-%d")).days
                if gap == 1:
                    st = _fast_daily_repricing(slim, prev_day_df)
                    if st is not None:
                        dow_records.append({
                            "date": date_str,
                            "month": month,
                            "weekday_num": wd,
                            "weekday_name": _DAY_NAMES[wd],
                            "is_weekend": is_weekend,
                            **st,
                        })

            prev_day_df = slim
            prev_day_str = date_str

    result = {
        "weekend": _finalize_bucket(parts["weekend"], rents["weekend"], day_lists["weekend"]),
        "weekday": _finalize_bucket(parts["weekday"], rents["weekday"], day_lists["weekday"]),
        "all": _finalize_bucket(parts["weekend"] + parts["weekday"], rents["all"], day_lists["all"]),
    }
    return result, prev_day_df, prev_day_str


def _intersect_buckets(cur_b: dict[str, dict | None], prev_b: dict[str, dict | None]) -> tuple[dict[str, dict | None], dict[str, dict | None]]:
    """Restrict all/weekend/weekday to the exact common (store, product) & rent-city set
    present in BOTH weekend and weekday in BOTH months (zero composition bias)."""
    req = [cur_b.get("weekend"), cur_b.get("weekday"), prev_b.get("weekend"), prev_b.get("weekday")]
    if any(x is None for x in req):
        return cur_b, prev_b

    keys = ti._MONTH_KEYS
    common_df = req[0]["prices"][keys].drop_duplicates()
    for d in req[1:]:
        common_df = common_df.merge(d["prices"][keys].drop_duplicates(), on=keys, how="inner")

    common_cities = set(req[0]["rent"].keys())
    for d in req[1:]:
        common_cities &= set(d["rent"].keys())

    new_cur, new_prev = {}, {}
    for b in ("all", "weekend", "weekday"):
        cb = cur_b[b]
        pb = prev_b[b]
        new_cur[b] = {
            **cb,
            "prices": cb["prices"].merge(common_df, on=keys, how="inner"),
            "rent": {c: v for c, v in cb["rent"].items() if c in common_cities},
        }
        new_prev[b] = {
            **pb,
            "prices": pb["prices"].merge(common_df, on=keys, how="inner"),
            "rent": {c: v for c, v in pb["rent"].items() if c in common_cities},
        }
    return new_cur, new_prev


def main() -> None:
    _OUT_DIR.mkdir(parents=True, exist_ok=True)
    workers = min(os.cpu_count() or 4, 8)
    until = datetime(2026, 12, 24)

    months = []
    m = ti._FIRST_MONTH
    while m <= "2026-12":
        months.append(m)
        m = ti._month_add(m, 1)

    prev_buckets: dict[str, dict | None] | None = None
    prev_day_df: pd.DataFrame | None = None
    prev_day_str: str | None = None
    dow_records: list[dict] = []

    rows_by_bucket: dict[str, list[dict]] = {"all": [], "weekend": [], "weekday": []}

    for month in months:
        cur_buckets, prev_day_df, prev_day_str = load_month_buckets(
            month, until, workers, prev_day_df, prev_day_str, dow_records
        )
        if month == ti._FIRST_MONTH:
            for b in ("all", "weekend", "weekday"):
                cur = cur_buckets[b]
                rows_by_bucket[b].append({
                    "month": month,
                    "bucket": b,
                    "n_days": cur["n_days"] if cur else 0,
                    "cpi_mom": None,
                    "cpi_mom_products": None,
                    "rent_mom": None,
                    "coverage_pct": None,
                    "n_products_matched": None,
                })
        else:
            bal_cur, bal_prev = _intersect_buckets(cur_buckets, prev_buckets) if prev_buckets else (cur_buckets, None)
            for b in ("all", "weekend", "weekday"):
                cur = bal_cur[b]
                prev = bal_prev[b] if bal_prev else None
                if not cur or not prev:
                    rows_by_bucket[b].append({"month": month, "bucket": b, "n_days": cur["n_days"] if cur else 0})
                    continue
                row, _ = ti._monthly_change(month, cur, prev)
                row["bucket"] = b
                rows_by_bucket[b].append(row)
                logger.info(
                    "  %s [%7s BALANCED]: CPI MoM=%s | Ex-Rent=%s | Food01=%s | n_days=%d | matched=%d",
                    month, b,
                    f"{row['cpi_mom']:+.2f}%" if row["cpi_mom"] is not None else "N/A",
                    f"{row['cpi_mom_products']:+.2f}%" if row["cpi_mom_products"] is not None else "N/A",
                    f"{row.get('mom_01'):+.2f}%" if row.get("mom_01") is not None else "N/A",
                    row["n_days"], row["n_products_matched"],
                )
        prev_buckets = cur_buckets

    # Chain each bucket independently from 2026-02 = 100
    combined = []
    for b in ("all", "weekend", "weekday"):
        dfb = pd.DataFrame(rows_by_bucket[b])
        dfb = ti._rebuild_chain(dfb)
        dfb["bucket"] = b
        combined.append(dfb)

    df_all = pd.concat(combined, ignore_index=True)
    # Also create a wide side-by-side comparison table
    wide_cols = ["cpi_mom", "cpi_mom_products", "rent_mom", "index", "mom_01", "mom_03", "n_days", "n_products_matched", "coverage_pct"]
    piv = df_all.pivot(index="month", columns="bucket", values=wide_cols)
    piv.columns = [f"{col}_{b}" for col, b in piv.columns]
    piv = piv.reset_index()
    piv["diff_weekend_minus_all_pp"] = piv["cpi_mom_weekend"] - piv["cpi_mom_all"]
    piv["diff_weekend_minus_weekday_pp"] = piv["cpi_mom_weekend"] - piv["cpi_mom_weekday"]
    piv["diff_exrent_weekend_minus_weekday_pp"] = piv["cpi_mom_products_weekend"] - piv["cpi_mom_products_weekday"]
    piv["diff_food01_weekend_minus_weekday_pp"] = piv["mom_01_weekend"] - piv["mom_01_weekday"]

    piv.to_csv(_OUT_DIR / "weekend_vs_weekday_cpi.csv", index=False, encoding="utf-8")
    df_all.to_csv(_OUT_DIR / "weekend_vs_weekday_cpi_long.csv", index=False, encoding="utf-8")

    # Day-of-week repricing summary
    df_dow = pd.DataFrame(dow_records)
    df_dow.to_csv(_OUT_DIR / "day_of_week_repricing_daily.csv", index=False, encoding="utf-8")
    if not df_dow.empty:
        dow_sum = (
            df_dow.groupby(["weekday_num", "weekday_name", "is_weekend"], as_index=False)
            .agg(
                n_transitions=("date", "count"),
                avg_matched=("n_matched", "mean"),
                mean_pct_changed=("pct_changed", "mean"),
                median_pct_changed=("pct_changed", "median"),
                mean_pct_increased=("pct_increased", "mean"),
                mean_pct_decreased=("pct_decreased", "mean"),
                mean_median_nonzero=("median_nonzero_pct", "mean"),
                mean_rel_pct=("mean_rel_pct", "mean"),
            )
            .sort_values("weekday_num")
        )
        dow_sum.to_csv(_OUT_DIR / "day_of_week_repricing.csv", index=False, encoding="utf-8")

        print("\n=== WEEKEND VS WEEKDAY VS ALL-DAYS CPI ===")
        cols_show = [
            "month", "cpi_mom_all", "cpi_mom_weekend", "cpi_mom_weekday",
            "diff_weekend_minus_weekday_pp", "index_all", "index_weekend", "index_weekday",
            "mom_01_all", "mom_01_weekend", "mom_01_weekday"
        ]
        print(piv[cols_show].to_string(index=False))

        print("\n=== DAY-OF-WEEK REPRICING FREQUENCY ===")
        print(dow_sum.to_string(index=False))


if __name__ == "__main__":
    main()
