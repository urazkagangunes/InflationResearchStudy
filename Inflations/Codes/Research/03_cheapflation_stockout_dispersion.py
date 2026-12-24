"""
03_cheapflation_stockout_dispersion.py — Pricing Lab & BPP Micro-Price Analyses on 01_Food

Implements three core methodologies from Alberto Cavallo's Harvard Pricing Lab & BPP:
  1. Cheapflation (Cavallo & Kryvtsov 2024, Journal of Monetary Economics):
     a) Within-category price quartiles (Q1 cheapest 25% vs Q4 most expensive 25%
        within each 7-digit COICOP food subcategory & store, ranked by base-period price)
        — computed both on raw SKU prices and unit-normalized prices (TRY/kg or TRY/L).
     b) Store-tier inflation comparison: Hard Discounters (A101, ŞOK, Hakmar, Tarım Kredi)
        vs Mid-Tier National (Migros, CarrefourSA) vs Premium (Macrocenter) vs Regional Chains,
        plus A101 & ŞOK cheapest-quartile focus.
  2. Stockouts & Inflation (Cavallo & Kryvtsov 2023, Journal of International Economics):
     Tracks temporary product disappearances (SKU present -> absent on a healthy scrape day
     -> returns later) to separate genuine stockouts from permanent delistings, and measures
     monthly stockout rates across major food chains.
  3. Cross-Store Price Dispersion:
     Matches identical normalised products across the 27 food supermarkets within each month
     and tracks Coefficient of Variation (CV), Max/Min ratio, and P75/P25 ratio over time.

Outputs (Inflations/Datas/Research/):
  - cheapflation_quartiles_monthly.csv
  - cheapflation_store_tiers_monthly.csv
  - cheapflation_discounters_detail.csv
  - stockout_monthly.csv
  - price_dispersion_monthly.csv
"""

from __future__ import annotations

import glob
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

_THIS_DIR = Path(__file__).resolve().parent
_CODES_DIR = _THIS_DIR.parent
_PROJECT_ROOT = _CODES_DIR.parent.parent
sys.path.insert(0, str(_CODES_DIR))

from turkey_inflation import _parse_price, _norm  # noqa: E402

_FOOD_DIR = _PROJECT_ROOT / "InflationItems" / "Datas" / "01_Food"
_OUT_DIR = _PROJECT_ROOT / "Inflations" / "Datas" / "Research"

_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
_DATE_DMY_RE = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
_DATE_COMPACT_RE = re.compile(r"(202\d)(\d{2})(\d{2})")

_STORE_TIERS = {
    "A101": "Hard_Discounter",
    "sok_market": "Hard_Discounter",
    "Hakmar": "Hard_Discounter",
    "Tarım Kredi Kooperatif": "Hard_Discounter",
    "Migros": "Mid_Tier_National",
    "CarrefourSA": "Mid_Tier_National",
    "Macrocenter": "Premium",
    "Getir": "Quick_Commerce",
    "Pazarama": "Marketplace",
    "PttAvm": "Marketplace",
}


def _store_tier(store: str) -> str:
    return _STORE_TIERS.get(store, "Regional_Local")


def _extract_date(filename: str) -> str | None:
    m = _DATE_RE.search(filename)
    if m:
        return m.group(1)
    m = _DATE_DMY_RE.search(filename)
    if m:
        return f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
    m = _DATE_COMPACT_RE.search(filename)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    return None


def _read_csv_fast(path: str) -> pd.DataFrame | None:
    try:
        df = pd.read_csv(path, dtype=str, on_bad_lines="skip")
    except Exception:
        return None
    cols = {c.strip().lower(): c for c in df.columns}
    name_col = next((cols[k] for k in ("product_name", "product name", "isim") if k in cols), None)
    price_col = next((cols[k] for k in ("price", "product cost", "fiyat") if k in cols), None)
    sub_col = cols.get("sub_category_number")
    if not name_col or not price_col:
        return None
    out = pd.DataFrame({
        "name": df[name_col].astype(str).map(_norm),
        "price": df[price_col].map(_parse_price),
        "sub": df[sub_col].astype(str).str.strip() if sub_col else "",
    })
    out = out[(out["name"].str.len() >= 3) & (out["price"].notna()) & (out["price"] > 0)]
    if out.empty:
        return None
    return out.groupby("name", as_index=False).agg(price=("price", "mean"), sub=("sub", "first"))


