"""
05_skimpflation.py — Skimpflation (Quality & Ingredient Downgrade) Detection in Turkish Food Retail

Detects two complementary dimensions of skimpflation across 01_Food supermarkets (Feb–Dec 2026):
  1. Direct SKU Quality Downgrade Transitions (within the same store):
     a) Percentage-content downgrade in product names (e.g., %70 kakao -> %55 kakao,
        %3 yagli -> %1.5 yagli, %100 -> %50).
     b) Ply/layer downgrade (e.g., 3 katli -> 2 katli, 4 katli -> 3 katli).
     c) Named ingredient/tier downgrade on the same base product:
        - tam yagli -> yarim yagli / az yagli
        - kasar peynir -> tost peynir / eritme peynir
        - sizma -> riviera
        - tereyagli -> bitkisel yagli / margarinli
        - %100 meyve suyu -> nektar / meyveli icecek
        - dana -> pilic / hindi / karisik
  2. Monthly Assortment Quality-Mix Drift (Feb–Dec 2026):
     Tracks whether the share of lower-tier/reformulated substitutes (e.g., "tost peyniri /
     eritme" vs "kasar", "nektar / meyveli icecek" vs "%100 meyve suyu", "yarim/az yagli"
     vs "tam yagli", "pilic/hindi" vs "dana" in processed meats) expanded over time, AND
     compares their price trajectories.

Outputs (Inflations/Datas/Research/):
  - skimpflation_transitions.csv
  - skimpflation_assortment_drift.csv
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

_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
_DATE_DMY_RE = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
_DATE_COMPACT_RE = re.compile(r"(202\d)(\d{2})(\d{2})")

_PCT_RE = re.compile(r"%\s*(\d+(?:[.,]\d+)?)|(\d+(?:[.,]\d+)?)\s*%")
_PLY_RE = re.compile(r"\b([234])\s*katl[iı]\b", re.IGNORECASE)

# Quality downgrade pairs: (dimension, high_token, low_token)
_QUALITY_PAIRS = [
    ("fat_content", "tam yagli", "yarim yagli"),
    ("fat_content", "tam yagli", "az yagli"),
    ("cheese_tier", "kasar peynir", "tost peynir"),
    ("cheese_tier", "kasar peynir", "eritme peynir"),
    ("olive_oil_tier", "sizma", "riviera"),
    ("butter_vs_veg", "tereyagli", "bitkisel yagli"),
    ("juice_tier", "%100", "nektar"),
    ("meat_tier", "dana", "pilic"),
    ("meat_tier", "dana", "hindi"),
]

# Major stores with long Feb-Dec 2026 history
_STORES = [
    "Gurmar", "Migros", "A101", "CarrefourSA", "Macrocenter",
    "Basdas", "Baskent", "Hapeloglu", "Kale", "Marketzade", "sok_market",
]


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


def _days_between(d1: str, d2: str) -> int:
    return (datetime.strptime(d2, "%Y-%m-%d") - datetime.strptime(d1, "%Y-%m-%d")).days


def _read_csv_pairs(path: str) -> list[tuple[str, str, float]]:
    try:
        df = pd.read_csv(path, dtype=str, on_bad_lines="skip")
    except Exception:
        return []
    cols = {c.strip().lower(): c for c in df.columns}
    name_col = next((cols[k] for k in ("product_name", "product name", "isim") if k in cols), None)
    price_col = next((cols[k] for k in ("price", "product cost", "fiyat") if k in cols), None)
    if not name_col or not price_col:
        return []
    out = []
    for n, p in zip(df[name_col].tolist(), df[price_col].tolist()):
        if not isinstance(n, str) or not n.strip():
            continue
        pv = _parse_price(p)
        if pv is not None and pv > 0:
            out.append((n.strip(), _norm(n), pv))
    return out


def main() -> None:
    _OUT_DIR.mkdir(parents=True, exist_ok=True)
    transitions: list[dict] = []
    # Monthly assortment quality counters: month -> category -> {high: set, low: set, high_prices: list, low_prices: list}
    drift = defaultdict(lambda: {
        "cheese_kasar": [], "cheese_tost_eritme": [],
        "dairy_tam_yagli": [], "dairy_yarim_az_yagli": [],
        "meat_dana_sausage": [], "meat_pilic_hindi_sausage": [],
        "juice_100": [], "juice_nektar": [],
        "oil_sizma": [], "oil_riviera": [],
    })

    for store in _STORES:
        sdir = _FOOD_DIR / store
        if not sdir.exists():
            continue
        files = glob.glob(str(sdir / "**" / "*.csv"), recursive=True)
        dated_map: dict[str, str] = {}
        for f in files:
            d = _extract_date(os.path.basename(f))
            if d and "2026-02-01" <= d <= "2026-12-24":
                if d not in dated_map or os.path.getsize(f) > os.path.getsize(dated_map[d]):
                    dated_map[d] = f
        dates = sorted(dated_map.keys())
        if len(dates) < 15:
            continue

        store_start, store_end = dates[0], dates[-1]
        # Track spells for: (1) pct-content items, (2) ply items, (3) quality-pair items
        pct_spells: dict[tuple[str, float], list] = {}
        pct_bases: dict[str, set[float]] = defaultdict(set)
        ply_spells: dict[tuple[str, int], list] = {}
        ply_bases: dict[str, set[int]] = defaultdict(set)
        tier_spells: dict[tuple[str, str, str], list] = {}  # (dim, base, tier_side) -> spell
        tier_bases: dict[tuple[str, str], set[str]] = defaultdict(set)

        # Sample up to 4 days/month for drift, and all dates (up to every 3rd day for speed) for spells
        step = max(1, len(dates) // 80)
        sampled_dates = sorted(set([dates[0], dates[-1]] + dates[::step]))
        seen_month_store = set()

        for d in sampled_dates:
            m = d[:7]
            do_drift = (m, store) not in seen_month_store
            if do_drift:
                seen_month_store.add((m, store))
            rows = _read_csv_pairs(dated_map[d])
            for raw_n, nn, price in rows:
                # 1. Assortment drift (once per store-month)
                if do_drift:
                    if "kasar" in nn and "peynir" in nn and "tost" not in nn and "eritme" not in nn:
                        drift[m]["cheese_kasar"].append(price)
                    elif ("tost peynir" in nn or "eritme peynir" in nn):
                        drift[m]["cheese_tost_eritme"].append(price)
                    if ("sut" in nn or "yogurt" in nn or "peynir" in nn):
                        if "tam yagli" in nn:
                            drift[m]["dairy_tam_yagli"].append(price)
                        elif "yarim yagli" in nn or "az yagli" in nn:
                            drift[m]["dairy_yarim_az_yagli"].append(price)
                    if any(w in nn for w in ("sucuk", "salam", "sosis")):
                        if "dana" in nn and "pilic" not in nn and "hindi" not in nn:
                            drift[m]["meat_dana_sausage"].append(price)
                        elif "pilic" in nn or "hindi" in nn:
                            drift[m]["meat_pilic_hindi_sausage"].append(price)
                    if "meyve" in nn or "nektar" in nn or "portakal" in nn or "visne" in nn or "seftali" in nn:
                        if "%100" in nn or "100%" in nn:
                            drift[m]["juice_100"].append(price)
                        elif "nektar" in nn:
                            drift[m]["juice_nektar"].append(price)
                    if "zeytinyag" in nn:
                        if "sizma" in nn:
                            drift[m]["oil_sizma"].append(price)
                        elif "riviera" in nn:
                            drift[m]["oil_riviera"].append(price)

                # 2. Percentage content spells
                mp = _PCT_RE.search(nn)
                if mp:
                    val_s = mp.group(1) or mp.group(2)
                    val = float(val_s.replace(",", "."))
                    if 1.0 <= val <= 100.0:
                        base = re.sub(r"\s+", " ", _PCT_RE.sub(" <PCT> ", nn, count=1)).strip()
                        if len(base) >= 8:
                            k = (base, val)
                            if k not in pct_spells:
                                pct_spells[k] = [d, d, 1, [price], raw_n]
                                pct_bases[base].add(val)
                            else:
                                pct_spells[k][1] = d
                                pct_spells[k][2] += 1
                                pct_spells[k][3].append(price)

                # 3. Ply spells
                mply = _PLY_RE.search(nn)
                if mply:
                    ply = int(mply.group(1))
                    base = re.sub(r"\s+", " ", _PLY_RE.sub(" <PLY> ", nn, count=1)).strip()
                    if len(base) >= 8:
                        k = (base, ply)
                        if k not in ply_spells:
                            ply_spells[k] = [d, d, 1, [price], raw_n]
                            ply_bases[base].add(ply)
                        else:
                            ply_spells[k][1] = d
                            ply_spells[k][2] += 1
                            ply_spells[k][3].append(price)

                # 4. Named quality-tier pairs
                for dim, hi_tok, lo_tok in _QUALITY_PAIRS:
                    if hi_tok in nn:
                        base = re.sub(r"\s+", " ", nn.replace(hi_tok, " <TIER> ", 1)).strip()
                        if len(base) >= 8:
                            k = (dim, base, "high")
                            if k not in tier_spells:
                                tier_spells[k] = [d, d, 1, [price], raw_n, hi_tok]
                                tier_bases[(dim, base)].add("high")
                            else:
                                tier_spells[k][1] = d
                                tier_spells[k][2] += 1
                                tier_spells[k][3].append(price)
                    elif lo_tok in nn:
                        base = re.sub(r"\s+", " ", nn.replace(lo_tok, " <TIER> ", 1)).strip()
                        if len(base) >= 8:
                            k = (dim, base, "low")
                            if k not in tier_spells:
                                tier_spells[k] = [d, d, 1, [price], raw_n, lo_tok]
                                tier_bases[(dim, base)].add("low")
                            else:
                                tier_spells[k][1] = d
                                tier_spells[k][2] += 1
                                tier_spells[k][3].append(price)

        # Evaluate pct transitions
        for base, vals in pct_bases.items():
            if len(vals) < 2:
                continue
            sv = sorted(vals, reverse=True)
            for i in range(len(sv)):
                for j in range(i + 1, len(sv)):
                    v_old, v_new = sv[i], sv[j]
                    sp_o = pct_spells[(base, v_old)]
                    sp_n = pct_spells[(base, v_new)]
                    if sp_o[2] < 2 or sp_n[2] < 2:
                        continue
                    if _days_between(sp_o[1], store_end) < 7 or _days_between(store_start, sp_n[0]) < 7:
                        continue
                    if sp_n[0] <= sp_o[0] or _days_between(sp_n[0], sp_o[1]) > 21:
                        continue
                    p_o, p_n = float(np.median(sp_o[3][-3:])), float(np.median(sp_n[3][:3]))
                    transitions.append({
                        "store": store, "type": "pct_content_downgrade", "dimension": "percent_content",
                        "old_name": sp_o[4], "new_name": sp_n[4],
                        "old_attr": f"{v_old}%", "new_attr": f"{v_new}%",
                        "old_last_date": sp_o[1], "new_first_date": sp_n[0],
                        "old_price": round(p_o, 2), "new_price": round(p_n, 2),
                        "price_change_pct": round((p_n / p_o - 1.0) * 100.0, 2),
                    })

        # Evaluate ply transitions
        for base, vals in ply_bases.items():
            if len(vals) < 2:
                continue
            sv = sorted(vals, reverse=True)
            for i in range(len(sv)):
                for j in range(i + 1, len(sv)):
                    v_old, v_new = sv[i], sv[j]
                    sp_o = ply_spells[(base, v_old)]
                    sp_n = ply_spells[(base, v_new)]
                    if sp_o[2] < 2 or sp_n[2] < 2:
                        continue
                    if _days_between(sp_o[1], store_end) < 7 or _days_between(store_start, sp_n[0]) < 7:
                        continue
                    if sp_n[0] <= sp_o[0] or _days_between(sp_n[0], sp_o[1]) > 21:
                        continue
                    p_o, p_n = float(np.median(sp_o[3][-3:])), float(np.median(sp_n[3][:3]))
                    transitions.append({
                        "store": store, "type": "ply_downgrade", "dimension": "paper_ply",
                        "old_name": sp_o[4], "new_name": sp_n[4],
                        "old_attr": f"{v_old} katli", "new_attr": f"{v_new} katli",
                        "old_last_date": sp_o[1], "new_first_date": sp_n[0],
                        "old_price": round(p_o, 2), "new_price": round(p_n, 2),
                        "price_change_pct": round((p_n / p_o - 1.0) * 100.0, 2),
                    })

        # Evaluate named quality-tier transitions
        for (dim, base), sides in tier_bases.items():
            if sides != {"high", "low"}:
                continue
            sp_o = tier_spells[(dim, base, "high")]
            sp_n = tier_spells[(dim, base, "low")]
            if sp_o[2] < 2 or sp_n[2] < 2:
                continue
            if _days_between(sp_o[1], store_end) < 7 or _days_between(store_start, sp_n[0]) < 7:
                continue
            if sp_n[0] <= sp_o[0] or _days_between(sp_n[0], sp_o[1]) > 21:
                continue
            p_o, p_n = float(np.median(sp_o[3][-3:])), float(np.median(sp_n[3][:3]))
            transitions.append({
                "store": store, "type": "ingredient_tier_downgrade", "dimension": dim,
                "old_name": sp_o[4], "new_name": sp_n[4],
                "old_attr": sp_o[5], "new_attr": sp_n[5],
                "old_last_date": sp_o[1], "new_first_date": sp_n[0],
                "old_price": round(p_o, 2), "new_price": round(p_n, 2),
                "price_change_pct": round((p_n / p_o - 1.0) * 100.0, 2),
            })

    df_tr = pd.DataFrame(transitions)
    df_tr.to_csv(_OUT_DIR / "skimpflation_transitions.csv", index=False, encoding="utf-8")

    # Assortment drift table
    drift_rows = []
    for m in sorted(drift.keys()):
        d = drift[m]
        def _share(lo_k, hi_k):
            lo, hi = len(d[lo_k]), len(d[hi_k])
            return round(lo / (lo + hi) * 100.0, 2) if (lo + hi) > 0 else None
        drift_rows.append({
            "month": m,
            "tost_eritme_share_of_cheese_pct": _share("cheese_tost_eritme", "cheese_kasar"),
            "n_kasar": len(d["cheese_kasar"]), "n_tost_eritme": len(d["cheese_tost_eritme"]),
            "lowfat_share_of_dairy_pct": _share("dairy_yarim_az_yagli", "dairy_tam_yagli"),
            "pilic_hindi_share_of_deli_pct": _share("meat_pilic_hindi_sausage", "meat_dana_sausage"),
            "nektar_share_of_juice_pct": _share("juice_nektar", "juice_100"),
            "riviera_share_of_oliveoil_pct": _share("oil_riviera", "oil_sizma"),
        })
    df_dr = pd.DataFrame(drift_rows)
    df_dr.to_csv(_OUT_DIR / "skimpflation_assortment_drift.csv", index=False, encoding="utf-8")

    print(f"=== SKIMPFLATION DIRECT TRANSITIONS: {len(df_tr)} ===")
    if not df_tr.empty:
        print(df_tr.groupby(["type", "dimension"]).size().to_string())
        print("\nTop examples (where price stayed flat or increased despite quality downgrade):")
        flat_up = df_tr[df_tr["price_change_pct"] >= -5.0].sort_values("price_change_pct", ascending=False)
        for _, r in flat_up.head(15).iterrows():
            print(f"  [{r['store']}|{r['dimension']}] {r['old_name']} (₺{r['old_price']}) -> {r['new_name']} (₺{r['new_price']}, {r['price_change_pct']:+.1f}%)")

    print("\n=== SKIMPFLATION ASSORTMENT QUALITY-MIX DRIFT (Feb–Dec 2026) ===")
    print(df_dr.to_string(index=False))


if __name__ == "__main__":
    main()
