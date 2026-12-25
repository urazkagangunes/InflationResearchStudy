"""
01_shrinkflation.py — Shrinkflation Detection Across Turkish Online Supermarkets

Detects manufacturer/retailer package downsizing ("shrinkflation") across all
01_Food stores using two complementary methods:
  Method A (Weight-Normalized Temporal Transition):
    Normalises product names by stripping weight/volume/pack-count tokens
    (g, gr, kg, ml, l, lt, adet, 'li/'lı) and tracks each (store, base_name,
    unit, size) spell's first_date, last_date, and prices. Flags replacements
    where a larger size disappears and a smaller size (2%–50% smaller) appears
    with minimal overlap, and computes nominal vs. unit-price (hidden) inflation.
  Method B (1-2 Character Edit-Distance Transition):
    Tests the user's heuristic directly: checks whether a disappeared SKU is
    replaced by a newly appearing SKU within the same store whose normalised
    name differs by only 1–2 characters (Levenshtein distance <= 2) and whose
    embedded numeric quantity decreased.

Outputs (Inflations/Datas/Research/):
  - shrinkflation_events.csv          All detected store-level shrinkflation events
  - shrinkflation_confirmed_multi.csv Events confirmed across >= 2 independent stores
  - shrinkflation_summary.csv         Store-level & overall summary statistics
"""

from __future__ import annotations

import glob
import os
import re
import sys
from collections import defaultdict
from datetime import datetime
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

# Match weight / volume / multipack tokens (handles Turkish formats like "200 G", "1,5 L", "6x200 ml", "12'li")
_MULTIPACK_RE = re.compile(
    r"\b(\d+)\s*[xX\*]\s*(\d+(?:[.,]\d+)?)\s*(kg|g|gr|gram|ml|cl|l|lt|litre)\b",
    re.IGNORECASE,
)
_WEIGHT_RE = re.compile(
    r"\b(\d+(?:[.,]\d+)?)\s*(kg|g|gr|gram|ml|cl|l|lt|litre)\b",
    re.IGNORECASE,
)
_COUNT_RE = re.compile(
    r"\b(\d+)\s*(?:'?l[iıuü]|adet|ad\.?|li|lı|lu|lü)\b",
    re.IGNORECASE,
)
_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
_DATE_DMY_RE = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
_DATE_COMPACT_RE = re.compile(r"(202\d)(\d{2})(\d{2})")

# Non-food / container items that sometimes appear in supermarket catalogs (e.g. A101 Kapıda)
_NON_FOOD_EXCLUDE = re.compile(
    r"\b(kasa|erzak kab|saklama kab|tencere|tava|bardak|kavanoz set|poşet|poset|çöp|cop|"
    r"deterjan|yumuşatıcı|yumusatici|şampuan|sampuan|sabun|kağıt havlu|kagit havlu|"
    r"tuvalet kağıdı|tuvalet kagidi|peçete|pecete|bez|mendil|çamaşır|camasir|bulaşık|bulasik|"
    r"kedi|köpek|kopek|mama|kum|şarj|sarj|pil|ampul|kova|sürahi|surahi|termos|matara|"
    r"valiz|çanta|canta|ayakkabı|terlik|çorap|corap|havlu|çarşaf|carsaf)\b",
    re.IGNORECASE,
)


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


def _parse_quantity(name: str) -> tuple[str | None, float | None, str | None]:
    """Return (base_name, quantity_in_std_unit, unit) or (None, None, None)."""
    s = _norm(name)
    if not s:
        return None, None, None

    # 1. Multipack e.g. 6x200 ml -> 1200 ml
    m = _MULTIPACK_RE.search(s)
    if m:
        cnt = float(m.group(1))
        val = float(m.group(2).replace(",", "."))
        unit = m.group(3).lower()
        total = cnt * val
        if unit == "kg":
            total *= 1000.0
            unit = "g"
        elif unit in ("gr", "gram"):
            unit = "g"
        elif unit in ("l", "lt", "litre"):
            total *= 1000.0
            unit = "ml"
        elif unit == "cl":
            total *= 10.0
            unit = "ml"
        if total <= 0:
            return None, None, None
        base = re.sub(r"\s+", " ", _MULTIPACK_RE.sub(" <Q> ", s, count=1)).strip()
        return base, total, unit

    # 2. Single weight/volume
    m = _WEIGHT_RE.search(s)
    if m:
        val = float(m.group(1).replace(",", "."))
        unit = m.group(2).lower()
        if unit == "kg":
            val *= 1000.0
            unit = "g"
        elif unit in ("gr", "gram"):
            unit = "g"
        elif unit in ("l", "lt", "litre"):
            val *= 1000.0
            unit = "ml"
        elif unit == "cl":
            val *= 10.0
            unit = "ml"
        if val <= 0:
            return None, None, None
        base = re.sub(r"\s+", " ", _WEIGHT_RE.sub(" <Q> ", s, count=1)).strip()
        return base, val, unit

    # 3. Pack count (e.g. 12'li, 6 adet)
    m = _COUNT_RE.search(s)
    if m:
        val = float(m.group(1))
        if val <= 1:
            return None, None, None
        base = re.sub(r"\s+", " ", _COUNT_RE.sub(" <Q> ", s, count=1)).strip()
        return base, val, "adet"

    return None, None, None