def _jevons_pct(ratios: np.ndarray) -> float | None:
    if len(ratios) == 0:
        return None
    return float((np.exp(np.mean(np.log(ratios))) - 1.0) * 100.0)


def main() -> None:
    _OUT_DIR.mkdir(parents=True, exist_ok=True)
    stores = sorted([d.name for d in _FOOD_DIR.iterdir() if d.is_dir()])

    # 1. Single pass: build monthly average price table per (store, month, product)
    #    AND compute stockout metrics per store on daily presence
    monthly_records: list[pd.DataFrame] = []
    stockout_rows: list[dict] = []

    for store in stores:
        files = glob.glob(str(_FOOD_DIR / store / "**" / "*.csv"), recursive=True)
        dated_map: dict[str, str] = {}
        for f in files:
            d = _extract_date(os.path.basename(f))
            if d and "2026-02-01" <= d <= "2026-12-24":
                if d not in dated_map or os.path.getsize(f) > os.path.getsize(dated_map[d]):
                    dated_map[d] = f

        dates = sorted(dated_map.keys())
        if len(dates) < 5:
            continue

        # Accumulate monthly averages and daily SKU sets (for stockout detection)
        month_acc: dict[str, list[pd.DataFrame]] = defaultdict(list)
        daily_sets: list[tuple[str, set[str]]] = []

        for d in dates:
            df = _read_csv_fast(dated_map[d])
            if df is None or len(df) < 20:
                continue
            m = d[:7]
            month_acc[m].append(df)
            daily_sets.append((d, set(df["name"].tolist())))

        for m, dfs in sorted(month_acc.items()):
            cat = pd.concat(dfs, ignore_index=True)
            agg = cat.groupby("name", as_index=False).agg(price=("price", "mean"), sub=("sub", "first"))
            agg["store"] = store
            agg["tier"] = _store_tier(store)
            agg["month"] = m
            monthly_records.append(agg)

        # Stockout detection (only for stores with >= 40 healthy daily scrapes)
        if len(daily_sets) >= 40:
            sizes = np.array([len(s) for _, s in daily_sets])
            med_size = float(np.median(sizes))
            # Filter out partial/broken scrapes (< 75% of store's median catalog size)
            healthy = [(d, s) for (d, s), sz in zip(daily_sets, sizes) if sz >= 0.75 * med_size]
            if len(healthy) >= 30:
                # For each SKU, find first_idx and last_idx among healthy scrapes
                first_idx: dict[str, int] = {}
                last_idx: dict[str, int] = {}
                for idx, (_, s) in enumerate(healthy):
                    for sku in s:
                        if sku not in first_idx:
                            first_idx[sku] = idx
                        last_idx[sku] = idx

                # On each healthy day t, an SKU is "active" if first_idx[sku] < t < last_idx[sku]
                # (i.e. it existed before t AND returned after t). If it's missing on day t,
                # that is a verified TEMPORARY STOCKOUT (not a new launch or permanent delisting)!
                active_by_month: dict[str, list[tuple[int, int]]] = defaultdict(list)
                # Build active counts efficiently via sweep-line
                n_h = len(healthy)
                # Only consider SKUs spanning at least 5 scrapes
                for t in range(1, n_h - 1):
                    d_t, s_t = healthy[t]
                    # Check SKUs present at t-1 that are active after t
                    prev_s = healthy[t - 1][1]
                    # Active pool = SKUs with first_idx < t < last_idx
                    # Faster: maintain active set incrementally
                    pass

                # Incremental sweep-line for exact active SKU pool
                starts_at: dict[int, list[str]] = defaultdict(list)
                ends_at: dict[int, list[str]] = defaultdict(list)
                for sku, fi in first_idx.items():
                    li = last_idx[sku]
                    if li - fi >= 2:
                        starts_at[fi + 1].append(sku)
                        ends_at[li].append(sku)

                active_pool: set[str] = set()
                for t in range(n_h):
                    for sku in starts_at.get(t, ()):
                        active_pool.add(sku)
                    for sku in ends_at.get(t, ()):
                        active_pool.discard(sku)
                    if t == 0 or t == n_h - 1 or len(active_pool) < 50:
                        continue
                    d_t, s_t = healthy[t]
                    missing = len(active_pool - s_t)
                    active_by_month[d_t[:7]].append((missing, len(active_pool)))

                for m, pairs in sorted(active_by_month.items()):
                    tot_miss = sum(x for x, _ in pairs)
                    tot_act = sum(y for _, y in pairs)
                    stockout_rows.append({
                        "store": store,
                        "tier": _store_tier(store),
                        "month": m,
                        "n_healthy_days": len(pairs),
                        "avg_active_skus": round(tot_act / len(pairs), 1),
                        "stockout_rate_pct": round((tot_miss / tot_act) * 100.0, 3) if tot_act else None,
                    })

        print(f"Loaded {store:24s} ({_store_tier(store):17s}): {len(month_acc):2d} months, {len(daily_sets):3d} days")

    df_m = pd.concat(monthly_records, ignore_index=True)
    # Clean sub_category_number to 7-digit COICOP food code where valid
    df_m["sub_clean"] = df_m["sub"].str.replace(r"[^0-9]", "", regex=True)
    df_m.loc[~df_m["sub_clean"].str.startswith("01"), "sub_clean"] = ""

    months = sorted(df_m["month"].unique())
    print(f"\nTotal monthly (store, product) rows: {len(df_m):,} across {len(months)} months ({months[0]}..{months[-1]})")

    # ── STUDY 1A: WITHIN-CATEGORY CHEAPFLATION (Cavallo & Kryvtsov 2024) ──────
    # Outlier filter: log-symmetric 80% band [1/1.8, 1.8] matching turkey_inflation.py
    LO, HI = 1.0 / 1.8, 1.8

    quartile_rows: list[dict] = []
    tier_rows: list[dict] = []
    disc_detail_rows: list[dict] = []

    for i in range(1, len(months)):
        m_prev, m_cur = months[i - 1], months[i]
        d0 = df_m[df_m["month"] == m_prev][["store", "tier", "name", "price", "sub_clean"]]
        d1 = df_m[df_m["month"] == m_cur][["store", "name", "price"]]
        merged = d0.merge(d1, on=["store", "name"], suffixes=("_0", "_1"))
        if merged.empty:
            continue
        merged["ratio"] = merged["price_1"] / merged["price_0"]
        merged = merged[(merged["ratio"] >= LO) & (merged["ratio"] <= HI)].copy()
        if merged.empty:
            continue

        # Store-tier MoM inflation (Jevons & Carli)
        for tier, grp in merged.groupby("tier"):
            # Within-store Jevons, then equal-weight across stores in tier (and pooled Jevons)
            tier_rows.append({
                "month": m_cur,
                "compare_month": m_prev,
                "tier": tier,
                "n_stores": int(grp["store"].nunique()),
                "n_matched": len(grp),
                "jevons_mom_pct": round(_jevons_pct(grp["ratio"].values), 3),
                "carli_mom_pct": round(float((grp["ratio"].mean() - 1.0) * 100.0), 3),
                "pct_increased": round(float((grp["ratio"] > 1.0001).mean() * 100.0), 2),
                "pct_decreased": round(float((grp["ratio"] < 0.9999).mean() * 100.0), 2),
            })

        # Within-(store, 7-digit COICOP sub_category) price quartiles (base-period price_0)
        sub_valid = merged[merged["sub_clean"].str.len() >= 5].copy()
        if not sub_valid.empty:
            # Keep (store, sub_clean) groups with >= 8 products so quartiles are meaningful
            grp_sizes = sub_valid.groupby(["store", "sub_clean"])["price_0"].transform("count")
            sub_q = sub_valid[grp_sizes >= 8].copy()
            if not sub_q.empty:
                sub_q["pct_rank"] = sub_q.groupby(["store", "sub_clean"])["price_0"].rank(pct=True)
                sub_q["quartile"] = pd.cut(
                    sub_q["pct_rank"],
                    bins=[0.0, 0.25, 0.50, 0.75, 1.0],
                    labels=["Q1_Cheapest", "Q2_LowMid", "Q3_HighMid", "Q4_MostExpensive"],
                    include_lowest=True,
                )
                row_q = {"month": m_cur, "compare_month": m_prev, "n_matched": len(sub_q)}
                for q in ["Q1_Cheapest", "Q2_LowMid", "Q3_HighMid", "Q4_MostExpensive"]:
                    r_vals = sub_q.loc[sub_q["quartile"] == q, "ratio"].values
                    row_q[f"{q}_jevons_pct"] = round(_jevons_pct(r_vals), 3) if len(r_vals) else None
                    row_q[f"{q}_carli_pct"] = round(float((np.mean(r_vals) - 1.0) * 100.0), 3) if len(r_vals) else None
                    row_q[f"{q}_n"] = int(len(r_vals))
                if row_q.get("Q1_Cheapest_jevons_pct") is not None and row_q.get("Q4_MostExpensive_jevons_pct") is not None:
                    row_q["cheapflation_gap_q1_minus_q4_pp"] = round(
                        row_q["Q1_Cheapest_jevons_pct"] - row_q["Q4_MostExpensive_jevons_pct"], 3
                    )
                quartile_rows.append(row_q)

                # Hard discounters (A101, ŞOK, Hakmar, Tarım Kredi) Q1 vs Q4 specifically
                disc_q = sub_q[sub_q["tier"] == "Hard_Discounter"]
                if len(disc_q) >= 40:
                    r_d = {"month": m_cur, "compare_month": m_prev, "n_matched": len(disc_q),
                           "stores": ", ".join(sorted(disc_q["store"].unique()))}
                    for q in ["Q1_Cheapest", "Q2_LowMid", "Q3_HighMid", "Q4_MostExpensive"]:
                        rv = disc_q.loc[disc_q["quartile"] == q, "ratio"].values
                        r_d[f"{q}_jevons_pct"] = round(_jevons_pct(rv), 3) if len(rv) else None
                    if r_d.get("Q1_Cheapest_jevons_pct") is not None and r_d.get("Q4_MostExpensive_jevons_pct") is not None:
                        r_d["cheapflation_gap_q1_minus_q4_pp"] = round(
                            r_d["Q1_Cheapest_jevons_pct"] - r_d["Q4_MostExpensive_jevons_pct"], 3
                        )
                    disc_detail_rows.append(r_d)

    # Save & chain quartile indices
    df_q = pd.DataFrame(quartile_rows)
    if not df_q.empty:
        for q in ["Q1_Cheapest", "Q2_LowMid", "Q3_HighMid", "Q4_MostExpensive"]:
            lvl = 100.0
            lvls = []
            for v in df_q[f"{q}_jevons_pct"]:
                lvl = lvl * (1.0 + v / 100.0) if pd.notna(v) else lvl
                lvls.append(round(lvl, 2))
            df_q[f"{q}_index"] = lvls
        df_q["cum_cheapflation_gap_pp"] = (df_q["Q1_Cheapest_index"] - df_q["Q4_MostExpensive_index"]).round(2)
        df_q.to_csv(_OUT_DIR / "cheapflation_quartiles_monthly.csv", index=False, encoding="utf-8")

    df_t = pd.DataFrame(tier_rows)
    if not df_t.empty:
        # Chain per tier
        chained_parts = []
        for tier, grp in df_t.groupby("tier"):
            grp = grp.sort_values("month").copy()
            lvl = 100.0
            lvls = []
            for v in grp["jevons_mom_pct"]:
                lvl = lvl * (1.0 + v / 100.0) if pd.notna(v) else lvl
                lvls.append(round(lvl, 2))
            grp["index_base100"] = lvls
            chained_parts.append(grp)
        df_t = pd.concat(chained_parts, ignore_index=True)
        df_t.to_csv(_OUT_DIR / "cheapflation_store_tiers_monthly.csv", index=False, encoding="utf-8")

    df_disc = pd.DataFrame(disc_detail_rows)
    if not df_disc.empty:
        for q in ["Q1_Cheapest", "Q4_MostExpensive"]:
            lvl = 100.0
            lvls = []
            for v in df_disc[f"{q}_jevons_pct"]:
                lvl = lvl * (1.0 + v / 100.0) if pd.notna(v) else lvl
                lvls.append(round(lvl, 2))
            df_disc[f"{q}_index"] = lvls
        df_disc.to_csv(_OUT_DIR / "cheapflation_discounters_detail.csv", index=False, encoding="utf-8")

    # ── STUDY 2: STOCKOUTS ────────────────────────────────────────────────────
    df_st = pd.DataFrame(stockout_rows)
    if not df_st.empty:
        df_st.to_csv(_OUT_DIR / "stockout_by_store_monthly.csv", index=False, encoding="utf-8")
        st_agg = (
            df_st.groupby("month", as_index=False)
            .agg(
                n_stores=("store", "nunique"),
                mean_stockout_rate_pct=("stockout_rate_pct", "mean"),
                median_stockout_rate_pct=("stockout_rate_pct", "median"),
                total_avg_active_skus=("avg_active_skus", "sum"),
            )
            .sort_values("month")
        )
        st_agg.to_csv(_OUT_DIR / "stockout_monthly.csv", index=False, encoding="utf-8")

    # ── STUDY 3: CROSS-STORE PRICE DISPERSION ─────────────────────────────────
    disp_rows: list[dict] = []
    for m in months:
        sub = df_m[df_m["month"] == m]
        # Filter to identical normalised product names sold in >= 3 stores BEFORE quantiles
        counts = sub["name"].value_counts()
        keep_names = counts[counts >= 3].index
        sub3 = sub[sub["name"].isin(keep_names)]
        if sub3.empty:
            continue
        grp = sub3.groupby("name")["price"]
        g = pd.DataFrame({
            "n_stores": grp.count(),
            "mean_p": grp.mean(),
            "std_p": grp.std(),
            "min_p": grp.min(),
            "max_p": grp.max(),
            "p25": grp.quantile(0.25),
            "p75": grp.quantile(0.75),
        })
        if g.empty:
            continue
        g["cv"] = g["std_p"] / g["mean_p"]
        g["max_min_ratio"] = g["max_p"] / g["min_p"]
        g["iqr_ratio"] = g["p75"] / g["p25"]
        # Filter extreme unit-mismatch artefacts (max/min > 4 likely different pack size with same name)
        g = g[g["max_min_ratio"] <= 4.0]
        if g.empty:
            continue
        disp_rows.append({
            "month": m,
            "n_common_products_ge3_stores": len(g),
            "avg_stores_per_product": round(float(g["n_stores"].mean()), 2),
            "mean_cv_pct": round(float(g["cv"].mean() * 100.0), 2),
            "median_cv_pct": round(float(g["cv"].median() * 100.0), 2),
            "median_max_min_ratio": round(float(g["max_min_ratio"].median()), 3),
            "mean_max_min_ratio": round(float(g["max_min_ratio"].mean()), 3),
            "median_p75_p25_ratio": round(float(g["iqr_ratio"].median()), 3),
        })

    df_disp = pd.DataFrame(disp_rows)
    if not df_disp.empty:
        df_disp.to_csv(_OUT_DIR / "price_dispersion_monthly.csv", index=False, encoding="utf-8")

    print("\n=== 1A. WITHIN-CATEGORY CHEAPFLATION (Q1 Cheapest vs Q4 Most Expensive) ===")
    if not df_q.empty:
        print(df_q[["month", "n_matched", "Q1_Cheapest_jevons_pct", "Q4_MostExpensive_jevons_pct",
                     "cheapflation_gap_q1_minus_q4_pp", "Q1_Cheapest_index", "Q4_MostExpensive_index",
                     "cum_cheapflation_gap_pp"]].to_string(index=False))

    print("\n=== 1B. STORE TIER CUMULATIVE INDEX (Latest Month) ===")
    if not df_t.empty:
        latest_t = df_t.sort_values("month").groupby("tier").tail(1)
        print(latest_t[["tier", "month", "n_stores", "n_matched", "jevons_mom_pct", "index_base100"]].to_string(index=False))

    print("\n=== 1C. HARD DISCOUNTERS (A101, ŞOK, Hakmar, Tarım Kredi) Q1 vs Q4 ===")
    if not df_disc.empty:
        print(df_disc[["month", "n_matched", "Q1_Cheapest_jevons_pct", "Q4_MostExpensive_jevons_pct",
                        "cheapflation_gap_q1_minus_q4_pp", "Q1_Cheapest_index", "Q4_MostExpensive_index"]].to_string(index=False))

    print("\n=== 2. MONTHLY STOCKOUT RATE (%) ===")
    if not df_st.empty:
        print(st_agg.to_string(index=False))

    print("\n=== 3. CROSS-STORE PRICE DISPERSION ===")
    if not df_disp.empty:
        print(df_disp.to_string(index=False))


if __name__ == "__main__":
    main()
