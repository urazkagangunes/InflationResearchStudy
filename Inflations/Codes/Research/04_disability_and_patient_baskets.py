"""
04_disability_and_patient_baskets.py — Special-Diet Hunger Thresholds & Disability/Patient Inflation

Computes:
  Part A — Special-Diet Food Hunger Thresholds (Feb–Dec 2026, monthly across major 01_Food chains):
    1. Standard Baseline (16-item basket from Hungerthresholds)
    2. Celiac Disease / Gluten-Free Basket (substituting bread & grissini with gluten-free SKUs)
    3. Diabetes / Low-GI Basket (whole-wheat/rye bread, sugar-free snacks, low-GI fruits)
    4. Lactose-Intolerant Basket (lactose-free yogurt & cheese substitutions)
    Outputs monthly cost (TRY), cost premium vs. standard ("Celiac/Diabetic/Lactose Tax" %),
    and MoM / cumulative food inflation for each profile.

  Part B — Disability & Chronic Patient Medical/Assistive Inflation (06_Health, Oct–Dec 2026):
    Tracks Jevons & Carli inflation and median basket prices across:
      - Poylin & Medikalcim (wheelchairs, mobility aids)
      - Baymedikal (hospital beds, home-care medical equipment)
      - Fizyoterapistimiz (rehabilitation / physiotherapy sessions)
      - Selcukecza (~5,600 pharmaceutical SKUs)
      - SgkKatilimPayi (public hospital co-payments)
      - GozumOptik & LensMarket (optical frames & lenses)

  Part C — Reweighted CPI for Disabled & Chronic-Illness Households (Feb–Dec 2026):
    Applies literature-grounded expenditure weights (Zaidi & Burchardt; NDI; TURKSTAT HBS)
    to the repository's official monthly COICOP division inflation rates in
    `Inflations/Datas/Final_Reports/turkey_cpi_monthly.csv`.

Outputs (Inflations/Datas/Research/):
  - special_diet_hunger_thresholds.csv
  - special_diet_item_prices.csv
  - disability_health_inflation.csv
  - disability_patient_reweighted_cpi.csv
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
_HEALTH_DIR = _PROJECT_ROOT / "InflationItems" / "Datas" / "06_Health"
_FINAL_REPORTS = _PROJECT_ROOT / "Inflations" / "Datas" / "Final_Reports"
_OUT_DIR = _PROJECT_ROOT / "Inflations" / "Datas" / "Research"

_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
_DATE_DMY_RE = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")
_DATE_COMPACT_RE = re.compile(r"(202\d)(\d{2})(\d{2})")

_WEIGHT_G_RE = re.compile(r"\b(\d+(?:[.,]\d+)?)\s*(kg|g|gr|gram)\b", re.IGNORECASE)
_VOL_ML_RE = re.compile(r"\b(\d+(?:[.,]\d+)?)\s*(ml|cl|l|lt|litre)\b", re.IGNORECASE)
_PIECE_RE = re.compile(r"\b(\d+)\s*(?:'?l[iıuü]|adet|ad\.?|li|lı|lu|lü)\b", re.IGNORECASE)

# Major supermarkets with deep Feb-Dec 2026 coverage & special-diet assortments
_DIET_STORES = [
    "Migros", "CarrefourSA", "A101", "Gurmar", "Macrocenter",
    "Basdas", "Baskent", "Hapeloglu", "Kale", "Marketzade", "sok_market",
]

# Standard 16-item monthly quantities (from Hungerthresholds methodology)
_BASE_BASKET = {
    "Yogurt": ("kg", 59.7),
    "White_Cheese": ("kg", 5.7),
    "Red_Meat": ("kg", 4.6),
    "Chicken": ("kg", 10.3),
    "Fish": ("kg", 6.9),
    "Eggs": ("piece", 120.0),
    "Chickpeas": ("kg", 1.8),
    "Nuts": ("kg", 2.7),
    "Bread": ("kg", 18.0),
    "Banana": ("kg", 16.7),
    "Seasonal_Fruit": ("kg", 12.9),
    "Onion": ("kg", 18.0),
    "Eggplant_Zucchini": ("kg", 23.1),
    "Green_Beans": ("kg", 11.8),
    "Olive_Oil": ("liter", 1.1),
    "Grissini": ("kg", 2.1),
}

# Match rules (normalised lowercase ASCII via _norm)
_RULES = {
    # --- Standard items ---
    "Yogurt": (["yogurt"], ["meyveli", "organik", "suzme", "probiyotik", "laktozsuz", "cilek", "aromali", "quark", "cips", "kedi", "kopek", "puding", "meze", "mama", "yogurtlu", "maya", "protein", "kefir"], "kg", (25, 350)),
    "White_Cheese": (["beyaz peynir", "taze peynir", "klasik peynir"], ["laktozsuz", "surulebilir", "kasar", "lor", "tulum", "keci", "koyun", "tuzsuz"], "kg", (100, 1200)),
    "Red_Meat": (["kusbasi"], ["doner", "kofte", "kedi", "kopek", "kiyma", "hazir", "kavurma", "sucuk", "sosis", "pilic", "tavuk"], "kg", (300, 2000)),
    "Chicken": (["tavuk", "pilic"], ["doner", "nugget", "sinitzel", "kofte", "kroket", "citir", "kedi", "kopek", "mama", "sucuk", "sosis", "fume", "ciger", "noodle", "bulyon", "salam", "cips", "corba", "jambon", "yumurta", "konserve"], "kg", (60, 600)),
    "Fish": (["hamsi", "levrek", "somon", "cupra"], ["fume", "konserve", "kedi", "kopek", "mama", "sos", "kraker", "cikolata", "ton", "kofte", "yem", "kolonya", "cips"], "kg", (100, 2000)),
    "Eggs": (["yumurta"], ["organik", "bildircin", "toz", "seker", "cikolata", "surpriz", "kinder", "makarna", "sunger", "kavanoz"], "piece", (2.0, 25.0)),
    "Chickpeas": (["nohut"], ["konserve", "cips", "cerez", "pilav", "haslanmis", "unu", "patlagi", "eriste", "hazir", "salata"], "kg", (35, 300)),
    "Nuts": (["yer fistigi", "findik ici", "cig findik", "ceviz ici", "ic ceviz"], ["ezmesi", "kremasi", "cikolata", "cips", "soslu", "aromali", "helva", "granola", "puding", "gofret", "biskuvi", "bar", "kek", "kurabiye", "lokum"], "kg", (120, 1800)),
    "Bread": (["ekmek"], ["hamburger", "sandvic", "tost", "lavas", "tortilla", "yufka", "wasa", "gevrek", "kirinti", "cubuk", "sekersiz", "kizarmis", "grissini", "ekmekli", "makine", "un", "bicak", "tepsi", "kadayif", "tatli", "sepet", "glutensiz", "tam bugday", "cavdar"], "kg", (25, 300)),
    "Banana": (["muz"], ["cips", "kurutulmus", "cikolata", "sut", "puding", "gofret", "biskuvi", "kek", "bar", "icecek", "kefir", "kahve", "mama", "helva", "granola", "krema", "pure", "muzlu", "bebek", "sakiz", "pasta", "dondurma", "domuz", "omuz", "smoothie"], "kg", (35, 300)),
    "Seasonal_Fruit": (["elma", "portakal", "mandalina", "armut", "ayva", "nar", "uzum", "cilek", "seftali", "kayisi", "kiraz", "kivi"], ["suyu", "nektar", "gazoz", "icecek", "cay", "kahve", "kefir", "ml", "lt", "sut", "yogurt", "peynir", "salam", "sucuk", "cikolata", "seker", "recel", "marmelat", "gofret", "biskuvi", "kurabiye", "kek", "bar", "puding", "dondurma", "helva", "lokum", "sakiz", "granola", "sirke", "sos", "deterjan", "sabun", "sampuan", "cips", "mama", "konserve", "kuru", "kurutulmus", "eksi", "yag", "smoothie", "krem", "dis", "kagit", "havlu"], "kg", (20, 300)),
    "Onion": (["sogan"], ["taze", "pirasa", "toz", "pul", "sarimsak", "halka", "cips", "kizartilmis", "kurutulmus", "aromali", "kraker", "citir", "cerez", "tursu", "lahmacun", "peynir", "baharat", "krema"], "kg", (8, 120)),
    "Eggplant_Zucchini": (["patlican", "kabak"], ["konserve", "tursu", "tatli", "dondurulmus", "cekirdek", "dolma", "salata", "borek", "sabun", "yag", "mama", "granola", "bar", "koz", "kuru", "kizartma", "ezme", "corba", "meze", "lifi", "banyo", "mucver", "recel", "soslu"], "kg", (15, 250)),
    "Green_Beans": (["taze fasulye", "fasulye ayse", "fasulye cali", "domates", "salatalik", "biber"], ["konserve", "dondurulmus", "salca", "sos", "ketcap", "corba", "kurutulmus", "kuru", "cips", "kraker", "tursu", "pul", "toz", "karabiber", "kirmizi biber", "zeytinyag", "sabun", "krem", "mama"], "kg", (15, 250)),
    "Olive_Oil": (["zeytinyag"], ["sabun", "krem", "sampuan", "losyon", "dus", "bakim", "sac", "vucut", "bebek", "ton", "sardalya", "yaprak", "sarma", "dolma", "enginar", "fasulye", "barbunya", "meze", "makarna", "kraker", "cips", "zeytin ezme", "siyah zeytin", "yesil zeytin"], "liter", (150, 1500)),
    "Grissini": (["grissini", "galeta"], ["glutensiz", "unu", "un", "harc", "kaplama", "pane", "sekersiz"], "kg", (60, 800)),

    # --- Special-diet substitution items ---
    "GF_Bread_Flour": (["glutensiz ekmek", "glutensiz un", "glutensiz tost", "glutensiz lavas"], ["kedi", "kopek", "mama"], "kg", (120, 2500)),
    "GF_Snacks": (["glutensiz grissini", "glutensiz kraker", "glutensiz biskuvi", "glutensiz galeta", "glutensiz gevrek", "glutensiz makarna"], ["kedi", "kopek", "mama"], "kg", (120, 3000)),
    "Diabetic_Bread": (["tam bugday ekmek", "cavdar ekmek", "cavdarli ekmek", "tam tahilli ekmek", "eksi maya", "tam bugday tost", "kepekli ekmek"], ["un", "unu", "makine", "kraker", "cips", "biskuvi", "makarna", "gevrek", "glutensiz"], "kg", (40, 600)),
    "Diabetic_Snacks": (["sekersiz", "diyabetik", "tam bugday grissini", "yulafli biskuvi", "lifli biskuvi", "kepekli grissini"], ["icecek", "kola", "gazoz", "cay", "sakiz", "recel", "sut", "yogurt", "kefir", "kahve", "meyve suyu", "soda", "maden", "limonata", "enerji", "cikolata", "kedi", "kopek", "mama"], "kg", (80, 2000)),
    "LactoseFree_Yogurt": (["laktozsuz yogurt", "laktozsuz kefir", "laktozsuz sut"], ["kedi", "kopek", "mama"], "kg", (35, 600)),
    "LactoseFree_Cheese": (["laktozsuz peynir", "laktozsuz beyaz peynir", "laktozsuz taze peynir", "laktozsuz kasar", "laktozsuz suzme", "laktozsuz labne"], ["kedi", "kopek", "mama"], "kg", (150, 2000)),
    "LowSalt_Cheese": (["tuzsuz peynir", "az tuzlu peynir", "tuzsuz lor", "tuzsuz taze peynir"], ["tereyag", "fistik", "badem", "ceviz", "cekirdek"], "kg", (100, 1800)),
}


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


def _unit_price(name_norm: str, price: float, unit_type: str) -> float | None:
    if unit_type == "kg":
        m = _WEIGHT_G_RE.search(name_norm)
        if m:
            v = float(m.group(1).replace(",", "."))
            u = m.group(2).lower()
            kg = v if u == "kg" else v / 1000.0
            return price / kg if 0.05 <= kg <= 25.0 else None
        if re.search(r"\bkg\b", name_norm):
            return price
        return None
    if unit_type == "liter":
        m = _VOL_ML_RE.search(name_norm)
        if m:
            v = float(m.group(1).replace(",", "."))
            u = m.group(2).lower()
            lt = v if u in ("l", "lt", "litre") else (v / 100.0 if u == "cl" else v / 1000.0)
            return price / lt if 0.1 <= lt <= 20.0 else None
        if re.search(r"\b(l|lt|litre)\b", name_norm):
            return price
        return None
    if unit_type == "piece":
        m = _PIECE_RE.search(name_norm)
        if m:
            cnt = float(m.group(1))
            return price / cnt if 2 <= cnt <= 60 else None
        return None
    return None


def _read_csv_pairs(path: str) -> list[tuple[str, float]]:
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
        if not isinstance(n, str):
            continue
        pv = _parse_price(p)
        if pv is not None and pv > 0:
            out.append((_norm(n), pv))
    return out


def run_part_a_special_diets() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute monthly item unit prices and 4 hunger-threshold baskets (Feb-Dec 2026)."""
    # Collect (month, store, item) -> list of unit prices
    # Sample up to 4 evenly spaced dates per store-month for speed and stability
    item_store_month: dict[tuple[str, str, str], list[float]] = defaultdict(list)

    for store in _DIET_STORES:
        sdir = _FOOD_DIR / store
        if not sdir.exists():
            continue
        files = glob.glob(str(sdir / "**" / "*.csv"), recursive=True)
        by_month: dict[str, dict[str, str]] = defaultdict(dict)
        for f in files:
            d = _extract_date(os.path.basename(f))
            if d and "2026-02-01" <= d <= "2026-12-24":
                m = d[:7]
                if d not in by_month[m] or os.path.getsize(f) > os.path.getsize(by_month[m][d]):
                    by_month[m][d] = f

        for m, dmap in sorted(by_month.items()):
            ds = sorted(dmap.keys())
            # Pick up to 4 evenly spaced days in the month
            pick_idx = sorted(set([0, len(ds) - 1, len(ds) // 3, (2 * len(ds)) // 3]))
            for idx in pick_idx:
                pairs = _read_csv_pairs(dmap[ds[idx]])
                for name_norm, price in pairs:
                    for item, (kws, excls, utype, (lo, hi)) in _RULES.items():
                        if not any(kw in name_norm for kw in kws):
                            continue
                        if any(ex in name_norm for ex in excls):
                            continue
                        up = _unit_price(name_norm, price, utype)
                        if up is not None and lo <= up <= hi:
                            item_store_month[(m, store, item)].append(up)

    # Aggregate: within-store median per (month, store, item), then cross-store median per (month, item)
    rows = []
    by_mi: dict[tuple[str, str], list[tuple[str, float, int]]] = defaultdict(list)
    for (m, store, item), vals in item_store_month.items():
        by_mi[(m, item)].append((store, float(np.median(vals)), len(vals)))

    months = sorted({m for m, _ in by_mi.keys()})
    item_price_map: dict[tuple[str, str], float] = {}
    for m in months:
        for item in _RULES:
            entries = by_mi.get((m, item), [])
            if not entries:
                continue
            med_p = float(np.median([e[1] for e in entries]))
            mean_p = float(np.mean([e[1] for e in entries]))
            item_price_map[(m, item)] = med_p
            rows.append({
                "month": m,
                "item": item,
                "n_stores": len(entries),
                "total_obs": sum(e[2] for e in entries),
                "median_unit_price_try": round(med_p, 2),
                "mean_unit_price_try": round(mean_p, 2),
            })

    df_items = pd.DataFrame(rows)

    # Define the 4 baskets as overrides on _BASE_BASKET
    baskets = {
        "Standard_Baseline": {},
        "Celiac_GlutenFree": {
            "Bread": "GF_Bread_Flour",
            "Grissini": "GF_Snacks",
        },
        "Diabetes_LowGI": {
            "Bread": "Diabetic_Bread",
            "Grissini": "Diabetic_Snacks",
            "Banana": "Seasonal_Fruit",  # Substitute high-GI banana with low-GI seasonal fruit
        },
        "LactoseFree_Patient": {
            "Yogurt": "LactoseFree_Yogurt",
            "White_Cheese": "LactoseFree_Cheese",
        },
    }

    basket_rows = []
    for m in months:
        costs = {}
        missing_info = {}
        for bname, overrides in baskets.items():
            total = 0.0
            missing = []
            for base_item, (_, qty) in _BASE_BASKET.items():
                actual_item = overrides.get(base_item, base_item)
                p = item_price_map.get((m, actual_item))
                if p is None:
                    missing.append(actual_item)
                else:
                    total += p * qty
            if not missing:
                costs[bname] = round(total, 2)
            else:
                costs[bname] = None
            missing_info[bname] = ", ".join(missing)

        row = {"month": m}
        base_c = costs.get("Standard_Baseline")
        for bname in baskets:
            c = costs[bname]
            row[f"{bname}_try"] = c
            if bname != "Standard_Baseline" and c is not None and base_c:
                row[f"{bname}_premium_try"] = round(c - base_c, 2)
                row[f"{bname}_premium_pct"] = round((c / base_c - 1.0) * 100.0, 2)
            if missing_info[bname]:
                row[f"{bname}_missing"] = missing_info[bname]
        basket_rows.append(row)

    df_baskets = pd.DataFrame(basket_rows).sort_values("month").reset_index(drop=True)
    # Add MoM % and cumulative index (first complete month = 100)
    for bname in baskets:
        col = f"{bname}_try"
        df_baskets[f"{bname}_mom_pct"] = df_baskets[col].pct_change() * 100.0
        df_baskets[f"{bname}_mom_pct"] = df_baskets[f"{bname}_mom_pct"].round(2)
        valid = df_baskets[col].dropna()
        if not valid.empty:
            first_v = valid.iloc[0]
            df_baskets[f"{bname}_index"] = (df_baskets[col] / first_v * 100.0).round(2)

    return df_baskets, df_items


def run_part_b_health_disability() -> pd.DataFrame:
    """Track Oct-Dec 2026 inflation across 06_Health disability & patient stores."""
    health_stores = {
        "Poylin": "Disability_Mobility_Wheelchairs",
        "Medikalcim": "Disability_Mobility_Medical",
        "Baymedikal": "Chronic_HomeCare_HospitalBeds",
        "Fizyoterapistimiz": "Disability_Rehab_Physiotherapy",
        "Selcukecza": "Chronic_Pharmaceuticals",
        "SgkKatilimPayi": "Public_Healthcare_Copays",
        "GozumOptik": "Vision_Optical_Frames",
        "LensMarket": "Vision_Contact_Lenses",
    }

    LO, HI = 1.0 / 1.8, 1.8
    out_rows = []

    for store, category in health_stores.items():
        sdir = _HEALTH_DIR / store
        if not sdir.exists():
            continue
        files = glob.glob(str(sdir / "**" / "*.csv"), recursive=True)
        dated_map: dict[str, str] = {}
        for f in files:
            d = _extract_date(os.path.basename(f))
            if d and d >= "2026-10-01":
                if d not in dated_map or os.path.getsize(f) > os.path.getsize(dated_map[d]):
                    dated_map[d] = f
        dates = sorted(dated_map.keys())
        if len(dates) < 2:
            continue

        # Monthly average prices
        by_m: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
        for d in dates:
            m = d[:7]
            for name_norm, price in _read_csv_pairs(dated_map[d]):
                by_m[m][name_norm].append(price)

        months = sorted(by_m.keys())
        m_means = {m: {k: float(np.mean(v)) for k, v in d.items()} for m, d in by_m.items()}

        # First-to-last month cumulative & month-to-month
        first_m, last_m = months[0], months[-1]
        common = set(m_means[first_m]) & set(m_means[last_m])
        ratios = []
        p0_list, p1_list = [], []
        for k in common:
            r = m_means[last_m][k] / m_means[first_m][k]
            if LO <= r <= HI:
                ratios.append(r)
                p0_list.append(m_means[first_m][k])
                p1_list.append(m_means[last_m][k])
        ratios_arr = np.array(ratios)
        out_rows.append({
            "store": store,
            "domain": category,
            "first_date": dates[0],
            "last_date": dates[-1],
            "n_days": len(dates),
            "period": f"{first_m} -> {last_m}",
            "n_matched_skus": len(ratios_arr),
            "median_price_start_try": round(float(np.median(p0_list)), 2) if p0_list else None,
            "median_price_end_try": round(float(np.median(p1_list)), 2) if p1_list else None,
            "jevons_cum_pct": round(float((np.exp(np.mean(np.log(ratios_arr))) - 1.0) * 100.0), 2) if len(ratios_arr) else None,
            "carli_cum_pct": round(float((np.mean(ratios_arr) - 1.0) * 100.0), 2) if len(ratios_arr) else None,
            "pct_increased": round(float(np.mean(ratios_arr > 1.0001) * 100.0), 1) if len(ratios_arr) else None,
            "pct_decreased": round(float(np.mean(ratios_arr < 0.9999) * 100.0), 1) if len(ratios_arr) else None,
        })

    return pd.DataFrame(out_rows)


def run_part_c_reweighted_cpi() -> pd.DataFrame:
    """Reweight official monthly COICOP division inflation for Disabled & Chronic-Illness households."""
    cpi_path = _FINAL_REPORTS / "turkey_cpi_monthly.csv"
    if not cpi_path.exists():
        return pd.DataFrame()
    df = pd.read_csv(cpi_path)
    df = df.sort_values("month").reset_index(drop=True)

    # Literature-grounded household expenditure weight profiles (sum to 100%)
    # Standard: Official TÜİK 2026 weights
    # Disabled household: Higher Health (15%), Food (30%), Housing/Utilities (18%), Transport/Accessible (14%);
    #                     lower Alcohol/Tobacco, Clothing, Restaurants, Recreation
    # Chronic-Illness household: Higher Health (18%), Food/Special Diet (32%), Housing (15%)
    profiles = {
        "TUIK_Official": {
            "01": 24.44, "02": 2.75, "03": 7.90, "04": 11.40, "05": 7.92,
            "06": 2.79, "07": 16.62, "08": 3.10, "09": 4.34, "10": 2.02,
            "11": 11.13, "12": 1.07, "13": 4.49,
        },
        "Disabled_Household": {
            "01": 30.00, "02": 1.00, "03": 4.50, "04": 18.00, "05": 6.00,
            "06": 15.00, "07": 14.00, "08": 3.00, "09": 1.50, "10": 1.00,
            "11": 2.50, "12": 0.50, "13": 3.00,
        },
        "Chronic_Patient_Household": {
            "01": 32.00, "02": 0.50, "03": 4.50, "04": 15.00, "05": 5.50,
            "06": 18.00, "07": 12.00, "08": 3.00, "09": 2.00, "10": 1.00,
            "11": 3.00, "12": 0.50, "13": 3.00,
        },
    }

    rows = []
    indices = {p: 100.0 for p in profiles}
    for _, r in df.iterrows():
        m = r["month"]
        out_r = {"month": m, "status": r.get("status")}
        for pname, weights in profiles.items():
            if m == "2026-02":
                out_r[f"{pname}_mom_pct"] = None
                out_r[f"{pname}_index"] = 100.0
                continue
            w_sum = 0.0
            val_sum = 0.0
            for code, w in weights.items():
                v = r.get(f"mom_{code}")
                if pd.notna(v):
                    w_sum += w
                    val_sum += w * float(v)
            mom = (val_sum / w_sum) if w_sum > 0 else None
            if mom is not None:
                indices[pname] = indices[pname] * (1.0 + mom / 100.0)
            out_r[f"{pname}_mom_pct"] = round(mom, 3) if mom is not None else None
            out_r[f"{pname}_index"] = round(indices[pname], 2)
        if out_r.get("Disabled_Household_mom_pct") is not None and out_r.get("TUIK_Official_mom_pct") is not None:
            out_r["disabled_minus_tuik_pp"] = round(out_r["Disabled_Household_mom_pct"] - out_r["TUIK_Official_mom_pct"], 3)
            out_r["chronic_minus_tuik_pp"] = round(out_r["Chronic_Patient_Household_mom_pct"] - out_r["TUIK_Official_mom_pct"], 3)
        rows.append(out_r)

    return pd.DataFrame(rows)


def main() -> None:
    _OUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Running Part A: Special-Diet Hunger Thresholds (Feb–Dec 2026)...")
    df_baskets, df_items = run_part_a_special_diets()
    df_baskets.to_csv(_OUT_DIR / "special_diet_hunger_thresholds.csv", index=False, encoding="utf-8")
    df_items.to_csv(_OUT_DIR / "special_diet_item_prices.csv", index=False, encoding="utf-8")

    print("\n=== PART A: SPECIAL-DIET HUNGER THRESHOLDS (TRY / month, 4-person household) ===")
    show_cols = [
        c for c in [
            "month", "Standard_Baseline_try", "Celiac_GlutenFree_try", "Celiac_GlutenFree_premium_pct",
            "Diabetes_LowGI_try", "Diabetes_LowGI_premium_pct",
            "LactoseFree_Patient_try", "LactoseFree_Patient_premium_pct",
            "Standard_Baseline_index", "Celiac_GlutenFree_index", "Diabetes_LowGI_index", "LactoseFree_Patient_index"
        ] if c in df_baskets.columns
    ]
    print(df_baskets[show_cols].to_string(index=False))

    print("\nRunning Part B: Disability & Chronic Patient Medical/Assistive Inflation (06_Health)...")
    df_health = run_part_b_health_disability()
    df_health.to_csv(_OUT_DIR / "disability_health_inflation.csv", index=False, encoding="utf-8")
    print("\n=== PART B: DISABILITY & PATIENT 06_HEALTH INFLATION (Oct–Dec 2026) ===")
    print(df_health.to_string(index=False))

    print("\nRunning Part C: Reweighted CPI for Disabled & Chronic-Illness Households...")
    df_rew = run_part_c_reweighted_cpi()
    df_rew.to_csv(_OUT_DIR / "disability_patient_reweighted_cpi.csv", index=False, encoding="utf-8")
    print("\n=== PART C: REWEIGHTED CPI (Feb–Dec 2026) ===")
    print(df_rew.to_string(index=False))


if __name__ == "__main__":
    main()