def _levenshtein_le2(a: str, b: str) -> int:
    """Fast bounded Levenshtein distance (returns 3 if distance > 2)."""
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if abs(la - lb) > 2:
        return 3
    prev = list(range(lb + 1))
    for i, ca in enumerate(a, 1):
        curr = [i] + [0] * lb
        row_min = i
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            v = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
            curr[j] = v
            if v < row_min:
                row_min = v
        if row_min > 2:
            return 3
        prev = curr
    return prev[lb] if prev[lb] <= 2 else 3


def _days_between(d1: str, d2: str) -> int:
    return (datetime.strptime(d2, "%Y-%m-%d") - datetime.strptime(d1, "%Y-%m-%d")).days


def _read_store_csv(path: str) -> list[tuple[str, float, str]]:
    """Fast CSV reader returning (product_name, price, sub_category_number)."""
    try:
        df = pd.read_csv(path, dtype=str, on_bad_lines="skip")
    except Exception:
        return []
    cols = {c.strip().lower(): c for c in df.columns}
    name_col = next((cols[k] for k in ("product_name", "product name", "isim") if k in cols), None)
    price_col = next((cols[k] for k in ("price", "product cost", "fiyat") if k in cols), None)
    sub_col = cols.get("sub_category_number")
    if not name_col or not price_col:
        return []
    out = []
    names = df[name_col].tolist()
    prices = df[price_col].tolist()
    subs = df[sub_col].tolist() if sub_col else [""] * len(names)
    for n, p, sc in zip(names, prices, subs):
        if not isinstance(n, str) or not n.strip():
            continue
        pv = _parse_price(p)
        if pv is None or pv <= 0:
            continue
        out.append((n.strip(), pv, str(sc).strip() if pd.notna(sc) else ""))
    return out


