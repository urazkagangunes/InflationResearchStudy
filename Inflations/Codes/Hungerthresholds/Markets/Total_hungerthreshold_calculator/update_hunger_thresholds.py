#!/usr/bin/env python3
"""
Calculates monthly Hunger Threshold ("Açlık Sınırı") across the 13 supermarkets
from InflationItems/Datas/01_Food/ for Jun 2026 – Dec 2026 (preserving existing
Feb 2026 – May 2026 rows from aggregate_detail.csv / aggregate_summary.csv, or
recomputing May 2026 – Dec 2026 if --recompute-may is passed).

Reuses each market's exact MATCH_RULES from its *_hungerthreshold.py script via
AST extraction so the methodology matches Feb–May 2026 exactly.
"""

from __future__ import annotations

import argparse
import ast
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[5]
FOOD_DATA_DIR = REPO_ROOT / "InflationItems" / "Datas" / "01_Food"
CODES_DIR = REPO_ROOT / "Inflations" / "Codes" / "Hungerthresholds" / "Markets"
DATAS_DIR = REPO_ROOT / "Inflations" / "Datas" / "HungerThresholds" / "Markets"
TOTAL_DIR = DATAS_DIR / "TotalResult"

FOOD_BASKET = [
    ("Dairy Products",      "Yogurt",                         "Kg",     59.7),
    ("Dairy Products",      "White Cheese",                   "Kg",      5.7),
    ("Meat and Protein",    "Cubed Meat / Lamb Meat",         "Kg",      4.6),
    ("Meat and Protein",    "Chicken",                        "Kg",     10.3),
    ("Meat and Protein",    "Fish",                           "Kg",      6.9),
    ("Meat and Protein",    "Eggs",                           "Piece", 120.0),
    ("Legumes",             "Chickpeas",                      "Kg",      1.8),
    ("Nuts and Seeds",      "Walnut / Hazelnut / Peanut",     "Kg",      2.7),
    ("Grains",              "Bread",                          "Kg",     18.0),
    ("Fruits",              "Banana",                         "Kg",     16.7),
    ("Fruits",              "Seasonal Fruit",                 "Kg",     12.9),
    ("Vegetables",          "Onion",                          "Kg",     18.0),
    ("Vegetables",          "Eggplant / Zucchini",            "Kg",     23.1),
    ("Vegetables",          "Other Vegetables",               "Kg",     11.8),
    ("Oils",                "Olive Oil",                      "Liter",   1.1),
    ("Other Food Products", "Grissini",                       "Kg",      2.1),
]

BASKET_QTY = {p: qty for _, p, _, qty in FOOD_BASKET}
BASKET_CAT = {p: cat for cat, p, _, _ in FOOD_BASKET}
REQUIRED_ITEMS = set(BASKET_QTY.keys())

MARKETS = [
    ("A101", "A101", "A101/a101_hungerthreshold.py"),
    ("Arden", "Arden", "Arden/arden_hungerthreshold.py"),
    ("Basdas", "Basdas", "Basdas/basdas_hungerthreshold.py"),
    ("Baskent", "Baskent", "Baskent/baskent_hungerthreshold.py"),
    ("CarrefourSA", "CarrefourSA", "CarrefourSA/carrefoursa_hungerthreshold.py"),
    ("Gurmar", "Gurmar", "Gurmar/gurmar_hungerthreshold.py"),
    ("Hapeloglu", "Hapeloglu", "Hapeloglu/hapeloglu_hungerthreshold.py"),
    ("Kale", "Kale", "Kale/kale_hungerthreshold.py"),
    ("Kim", "Kim", "Kim/kim_hungerthreshold.py"),
    ("Macrocenter", "Macrocenter", "Macrocenter/macrocenter_hungerthreshold.py"),
    ("Marketzade", "Marketzade", "Marketzade/marketzade_hungerthreshold.py"),
    ("Migros", "Migros", "Migros/migros_hungerthreshold.py"),
    ("Sozsanal", "SozSanal", "Sozsanal/sozsanal_hungerthreshold.py"),
]

MONTH_NAMES = {
    "2026-02": "Feb 2026",
    "2026-03": "Mar 2026",
    "2026-04": "Apr 2026",
    "2026-05": "May 2026",
    "2026-06": "Jun 2026",
    "2026-07": "Jul 2026",
    "2026-08": "Aug 2026",
    "2026-09": "Sep 2026",
    "2026-10": "Oct 2026",
    "2026-11": "Nov 2026",
    "2026-12": "Dec 2026",
}