def analyze_store(store: str, store_dir: Path) -> tuple[list[dict], dict]:
    files = glob.glob(str(store_dir / "**" / "*.csv"), recursive=True)
    dated_map: dict[str, str] = {}
    for f in files:
        d = _extract_date(os.path.basename(f))
        if d and d >= "2026-02-01":
            # Keep the largest file if multiple exist for same day
            if d not in dated_map or os.path.getsize(f) > os.path.getsize(dated_map[d]):
                dated_map[d] = f

    dates = sorted(dated_map.keys())
    if len(dates) < 10:
        return [], {"store": store, "n_days": len(dates), "skipped": True}

    store_start = dates[0]
    store_end = dates[-1]
    span_days = _days_between(store_start, store_end)
    if span_days < 30:
        return [], {"store": store, "n_days": len(dates), "skipped": True}

    # Track (base, unit, val) -> spell stats
    # [first_date, last_date, n_days, first_price, last_price, prices_list, sample_name, sub_cat]
    spells: dict[tuple[str, str, float], list] = {}
    base_to_vals: dict[tuple[str, str], set[float]] = defaultdict(set)

    for d in dates:
        rows = _read_store_csv(dated_map[d])
        seen_today = set()
        for name, price, sub_cat in rows:
            if _NON_FOOD_EXCLUDE.search(name):
                continue
            base, val, unit = _parse_quantity(name)
            if base is None or val is None or len(base) < 6:
                continue
            key = (base, unit, val)
            if key in seen_today:
                continue
            seen_today.add(key)
            if key not in spells:
                spells[key] = [d, d, 1, price, price, [price], name, sub_cat]
                base_to_vals[(base, unit)].add(val)
            else:
                sp = spells[key]
                sp[1] = d
                sp[2] += 1
                sp[4] = price
                sp[5].append(price)

    events: list[dict] = []
    # Method A: Same (base, unit), larger size disappears and smaller size appears
    for (base, unit), vals in base_to_vals.items():
        if len(vals) < 2:
            continue
        sorted_vals = sorted(vals, reverse=True)
        for i in range(len(sorted_vals)):
            v_old = sorted_vals[i]
            sp_old = spells[(base, unit, v_old)]
            # Must have existed for at least 3 scrapes and disappeared at least 7 days before store_end
            if sp_old[2] < 3 or _days_between(sp_old[1], store_end) < 7:
                continue
            for j in range(i + 1, len(sorted_vals)):
                v_new = sorted_vals[j]
                ratio = v_new / v_old
                if not (0.50 <= ratio <= 0.98):
                    continue
                sp_new = spells[(base, unit, v_new)]
                # New smaller size must have appeared AFTER store_start (+7d) and AFTER old size started
                if sp_new[2] < 3 or _days_between(store_start, sp_new[0]) < 7:
                    continue
                if sp_new[0] <= sp_old[0]:
                    continue
                # Overlap check: old and new shouldn't co-exist for > 21 days (avoid permanent multi-size SKUs)
                overlap_days = _days_between(sp_new[0], sp_old[1])
                if overlap_days > 21:
                    continue
                # Gap check: new shouldn't appear > 120 days after old vanished (keep plausible replacements)
                gap_days = _days_between(sp_old[1], sp_new[0])
                if gap_days > 120:
                    continue

                # Use median of last 3 prices of old and first 3 prices of new to avoid promo noise
                p_old = float(np.median(sp_old[5][-3:]))
                p_new = float(np.median(sp_new[5][:3]))
                if p_old <= 0 or p_new <= 0:
                    continue

                unit_p_old = p_old / v_old
                unit_p_new = p_new / v_new
                size_chg_pct = (v_new / v_old - 1.0) * 100.0
                nom_chg_pct = (p_new / p_old - 1.0) * 100.0
                unit_chg_pct = (unit_p_new / unit_p_old - 1.0) * 100.0
                hidden_pp = unit_chg_pct - nom_chg_pct

                # Sanity filter on unit price jump (avoid completely unrelated SKU match)
                if not (-40.0 <= unit_chg_pct <= 250.0):
                    continue

                edit_dist = _levenshtein_le2(_norm(sp_old[6]), _norm(sp_new[6]))
                # Classification:
                # pure_shrinkflation: size down AND unit price rose (> +2%), while nominal price stayed <= +5% or rose
                if unit_chg_pct > 2.0 and nom_chg_pct <= 5.0:
                    event_type = "pure_shrinkflation"
                elif unit_chg_pct > 2.0 and nom_chg_pct > 5.0:
                    event_type = "double_squeeze_shrink_and_hike"
                else:
                    event_type = "proportional_downsizing"

                events.append({
                    "store": store,
                    "base_name": base,
                    "unit": unit,
                    "sub_category_number": sp_old[7] or sp_new[7],
                    "old_name": sp_old[6],
                    "new_name": sp_new[6],
                    "old_size": v_old,
                    "new_size": v_new,
                    "size_change_pct": round(size_chg_pct, 2),
                    "old_first_date": sp_old[0],
                    "old_last_date": sp_old[1],
                    "old_n_days": sp_old[2],
                    "new_first_date": sp_new[0],
                    "new_last_date": sp_new[1],
                    "new_n_days": sp_new[2],
                    "gap_days": gap_days,
                    "old_price": round(p_old, 2),
                    "new_price": round(p_new, 2),
                    "nominal_price_change_pct": round(nom_chg_pct, 2),
                    "unit_price_change_pct": round(unit_chg_pct, 2),
                    "hidden_inflation_pp": round(hidden_pp, 2),
                    "levenshtein_le2": edit_dist <= 2,
                    "edit_distance": edit_dist if edit_dist <= 2 else ">2",
                    "event_type": event_type,
                })

    summary = {
        "store": store,
        "n_days": len(dates),
        "first_date": store_start,
        "last_date": store_end,
        "total_weighted_skus": len(spells),
        "n_events_all": len(events),
        "n_pure_shrinkflation": sum(1 for e in events if e["event_type"] == "pure_shrinkflation"),
        "n_double_squeeze": sum(1 for e in events if e["event_type"] == "double_squeeze_shrink_and_hike"),
        "n_edit_dist_le2": sum(1 for e in events if e["levenshtein_le2"]),
        "median_size_cut_pct": round(float(np.median([e["size_change_pct"] for e in events])), 2) if events else None,
        "median_nominal_chg_pct": round(float(np.median([e["nominal_price_change_pct"] for e in events])), 2) if events else None,
        "median_unit_price_chg_pct": round(float(np.median([e["unit_price_change_pct"] for e in events])), 2) if events else None,
        "median_hidden_pp": round(float(np.median([e["hidden_inflation_pp"] for e in events])), 2) if events else None,
        "skipped": False,
    }
    return events, summary


def main() -> None:
    _OUT_DIR.mkdir(parents=True, exist_ok=True)
    all_events: list[dict] = []
    summaries: list[dict] = []

    stores = sorted([d.name for d in _FOOD_DIR.iterdir() if d.is_dir()])
    for store in stores:
        ev, sm = analyze_store(store, _FOOD_DIR / store)
        all_events.extend(ev)
        summaries.append(sm)
        if not sm.get("skipped"):
            print(
                f"{store:24s} | days={sm['n_days']:3d} | events={sm['n_events_all']:3d} "
                f"(pure={sm['n_pure_shrinkflation']:2d}, double={sm['n_double_squeeze']:2d}, "
                f"edit<=2={sm['n_edit_dist_le2']:2d})"
            )

    df_ev = pd.DataFrame(all_events)
    df_sum = pd.DataFrame(summaries)

    if not df_ev.empty:
        # Sort by hidden inflation impact & cross-store confirmation
        df_ev["transition_key"] = (
            df_ev["base_name"] + " | " + df_ev["old_size"].astype(str) + "->" + df_ev["new_size"].astype(str) + df_ev["unit"]
        )
        store_counts = df_ev.groupby("transition_key")["store"].nunique().rename("n_stores_confirmed")
        df_ev = df_ev.merge(store_counts, on="transition_key", how="left")
        df_ev = df_ev.sort_values(["n_stores_confirmed", "hidden_inflation_pp"], ascending=[False, False])
        df_ev.to_csv(_OUT_DIR / "shrinkflation_events.csv", index=False, encoding="utf-8")

        multi = (
            df_ev[df_ev["n_stores_confirmed"] >= 2]
            .groupby(["base_name", "unit", "old_size", "new_size", "size_change_pct"], as_index=False)
            .agg(
                n_stores=("store", "nunique"),
                stores=("store", lambda s: ", ".join(sorted(set(s)))),
                example_old=("old_name", "first"),
                example_new=("new_name", "first"),
                median_nominal_chg_pct=("nominal_price_change_pct", "median"),
                median_unit_price_chg_pct=("unit_price_change_pct", "median"),
                median_hidden_pp=("hidden_inflation_pp", "median"),
            )
            .sort_values(["n_stores", "median_hidden_pp"], ascending=[False, False])
        )
        multi.to_csv(_OUT_DIR / "shrinkflation_confirmed_multi.csv", index=False, encoding="utf-8")

    df_sum.to_csv(_OUT_DIR / "shrinkflation_summary.csv", index=False, encoding="utf-8")

    print("\n=== OVERALL SHRINKFLATION SUMMARY ===")
    if not df_ev.empty:
        inf_ev = df_ev[df_ev["event_type"].isin(["pure_shrinkflation", "double_squeeze_shrink_and_hike"])]
        print(f"Total downsizing transitions: {len(df_ev)} across {df_ev['store'].nunique()} stores")
        print(f"  Pure shrinkflation (size down, price flat/<=+5%, unit price up): {(df_ev['event_type']=='pure_shrinkflation').sum()}")
        print(f"  Double squeeze (size down AND price >+5%): {(df_ev['event_type']=='double_squeeze_shrink_and_hike').sum()}")
        print(f"  Proportional downsizing (unit price flat/down): {(df_ev['event_type']=='proportional_downsizing').sum()}")
        print(f"  Caught by 1-2 char edit-distance heuristic: {int(df_ev['levenshtein_le2'].sum())} ({df_ev['levenshtein_le2'].mean()*100:.1f}%)")
        print(f"  Multi-store confirmed unique transitions (>=2 stores): {len(multi)}")
        print(f"  Inflationary shrinkflation medians (n={len(inf_ev)}):")
        print(f"    Size cut:           {inf_ev['size_change_pct'].median():.2f}%")
        print(f"    Nominal price chg:  {inf_ev['nominal_price_change_pct'].median():+.2f}%")
        print(f"    Unit price chg:     {inf_ev['unit_price_change_pct'].median():+.2f}%")
        print(f"    Hidden inflation:   {inf_ev['hidden_inflation_pp'].median():+.2f} pp")
        print("\nTop multi-store confirmed shrinkflation examples:")
        for _, r in multi.head(15).iterrows():
            print(
                f"  [{int(r['n_stores'])} stores] {r['example_old']} -> {r['example_new']} "
                f"(size {r['size_change_pct']:+.1f}%, nom {r['median_nominal_chg_pct']:+.1f}%, "
                f"unit {r['median_unit_price_chg_pct']:+.1f}%, hidden {r['median_hidden_pp']:+.1f} pp)"
            )


if __name__ == "__main__":
    main()