ALL_MONTH_ORDER = [
    "Feb 2026", "Mar 2026", "Apr 2026", "May 2026",
    "Jun 2026", "Jul 2026", "Aug 2026", "Sep 2026",
    "Oct 2026", "Nov 2026", "Dec 2026",
]


def extract_match_rules(script_path: Path) -> dict:
    tree = ast.parse(script_path.read_text(encoding="utf-8", errors="replace"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "MATCH_RULES":
                    return ast.literal_eval(node.value)
    raise ValueError(f"MATCH_RULES not found in {script_path}")


def extract_date_from_filename(name: str) -> str | None:
    # ISO: 2026-12-24
    m = re.search(r"(2026)-(\d{2})-(\d{2})", name)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    # Kim style: products10-19.csv or products-02-23.csv
    m = re.search(r"products-?(\d{1,2})-(\d{1,2})\.csv$", name, re.IGNORECASE)
    if m:
        mo, dy = int(m.group(1)), int(m.group(2))
        if 1 <= mo <= 12 and 1 <= dy <= 31:
            return f"2026-{mo:02d}-{dy:02d}"
    return None


def parse_price(s) -> float:
    if pd.isna(s):
        return float("nan")
    s_str = str(s).replace("₺", "").replace("TL", "").strip()
    if "," in s_str and "." in s_str:
        # e.g. 1.295,00 -> 1295.00
        if s_str.rfind(",") > s_str.rfind("."):
            s_str = s_str.replace(".", "").replace(",", ".")
        else:
            s_str = s_str.replace(",", "")
    elif "," in s_str:
        s_str = s_str.replace(",", ".")
    try:
        v = float(s_str)
        return v if v > 0 else float("nan")
    except ValueError:
        return float("nan")


def extract_weight_g(name: str) -> float | None:
    upper = name.upper()
    # Handle Turkish thousands separator in grams, e.g. "1.000GR", "2.000 GR", "1,750 Gr"
    m_thou = re.search(r"\b(\d+)[.,](\d{3})\s*(G|GR)\b", upper)
    if m_thou:
        return float(int(m_thou.group(1)) * 1000 + int(m_thou.group(2)))
    m = re.search(r"(\d+[,.]?\d*)\s*(KG|G|GR)\b", upper)
    if m:
        v = float(m.group(1).replace(",", "."))
        return v * 1000 if m.group(2) == "KG" else v
    return None


def extract_volume_ml(name: str) -> float | None:
    m = re.search(r"(\d+[,.]?\d*)\s*(ML|L|LT)\b", name.upper())
    if m:
        v = float(m.group(1).replace(",", "."))
        return v * 1000 if m.group(2) in ("L", "LT") else v
    return None


def extract_piece_count(name: str) -> int | None:
    m = re.search(r"(\d+)['\u2019]?\s*(LU|Lİ|LI|ADET)\b", name, re.IGNORECASE)
    return int(m.group(1)) if m else None


def read_market_csv(csv_path: Path) -> pd.DataFrame | None:
    try:
        df = pd.read_csv(csv_path, on_bad_lines="skip")
    except Exception:
        return None
    if df.empty or len(df.columns) < 2:
        return None
    cols_lower = {c.strip().lower(): c for c in df.columns}
    name_col = cols_lower.get("product_name") or cols_lower.get("name") or df.columns[0]
    price_col = cols_lower.get("price") or df.columns[1]
    out = df[[name_col, price_col]].copy()
    out.columns = ["product_name", "price"]
    out["product_name"] = out["product_name"].astype(str)
    out["price_num"] = out["price"].apply(parse_price)
    out = out.dropna(subset=["price_num"])
    return out


EXTRA_EXCLUDES = {
    "Yogurt": ["Maya", "Mayası"],
    "Banana": ["Domuz"],
}


def compute_item_prices(df: pd.DataFrame, rule: dict, product_label: str = "") -> tuple[float, float, float, int]:
    keywords = rule.get("keywords", [])
    excludes = list(rule.get("exclude", [])) + EXTRA_EXCLUDES.get(product_label, [])
    unit = rule.get("unit", "kg")
    min_price_per_unit = rule.get("require_min_price_per_kg", 0)

    names_lower = df["product_name"].str.lower()
    mask = pd.Series(False, index=df.index)
    for kw in keywords:
        mask |= names_lower.str.contains(re.escape(kw.lower()), na=False)
    sub = df[mask]
    if sub.empty:
        return float("nan"), float("nan"), float("nan"), 0

    if excludes:
        sub_lower = sub["product_name"].str.lower()
        exc_mask = pd.Series(False, index=sub.index)
        for exc in excludes:
            exc_mask |= sub_lower.str.contains(re.escape(exc.lower()), na=False)
        sub = sub[~exc_mask]

    if sub.empty:
        return float("nan"), float("nan"), float("nan"), 0

    prices = []
    for name, price in zip(sub["product_name"], sub["price_num"]):
        if unit == "kg":
            w = extract_weight_g(name)
            per_u = price / (w / 1000.0) if w and w > 0 else price
            if per_u < min_price_per_unit:
                continue
            prices.append(per_u)
        elif unit == "ml_or_L":
            mp = re.search(r"(\d+)\s*[xX]\s*(\d+[,.]?\d*)\s*(ML|L|LT)", name.upper())
            if mp:
                count = int(mp.group(1))
                each = float(mp.group(2).replace(",", "."))
                v = count * each * (1000.0 if mp.group(3) in ("L", "LT") else 1.0)
            else:
                v = extract_volume_ml(name) or extract_weight_g(name)
            per_u = price / (v / 1000.0) if v and v > 0 else price
            prices.append(per_u)
        elif unit == "piece":
            cnt = extract_piece_count(name)
            prices.append(price / cnt if cnt and cnt > 0 else price)

    if not prices:
        return float("nan"), float("nan"), float("nan"), 0

    arr = np.array(prices, dtype=float)
    return float(np.mean(arr)), float(np.median(arr)), float(np.min(arr)), len(prices)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Print results without writing CSVs")
    parser.add_argument("--start-month", default="2026-06", help="First YYYY-MM to compute (default: 2026-06)")
    args = parser.parse_args()

    target_yms = [ym for ym in sorted(MONTH_NAMES.keys()) if ym >= args.start_month]
    print(f"Computing months: {', '.join(MONTH_NAMES[ym] for ym in target_yms)}")

    market_rows = []
    for display_name, food_folder, script_rel in MARKETS:
        rules = extract_match_rules(CODES_DIR / script_rel)
        store_dir = FOOD_DATA_DIR / food_folder
        if not store_dir.exists():
            continue

        # Pick the latest available CSV snapshot per month (matching the original scripts' end-of-month methodology)
        by_month: dict[str, list[tuple[str, Path]]] = defaultdict(list)
        for f in store_dir.glob("*.csv"):
            d = extract_date_from_filename(f.name)
            if d and d[:7] in target_yms:
                by_month[d[:7]].append((d, f))

        for ym in target_yms:
            if ym not in by_month:
                continue
            by_month[ym].sort(key=lambda x: x[0])
            snap_date, snap_path = by_month[ym][-1]
            df = read_market_csv(snap_path)
            if df is None or df.empty:
                continue

            canon_month = MONTH_NAMES[ym]
            for cat, prod, unit_lbl, qty in FOOD_BASKET:
                if prod not in rules:
                    continue
                avg_p, med_p, min_p, n_matched = compute_item_prices(df, rules[prod], prod)
                if n_matched > 0:
                    market_rows.append({
                        "market": display_name,
                        "month": canon_month,
                        "snapshot_date": snap_date,
                        "category": cat,
                        "product": prod,
                        "monthly_qty": qty,
                        "avg_unit_price_TRY": avg_p,
                        "median_unit_price_TRY": med_p,
                        "min_unit_price_TRY": min_p,
                        "n_matched": n_matched,
                    })

    new_mkt_df = pd.DataFrame(market_rows)
    if new_mkt_df.empty:
        raise RuntimeError("No market data computed for target months!")

    # Cross-market average per (month, product)
    agg = (
        new_mkt_df.groupby(["month", "category", "product", "monthly_qty"], as_index=False)
        .agg(
            avg_unit_price_TRY=("avg_unit_price_TRY", "mean"),
            median_unit_price_TRY=("median_unit_price_TRY", "mean"),
            min_unit_price_TRY=("min_unit_price_TRY", "mean"),
            n_markets=("market", "count"),
            market_list=("market", lambda s: ", ".join(sorted(set(s)))),
        )
    )
    agg["avg_monthly_cost_TRY"] = (agg["avg_unit_price_TRY"] * agg["monthly_qty"]).round(2)
    agg["median_monthly_cost_TRY"] = (agg["median_unit_price_TRY"] * agg["monthly_qty"]).round(2)
    agg["min_monthly_cost_TRY"] = (agg["min_unit_price_TRY"] * agg["monthly_qty"]).round(2)
    agg["avg_unit_price_TRY"] = agg["avg_unit_price_TRY"].round(2)
    agg["median_unit_price_TRY"] = agg["median_unit_price_TRY"].round(2)
    agg["min_unit_price_TRY"] = agg["min_unit_price_TRY"].round(2)

    detail_cols = [
        "month", "category", "product", "monthly_qty",
        "avg_unit_price_TRY", "avg_monthly_cost_TRY",
        "median_unit_price_TRY", "median_monthly_cost_TRY",
        "min_unit_price_TRY", "min_monthly_cost_TRY",
        "n_markets", "market_list",
    ]
    new_detail = agg[detail_cols].copy()

    # Load existing Feb–May aggregate_detail & summary
    existing_detail = pd.read_csv(TOTAL_DIR / "aggregate_detail.csv")
    existing_summary = pd.read_csv(TOTAL_DIR / "aggregate_summary.csv")

    target_month_names = {MONTH_NAMES[ym] for ym in target_yms}
    kept_detail = existing_detail[~existing_detail["month"].isin(target_month_names)].copy()
    kept_summary = existing_summary[~existing_summary["month"].isin(target_month_names)].copy()

    # Build summary rows for newly computed months
    new_sum_rows = []
    for ym in target_yms:
        m = MONTH_NAMES[ym]
        sub = new_detail[new_detail["month"] == m]
        priced = set(sub["product"])
        missing = sorted(REQUIRED_ITEMS - priced)
        n_avail = len(REQUIRED_ITEMS & priced)
        cov = round(n_avail / len(REQUIRED_ITEMS) * 100.0, 1)
        if not missing:
            avg_t = round(float(sub["avg_monthly_cost_TRY"].sum()), 2)
            med_t = round(float(sub["median_monthly_cost_TRY"].sum()), 2)
            min_t = round(float(sub["min_monthly_cost_TRY"].sum()), 2)
        else:
            avg_t = med_t = min_t = None
        new_sum_rows.append({
            "month": m,
            "avg_hunger_threshold_TRY": avg_t,
            "median_hunger_threshold_TRY": med_t,
            "min_hunger_threshold_TRY": min_t,
            "n_required_items": len(REQUIRED_ITEMS),
            "n_available_items": n_avail,
            "n_missing_items": len(missing),
            "missing_items": "; ".join(missing),
            "coverage_rate": cov,
        })

    new_summary = pd.DataFrame(new_sum_rows)
    combined_detail = pd.concat([kept_detail, new_detail], ignore_index=True)
    combined_summary = pd.concat([kept_summary, new_summary], ignore_index=True)

    month_rank = {m: i for i, m in enumerate(ALL_MONTH_ORDER)}
    combined_summary["_r"] = combined_summary["month"].map(month_rank)
    combined_summary = combined_summary.sort_values("_r").drop(columns="_r").reset_index(drop=True)

    combined_detail["_r"] = combined_detail["month"].map(month_rank)
    combined_detail = combined_detail.sort_values(["_r", "category", "product"]).drop(columns="_r").reset_index(drop=True)

    print("\n=== MONTHLY HUNGER THRESHOLD SUMMARY (Feb 2026 – Dec 2026) ===")
    print(combined_summary.to_string(index=False))

    if not args.dry_run:
        combined_detail.to_csv(TOTAL_DIR / "aggregate_detail.csv", index=False)
        combined_summary.to_csv(TOTAL_DIR / "aggregate_summary.csv", index=False)
        print(f"\nUpdated {TOTAL_DIR / 'aggregate_detail.csv'} ({len(combined_detail)} rows)")
        print(f"Updated {TOTAL_DIR / 'aggregate_summary.csv'} ({len(combined_summary)} rows)")


if __name__ == "__main__":
    main()
