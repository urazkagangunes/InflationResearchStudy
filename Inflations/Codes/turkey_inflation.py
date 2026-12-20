"""
turkey_inflation.py — Turkey-Wide Daily Inflation Calculator

Aggregates scraped retail price data across nine sectors and computes four
inflation metrics for each comparison interval:

  1. basic_index          – Dutot index: (Σp_t / Σp_0 − 1) × 100
                            Ratio of current to past basket sum. Gives larger
                            products (by price) more implicit weight.

  2. avg_inflation        – Carli index: arithmetic mean of per-product price
                            relatives (p_t / p_0 − 1) × 100. Each matched
                            product receives equal weight.

  3. tuik_weighted_products – Two-stage Carli weighted by TÜİK 2026 COICOP
                            basket weights. Stage 1: unweighted mean of product
                            relatives within each TUIK category. Stage 2:
                            weighted average across categories using normalised
                            TÜİK weights (rescaled to sum to 100% over tracked
                            categories only). Excludes rent: group 04 enters
                            only through its product items (utilities, fuels,
                            maintenance) with their non-rent share of the
                            group-04 weight.

  4. tuik_weighted_full   – Same as tuik_weighted_products but with rent
                            inflation (group 04) injected when city-level rent
                            data is available for both dates. Weights are
                            renormalised to include group 04.

  5. median_inflation     – Median of per-product relatives. Typically 0% since
                            most products do not reprice between monthly
                            snapshots. Use median_inflation_nonzero instead for
                            the typical repricing magnitude.
                            Also reported per interval:
                              median_inflation_nonzero – median among products
                                that actually repriced (|relative| > 1e-9%)
                              pct_increased / pct_decreased / pct_unchanged –
                                share of products in each direction (sum to 100%)

Sectors and TUIK groups covered:
  Grocery markets      → group 01  (Gıda ve alkolsüz içecekler)
  Clothing stores      → group 03  (Giyim ve ayakkabı)
  Housing              → group 04  (Konut, su, elektrik, gaz)
                           rent (subclass 0411) [city-level, see below];
                           water / electricity / gas / fuel / maintenance as products
  HomeGoods +
  ConstructionSupplies → group 05  (Mobilya, mefruşat ve ev ekipmanları)
  Health               → group 06  (Sağlık) [monthly snapshots]
  Tech products        → group 08  (Bilgi ve iletişim)
  Travel/Tourism +
  Restaurants          → group 11  (Lokantalar ve konaklama hizmetleri)
  Cosmetics            → group 13  (Kişisel bakım)

Deduplication (two-stage):
  Stage 1 — within store: duplicate rows for the same product in one store's
    CSV are collapsed to a single row by averaging prices.
  Stage 2 — cross-store, then cross-sector: matched products are first averaged
    across stores (equal store weight), then averaged across sectors that share
    the same TUIK category (e.g. HomeGoods and ConstructionSupplies both map to
    group 05). This prevents the same physical product from being double-counted
    in the basket or the weighted index.
  Matching key: normalised product name (Turkish diacritics stripped,
    lowercased, whitespace collapsed) × TUIK category × store × sector.

Outlier filtering:
  Product-store pairs whose price ratio p_t/p_0 falls outside
  [1/(1+T), 1+T] with T = _OUTLIER_THRESHOLD % (default 80% → ratios outside
  [0.556, 1.8], i.e. |log r| > log 1.8) are treated as scraping artefacts and
  excluded from all metrics. The band is symmetric in logs: a −44.4% cut and the
  +80% rebound that undoes it are treated alike. (A plain ±80% band on the
  percentage change kept −50% promotions but dropped their +100% rebounds,
  biasing chained/short-interval indices downward.) Both the relative and the
  underlying prices are nullified for those rows so they do not bias the Dutot
  index either.

Match-collapse guard:
  A store (per sector) is left out of a comparison when fewer than
  _MIN_MATCH_SHARE (25 %) of its products in the earlier period can be matched
  in the later one, provided it had at least _MIN_MATCH_BASE (50) products. This
  is a scraper change or a partial scrape, not inflation: e.g. Tarım Kredi's
  files switched from tkkoop_ to tarimkredi_ on 2026-11-04 (≈2,700 → 11–200
  rows, truncated names), and the ≈90 products that still matched showed a
  −18 % "price cut". Dropped stores are logged with a warning.

Alternative methods (for sensitivity analyses; defaults above are unchanged):
  _compute_metrics(..., outlier=, threshold=, cross_store=)
    outlier "band" (default, T = threshold or _OUTLIER_THRESHOLD; T = 900 gives
    the BLS bounds 0.1×–10×), "none", "tukey" (fences on log ratios, k =
    _TUKEY_K) or "quartile" (ILO/IMF CPI Manual 2020 §5.113, c = _QUARTILE_C,
    A = _QUARTILE_A); both quantile rules work per 7-digit item over changed
    prices only. cross_store "mean" (default) or "geomean".
  _tuik_cpi(..., elementary=) "jevons" (default; ILO/IMF, HICP, BLS, Rosstat,
    NBS), "carli", "dutot" or "median".
  _core_measures(cpi) weighted median and 16 % trimmed mean of the subclass
    changes (Cleveland Fed style).
  _load_all_stores(date, all_day_files=True) reads every CSV a store has for the
    day (e.g. phones + repair, mobile + internet) instead of only the first one.

Rent treatment:
  Rent rows are the rows of 04_Housing/ whose sub_category_number starts with
  0411 (actual rentals; Sahibinden, Emlakjet, Hepsiemlak, …). They are kept out
  of the product pool and aggregated per (source, city): city = the file's
  Province column, else the listing folder name (Sahibinden/<city>/). The rent
  inflation rate is the Carli index across (source, city) pairs present in both
  snapshots: mean of (mean_current_rent / mean_past_rent − 1) × 100. In
  tuik_weighted_full it is combined with the product-based group-04 relative
  (utilities, fuels, maintenance) by their TÜİK weights inside group 04
  (_RENT_SHARE_OF_04); with no 04 products it stands for group 04 alone. It does
  not enter basic_index, avg_inflation or tuik_weighted_products.

Output files (Inflations/Datas/Final_Reports/):
  turkey_inflation_{YYYY-MM-DD}.csv  — one row per (canonical_key, tuik_category,
                                       sector) with product_key, store, and
                                       relative_{label} columns per interval

  turkey_inflation_summary.csv       — one row per (date, compare_date) with:
                                         basket_coverage_pct      – product-only
                                           share of TÜİK basket tracked
                                         basket_coverage_full_pct – includes
                                           group 04 when rent data is present
                                         n_products_matched_{label} – products
                                           that matched across both dates and
                                           entered the inflation calculation
                                         all five metrics per interval, per-
                                           category breakdowns, and store/product
                                           count metadata

Usage:
    python turkey_inflation.py                    # today, 15d / 30d intervals
    python turkey_inflation.py --date 2026-05-01  # specific target date
    python turkey_inflation.py --date 2026-05-01 --compare 2026-04-01
"""

from __future__ import annotations

import logging
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

# ── Path setup ────────────────────────────────────────────────────────────────
_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _THIS_DIR.parent.parent          # InflationResearchStudy/

sys.path.insert(0, str(_THIS_DIR))
from tuik_config import (normalised_weights, TUIK_WEIGHTS, WEIGHT_TREE, CODE_NAMES,
                         SUBCLASS_WEIGHTS, normalise_item_code, subclass_of)

_DATA_ROOT = _PROJECT_ROOT / "InflationItems" / "Datas"
_OUT_DIR = _PROJECT_ROOT / "Inflations" / "Datas" / "Final_Reports"

logger = logging.getLogger(__name__)

# Products whose price rose by more than this % (or fell by the log-symmetric amount,
# 1 − 1/(1+T/100) ≈ 44.4% for T = 80) between snapshots are treated as scraping
# artefacts (e.g. a unit-price recorded at the kg-price scale).
# Documented at module level for reproducibility; run sensitivity analyses at ±20 pp.
_OUTLIER_THRESHOLD = 80.0

# Match-collapse guard (see module docstring): skip a store whose matched share of its
# earlier-period products is below _MIN_MATCH_SHARE, if it had >= _MIN_MATCH_BASE products.
_MIN_MATCH_SHARE = 0.25
_MIN_MATCH_BASE = 50

# Products whose price relative falls within ±_ZERO_CHANGE_TOL % are classified as
# "unchanged". Floating-point arithmetic can produce non-zero relatives for products
# whose price literally did not change (e.g. 0.499 → 0.499 via two parse paths);
# this tolerance prevents those from inflating pct_increased / pct_decreased.
_ZERO_CHANGE_TOL = 1e-9

# ── Turkish character normalisation ───────────────────────────────────────────
_TR_MAP = str.maketrans("ıİğĞşŞçÇöÖüÜ", "iIgGsScCoOuU")


def _norm(s: str) -> str:
    """Normalise a product name for cross-store deduplication."""
    if not isinstance(s, str):
        return ""
    return re.sub(r"\s+", " ", s.translate(_TR_MAP).lower().strip())


# ── Price parsing ─────────────────────────────────────────────────────────────

def _parse_price(x) -> float | None:
    """
    Parse a price from any format observed in the codebase:
      - Pure numeric (float / int)
      - Turkish: "1.234,56" or "1.250.000" or "149,50"
      - Lira prefix/suffix: "₺149,50"  /  "34,99 ₺"  /  "2.475,00TL"
      - Complex prefix: "Başlangıç:  129.999,00 ₺"
      - Single dot with 3 trailing digits: "50.499" → 50499 (Turkish thousands)
    """
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return None if pd.isna(x) else float(x)

    s = str(x).strip()
    if not s:
        return None

    # Strip lira symbol, TL / TRY suffix, leading labels like "Başlangıç:"
    s = re.sub(r"₺|\bTL\b|\bTRY\b", "", s, flags=re.IGNORECASE).strip()
    # Strip trailing non-numeric suffix (e.g. "/Kg")
    s = re.sub(r"[^\d.,]+$", "", s).strip()
    # If complex prefix remains, extract the longest numeric token (= the price)
    if not re.match(r"^[\d.,]+$", s):
        m = re.findall(r"\d[\d,.]*\d|\d", s)
        if not m:
            return None
        s = max(m, key=len)

    # Normalise separators
    if "." in s and "," in s:
        if s.index(".") < s.index(","):
            # Turkish: "1.234,56"
            s = s.replace(".", "").replace(",", ".")
        else:
            # English thousands: "1,234.56"
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    elif s.count(".") > 1:
        # Multiple dots → Turkish thousands "1.250.000"
        s = s.replace(".", "")
    elif re.match(r"^\d+\.\d{3}$", s):
        # "1.234" or "50.499" → Turkish thousands separator → 1234 / 50499.
        # "0.499" is unambiguously decimal (0.499 TL); leave it intact.
        if s.split(".")[0] != "0":
            s = s.replace(".", "")

    try:
        v = float(s)
        return v if v > 0 else None
    except ValueError:
        return None


# ── File header validation ────────────────────────────────────────────────────

_SKIP_SUBDIRS = {"InflationData", "output", "reports", "archive"}
_STANDARD_COLS = ["canonical_key", "product_key", "price", "store", "sector", "tuik_category", "item_code"]


_NAME_ALIASES  = {"product_name", "product name", "isim"}
_PRICE_ALIASES = {"price", "product cost", "fiyat"}


def _has_standard_header(fpath: Path) -> bool:
    try:
        with fpath.open(encoding="utf-8", errors="ignore") as fh:
            first = fh.readline().strip().lstrip("﻿")
        cols = {c.strip().lower() for c in first.split(",")}
        return bool(cols & _NAME_ALIASES) and bool(cols & _PRICE_ALIASES)
    except Exception:
        return False


def _date_csvs(store_dir: Path, date_token: str) -> list[Path]:
    """Every readable CSV of a store matching the date token (subfolders included)."""
    return [
        f for f in sorted(store_dir.rglob(f"*{date_token}*.csv"))
        if not any(p in _SKIP_SUBDIRS for p in f.relative_to(store_dir).parts[:-1])
        and _has_standard_header(f)
    ]


def _find_date_csv(store_dir: Path, date_token: str) -> Path | None:
    """First CSV matching the date token (the default: one file per store)."""
    candidates = _date_csvs(store_dir, date_token)
    if not candidates:
        return None
    if len(candidates) > 1:
        logger.warning(
            "%s: %d CSVs match date token '%s' — using %s (ignoring: %s)",
            store_dir.name, len(candidates), date_token,
            candidates[0].name, ", ".join(f.name for f in candidates[1:]),
        )
    return candidates[0]


def _load_store_csv(fpath: Path, store: str, sector: str, tuik_code: str) -> pd.DataFrame | None:
    try:
        df = pd.read_csv(fpath, dtype=str, on_bad_lines="skip")
        df.columns = [c.lstrip("﻿").strip() for c in df.columns]
        col_lower = {c.lower(): c for c in df.columns}
        col_map = {}
        if "product_name" not in df.columns:
            for alias in ("product name", "isim"):
                if alias in col_lower:
                    col_map[col_lower[alias]] = "product_name"
                    break
        if "price" not in df.columns:
            for alias in ("product cost", "fiyat"):
                if alias in col_lower:
                    col_map[col_lower[alias]] = "price"
                    break
        if col_map:
            df = df.rename(columns=col_map)
        if "product_name" not in df.columns or "price" not in df.columns:
            return None
        out = pd.DataFrame()
        out["product_key"] = df["product_name"].astype(str).str.strip()
        out["canonical_key"] = out["product_key"].apply(_norm)
        # Filter out prices that have a leading minus sign
        out["price"] = df["price"].apply(
            lambda x: _parse_price(x) if (x is None or not str(x).strip().startswith("-")) else None
        )
        out["store"] = store
        out["sector"] = sector
        out["tuik_category"] = tuik_code
        sub_col = next((c for c in df.columns if c.lower() in ("sub_category_number", "subcategory_number")), None)
        # 7-digit COICOP item code of the product ("" when missing/invalid); drives the
        # subclass-weighted TÜİK CPI (see _tuik_cpi).
        out["item_code"] = df[sub_col].map(normalise_item_code) if sub_col else ""
        if tuik_code == "04":  # rent listings are handled by _rent_city_prices, not as products
            out = out[~out["item_code"].str.startswith(_RENT_PREFIX)]
        out = out[out["canonical_key"] != ""].dropna(subset=["price"])
        out = out[out["price"] > 0].reset_index(drop=True)
        return out if not out.empty else None
    except Exception as e:
        logger.debug("%s: failed to load %s — %s", store, fpath.name, e)
        return None


# Stores permanently excluded from inflation calculation (volatile/unreliable pricing)
_SKIP_STORES: set[str] = {"EnglishHome", "Diagnostic&Surgical Services"}

# Stores that intentionally split a day's scrape across multiple CSVs (e.g. by school level)
_MULTI_FILE_STORES: set[str] = {"Kolejo"}

# ── Sector-based auto-discovery registry ─────────────────────────────────────

# Maps sector directory name → (tuik_code, sector_label, date_granularity)
# date_granularity: "daily" matches *YYYY-MM-DD*, "monthly" matches *YYYY-MM*
_SECTOR_CONFIG: dict[str, tuple[str, str, str]] = {
    "01_Food":                                ("01", "market",       "daily"),
    "02_Alcohol_Tobacco":                     ("02", "alcohol_tobacco", "daily"),
    "03_Clothing":                            ("03", "clothing",     "daily"),
    "04_Housing":                             ("04", "housing",      "daily"),  # rent rows (0411) excluded, see _rent_city_prices
    "05_Furnishings/HomeGoods":               ("05", "homegoods",    "daily"),
    "05_Furnishings/ConstructionSuppliesMarkets": ("05", "construction", "daily"),
    "06_Health":                              ("06", "health",       "monthly"),
    "07_Transport/PublicTransportation":      ("07", "transport",    "daily"),
    "07_Transport/VehiclePrices":             ("07", "vehicle",      "daily"),
    "07_Transport/FuelAndTariffs":            ("07", "transport",    "daily"),
    "07_Transport/Services":                  ("07", "transport",    "daily"),
    "08_Communication":                       ("08", "tech",         "daily"),
    "09_Recreation":                          ("09", "recreation",   "daily"),
    "10_Education":                           ("10", "education",    "daily"),
    "11_Restaurants/Accommodations/Dormitories": ("11", "dormitory", "daily"),
    "11_Restaurants/Accommodations/Hotels/Enuygun": ("11", "hotel",  "daily"),
    "11_Restaurants/Canteens":                ("11", "canteen",      "daily"),
    "11_Restaurants/Restaurants":             ("11", "restaurant",   "daily"),
    "11_Restaurants/TravelTourism":           ("11", "tourism",      "daily"),
    "11_Restaurants/RestaurantMealPricesVenueHallRentalFees": ("11", "restaurant",  "flat_daily"),
    "12_Insurance/AnnualCreditCardFees":      ("12", "banking",      "daily"),
    "12_Insurance/EarthquakeInsurance":       ("12", "insurance",    "daily"),
    "12_Insurance/HealthInsurance":           ("12", "insurance",    "daily"),
    "12_Insurance/HomeInsurance":             ("12", "insurance",    "daily"),
    "12_Insurance/MoneyTransferFees":         ("12", "banking",      "daily"),
    "12_Insurance/MotorVehicleInsurance":     ("12", "insurance",    "daily"),
    "12_Insurance/OtherBankingFees":          ("12", "banking",      "daily"),
    "13_Personal_Care/Cosmetics":             ("13", "cosmetics",    "daily"),
    "13_Personal_Care/Jewelry":               ("13", "jewelry",      "daily"),
    "13_Personal_Care/Hairdresser":           ("13", "hairdresser",  "daily"),
    "13_Personal_Care/PersonalEffects":       ("13", "personal_effects", "daily"),
    "13_Personal_Care/Services":              ("13", "services",     "daily"),
    "13_Personal_Care/Daycare":               ("13", "daycare",      "daily"),
}


def _load_sector(
    sector_dir: Path,
    date_str: str,
    tuik_code: str,
    sector_label: str,
    date_granularity: str = "daily",
    all_day_files: bool = False,
) -> list[pd.DataFrame]:
    """One CSV per store (default) or, with all_day_files, every CSV of the store for the day."""
    date_token = date_str[:7] if date_granularity == "monthly" else date_str
    frames = []
    store_dirs = sorted(sector_dir.iterdir())
    if sector_dir.parent.name == "07_Transport" and sector_dir.name == "PublicTransportation":
        # These are grouping folders; each child remains an independent source.
        # Do not pass both the group and its children to the recursive CSV finder.
        expanded = []
        for path in store_dirs:
            if path.is_dir() and path.name in {"Flights", "IntercityBus"}:
                expanded.extend(child for child in sorted(path.iterdir())
                                if child.name not in _SKIP_SUBDIRS)
            else:
                expanded.append(path)
        store_dirs = expanded
    for store_dir in store_dirs:
        if not store_dir.is_dir():
            continue
        if store_dir.name in _SKIP_STORES:
            continue
        if all_day_files or store_dir.name in _MULTI_FILE_STORES:
            # Opt-in: all of the day's files, since a store may split one day into several
            # CSVs (phones + repair prices, mobile + internet tariffs, one file per province).
            # Monthly sectors fall back to one file of the month.
            fpaths = _date_csvs(store_dir, date_str)
            if not fpaths and date_granularity == "monthly":
                fpath = _find_date_csv(store_dir, date_token)
                fpaths = [fpath] if fpath is not None else []
        else:
            # Default: the first CSV of the day. Monthly sectors (health) now mostly publish
            # daily files: prefer the exact day's file and fall back to any file of the month.
            fpath = _find_date_csv(store_dir, date_str) if date_granularity == "monthly" else None
            if fpath is None:
                fpath = _find_date_csv(store_dir, date_token)
            fpaths = [fpath] if fpath is not None else []
        for fpath in fpaths:
            df = _load_store_csv(fpath, store_dir.name, sector_label, tuik_code)
            if df is not None and not df.empty:
                frames.append(df)
    return frames


def _load_flat_sector(
    sector_dir: Path,
    date_str: str,
    tuik_code: str,
    sector_label: str,
) -> list[pd.DataFrame]:
    """Load CSVs that sit directly in sector_dir (no store subdirs).

    Each file's stem (without the date suffix) becomes the store name.
    """
    frames = []
    for fpath in sorted(sector_dir.glob(f"*{date_str}*.csv")):
        if not fpath.is_file():
            continue
        if not _has_standard_header(fpath):
            continue
        store_name = fpath.stem.rsplit(f"_{date_str}", 1)[0]
        df = _load_store_csv(fpath, store_name, sector_label, tuik_code)
        if df is not None and not df.empty:
            frames.append(df)
    return frames


# ── Pool loading and deduplication ────────────────────────────────────────────

def _load_all_stores(date_str: str, all_day_files: bool = False) -> tuple[pd.DataFrame, list[str], int]:
    """
    Load all stores for a given date via sector auto-discovery.

    all_day_files : opt-in; read every CSV a store has for the day instead of the first
                    one (see _load_sector).

    Returns
    -------
    df          : combined and deduplicated DataFrame
    stores_ok   : list of store names that had data
    n_before    : total product count before deduplication
    """
    frames: list[pd.DataFrame] = []
    for sector_name, (tuik_code, sector_label, date_gran) in _SECTOR_CONFIG.items():
        sector_dir = _DATA_ROOT / sector_name
        if not sector_dir.exists():
            continue
        if date_gran == "flat_daily":
            frames.extend(_load_flat_sector(sector_dir, date_str, tuik_code, sector_label))
        else:
            frames.extend(_load_sector(sector_dir, date_str, tuik_code, sector_label, date_gran, all_day_files))

    if not frames:
        return pd.DataFrame(columns=_STANDARD_COLS), [], 0

    combined = pd.concat(frames, ignore_index=True)
    n_before = len(combined)
    stores_ok = list(combined["store"].unique())

    # Deduplicate within each store (same product appearing twice in one CSV)
    deduped = (
        combined
        .groupby(["store", "canonical_key", "tuik_category", "sector"], as_index=False)
        .agg(
            product_key=("product_key", "first"),
            item_code=("item_code", "first"),
            price=("price", "mean"),
        )
    )
    return deduped, stores_ok, n_before


# ── Rent inflation helper ─────────────────────────────────────────────────────

_RENT_PREFIX = "0411"          # TÜİK subclass "actual rentals paid by tenants"
_HOUSING_DIR = "04_Housing"
# TÜİK 2026 weights inside group 04 (tuik_cpi_categories_comma.csv): 041 rent 6.7638 of 11.4020.
_RENT_SHARE_OF_04 = 6.7638 / 11.4020


def _rent_city_prices(date_str: str) -> dict[str, float]:
    """Mean listing rent per (source, city) for one date, from 0411-coded rows in 04_Housing/."""
    rent_root = _DATA_ROOT / _HOUSING_DIR
    city_prices: dict[str, list[float]] = {}
    if not rent_root.exists():
        return {}
    for fpath in rent_root.rglob(f"*{date_str}*.csv"):
        rel = fpath.relative_to(rent_root).parts
        if len(rel) < 2 or any(p in _SKIP_SUBDIRS for p in rel[:-1]):
            continue
        if not _has_standard_header(fpath):
            continue
        try:
            df = pd.read_csv(fpath, dtype=str, on_bad_lines="skip")
        except Exception:
            continue
        df.columns = [c.lstrip("\ufeff").strip() for c in df.columns]
        col_lower = {c.lower(): c for c in df.columns}
        sub_col = col_lower.get("sub_category_number") or col_lower.get("subcategory_number")
        price_col = next((col_lower[a] for a in ("price", "product cost", "fiyat") if a in col_lower), None)
        if sub_col is None or price_col is None:
            logger.debug("rent: %s has no sub_category_number/price column — skipping", fpath.name)
            continue
        df = df[df[sub_col].fillna("").astype(str).str.strip().str.startswith(_RENT_PREFIX)]
        if df.empty:
            continue
        source = rel[0]
        prov_col = col_lower.get("province")
        cities = df[prov_col].fillna("").astype(str).map(_norm) if prov_col else pd.Series(_norm(fpath.parent.name), index=df.index)
        prices = df[price_col].apply(_parse_price)
        for city, price in zip(cities, prices):
            if city and price is not None and price > 0:
                city_prices.setdefault(f"{source}/{city}", []).append(price)
    return {k: sum(v) / len(v) for k, v in city_prices.items()}


_RENT_MIN_COMMON_CITIES = 3


def _rent_relative(cur_city: dict[str, float], past_str: str) -> float | None:
    """Compare pre-loaded current city prices against past city prices."""
    return _rent_change(cur_city, _rent_city_prices(past_str), past_str)


def _rent_change(cur_city: dict[str, float], past_city: dict[str, float], past_str: str) -> float | None:
    """Carli index of rent across (source, city) pairs present in both periods."""
    common = set(cur_city) & set(past_city)
    if not common:
        return None
    if len(common) < _RENT_MIN_COMMON_CITIES:
        logger.warning(
            "rent_inflation (cur vs %s) based on only %d common city/cities: %s — result may not be representative",
            past_str, len(common), sorted(common),
        )
    city_relatives = [
        (cur_city[c] / past_city[c] - 1) * 100
        for c in common
        if past_city[c] > 0
    ]
    if not city_relatives:
        return None
    return sum(city_relatives) / len(city_relatives)


def _coverage_report(present_codes: list[str]) -> tuple[float, str]:
    total_w = sum(d["weight"] for d in TUIK_WEIGHTS.values())
    covered_w = sum(TUIK_WEIGHTS[c]["weight"] for c in present_codes if c in TUIK_WEIGHTS)
    coverage_pct = covered_w / total_w * 100 if total_w else 0.0

    lines = [f"Covered TUIK basket: {coverage_pct:.2f}%"]
    for code in sorted(TUIK_WEIGHTS):
        status = "✓" if code in present_codes else "✗"
        name = TUIK_WEIGHTS[code]["name"][:35]
        weight = TUIK_WEIGHTS[code]["weight"]
        lines.append(f"  {code}  {name:<35}  {weight:>6.2f}%  {status}")
    return coverage_pct, "\n".join(lines)


# ── Core metric computation ───────────────────────────────────────────────────

def _dist_stats(rel: pd.Series) -> dict:
    """Distribution stats for a series of per-product percentage changes.

    median_nonzero captures the typical magnitude of change among products
    that actually repriced, since most products show 0% change between
    snapshots and dominate the plain median.
    """
    if rel.empty:
        return {"median_nonzero": None, "pct_increased": None, "pct_decreased": None, "pct_unchanged": None}
    nonzero = rel[rel.abs() > _ZERO_CHANGE_TOL]
    return {
        "median_nonzero": float(nonzero.median()) if not nonzero.empty else None,
        "pct_increased": float((rel > _ZERO_CHANGE_TOL).mean() * 100),
        "pct_decreased": float((rel < -_ZERO_CHANGE_TOL).mean() * 100),
        "pct_unchanged": float((rel.abs() <= _ZERO_CHANGE_TOL).mean() * 100),
    }


# Outlier rules for _compute_metrics (see _outlier_mask). "band" is the default above.
OUTLIER_RULES = ("band", "none", "tukey", "quartile")
# Quartile method (ILO/IMF CPI Manual 2020, §5.113 ff.): flag r when
# r − Q2 > c·max(Q3 − Q2, |A·Q2|) or Q2 − r > c·max(Q2 − Q1, |A·Q2|), with the quartiles of
# the changed price relatives of the elementary aggregate (same grouping as Tukey).
_QUARTILE_C = 2.5
_QUARTILE_A = 0.05
# Tukey fences on log price ratios: keep Q1 − k·IQR <= log r <= Q3 + k·IQR within an
# elementary aggregate (7-digit item, else the TÜİK group). Quartiles are taken over the
# products whose price changed, since most prices do not move between snapshots and the
# IQR of all ratios is then 0; unchanged prices are always kept.
_TUKEY_K = 3.0
_TUKEY_MIN_GROUP = 10   # fewer changed prices than this: the group falls back to its TÜİK group


def _outlier_mask(matched: pd.DataFrame, rule: str, threshold: float) -> pd.Series:
    """True for the matched product-store pairs that the outlier rule drops."""
    ratio = matched["relative"].astype(float) / 100 + 1
    if rule == "none":
        return pd.Series(False, index=matched.index)
    if rule == "band":  # symmetric in logs: keep 1/(1+T) <= p_t/p_0 <= 1+T
        hi = 1 + threshold / 100
        return (ratio > hi) | (ratio < 1 / hi)
    if rule in ("tukey", "quartile"):
        logr = np.log(ratio.where(ratio > 0))
        changed = logr.abs() > 1e-12
        item = matched["item_code"].fillna("").astype(str)
        group = item.where(item.map(subclass_of) != "", "g" + matched["tuik_category"].astype(str))
        n_changed = changed.groupby(group).transform("sum")
        group = group.where(n_changed >= _TUKEY_MIN_GROUP, "g" + matched["tuik_category"].astype(str))
        x = logr if rule == "tukey" else ratio
        q = x[changed].groupby(group[changed]).quantile([0.25, 0.5, 0.75]).unstack()
        nan = pd.Series(np.nan, index=matched.index)
        q1, q2, q3 = ((group.map(q[k]) if not q.empty else nan) for k in (0.25, 0.5, 0.75))
        if rule == "tukey":
            iqr = q3 - q1
            out = (logr < q1 - _TUKEY_K * iqr) | (logr > q3 + _TUKEY_K * iqr)
        else:
            floor = (_QUARTILE_A * q2).abs()
            out = ((ratio - q2) > _QUARTILE_C * np.maximum(q3 - q2, floor)) | \
                  ((q2 - ratio) > _QUARTILE_C * np.maximum(q2 - q1, floor))
        return (changed & out).fillna(False) | logr.isna()
    raise ValueError(f"unknown outlier rule {rule!r}; use one of {OUTLIER_RULES}")


def _drop_collapsed_stores(matched: pd.DataFrame, df_past: pd.DataFrame, min_share: float) -> pd.DataFrame:
    """Remove (store, sector) pairs whose matched products fall below min_share of their
    earlier-period products (a scraper change or partial scrape, not a price change)."""
    if matched.empty or not min_share:
        return matched
    keys = ["store", "sector"]
    n_past = df_past.groupby(keys)["canonical_key"].nunique()
    n_match = matched.groupby(keys)["canonical_key"].nunique().reindex(n_past.index, fill_value=0)
    share = n_match / n_past
    bad = share[(n_past >= _MIN_MATCH_BASE) & (share < min_share) & (n_match > 0)]
    if bad.empty:
        return matched
    for (store, sector), sh in bad.items():
        logger.warning(
            "  match-collapse guard: %s (%s) dropped — only %d of %d earlier products matched (%.0f %%)",
            store, sector, n_match[(store, sector)], n_past[(store, sector)], sh * 100,
        )
    drop = matched.set_index(keys).index.isin(bad.index)
    return matched.loc[~drop]


def _gmean_pct(rel: pd.Series) -> float:
    """Geometric mean of percentage relatives, as a percentage."""
    return float(np.expm1(np.log1p(rel.astype(float) / 100.0).mean()) * 100.0)


def _compute_metrics(
    df_current: pd.DataFrame,
    df_past: pd.DataFrame,
    outlier: str = "band",
    threshold: float | None = None,
    cross_store: str = "mean",
    min_match_share: float | None = None,
) -> tuple[pd.DataFrame, float | None, float | None, float | None, float | None, dict, dict]:
    """Match products of two dates and compute the product-level metrics.

    outlier     : "band" (default; ratio outside [1/(1+T), 1+T], T = threshold or
                  _OUTLIER_THRESHOLD), "none", or "tukey" (see _outlier_mask).
    cross_store : how one product's relatives in several stores/sectors are combined:
                  "mean" (default, arithmetic) or "geomean" (geometric, Jevons-consistent).
    min_match_share : match-collapse guard (default _MIN_MATCH_SHARE; 0 disables).
    """
    if df_past.empty:
        return pd.DataFrame(), None, None, None, None, {}, {}
    if threshold is None:
        threshold = _OUTLIER_THRESHOLD

    merge_keys = ["store", "canonical_key", "tuik_category", "sector"]
    past_sub = df_past[merge_keys + ["price"]].rename(columns={"price": "past_price"})
    matched = df_current.merge(past_sub, on=merge_keys, how="inner")
    matched = _drop_collapsed_stores(matched, df_past,
                                     _MIN_MATCH_SHARE if min_match_share is None else min_match_share)

    if matched.empty:
        return pd.DataFrame(), None, None, None, None, {}, {}

    # Relative change per (store, product): percentage form
    matched["relative"] = (matched["price"] / matched["past_price"] - 1) * 100
    matched["relative"] = matched["relative"].replace([float("inf"), float("-inf")], pd.NA)

    # Drop outliers likely caused by scraping errors (e.g. prices recorded at 10× scale).
    n_before_outlier = matched["relative"].notna().sum()
    matched.loc[_outlier_mask(matched, outlier, threshold), "relative"] = pd.NA
    matched.loc[matched["relative"].isna(), ["price", "past_price"]] = pd.NA
    n_dropped = n_before_outlier - matched["relative"].notna().sum()
    if n_dropped:
        logger.info("  Outlier filter (%s): dropped %d product-store pairs", outlier, n_dropped)

    rel_agg = "mean" if cross_store == "mean" else _gmean_pct
    # Step 1: average across stores → one row per (canonical_key, tuik_category, sector).
    # Tracks price and past_price so we can build a deduped price index later.
    product_rel = (
        matched
        .groupby(["canonical_key", "tuik_category", "sector"], as_index=False)
        .agg(
            product_key=("product_key", "first"),
            store=("store", lambda s: ",".join(sorted(s.unique()))),
            item_code=("item_code", "first"),
            relative=("relative", rel_agg),
            price=("price", "mean"),
            past_price=("past_price", "mean"),
        )
    )

    # Step 2: collapse across sectors → one row per (canonical_key, tuik_category).
    # HomeGoods and ConstructionSupplies both map to TUIK "05"; without this second
    # groupby the same physical product would count twice in all overall metrics.
    product_deduped = (
        product_rel[product_rel["relative"].notna()]
        .groupby(["canonical_key", "tuik_category"], as_index=False)
        .agg(
            product_key=("product_key", "first"),
            item_code=("item_code", "first"),
            relative=("relative", rel_agg),
            price=("price", "mean"),
            past_price=("past_price", "mean"),
        )
    )

    # basic_index: basket-level sum ratio using deduped product prices
    sum_cur  = product_deduped["price"].sum()
    sum_past = product_deduped["past_price"].sum()
    basic_index = float((sum_cur / sum_past - 1) * 100) if sum_past else None

    # avg_inflation: arithmetic mean of per-product relatives (deduped)
    valid_rel = product_deduped["relative"].dropna()
    avg_inflation = float(valid_rel.mean()) if not valid_rel.empty else None

    # median_inflation: median of per-product relatives (deduped)
    median_inflation = float(valid_rel.median()) if not valid_rel.empty else None

    # Distribution stats: nonzero median + share increased/decreased/unchanged
    dist_stats = _dist_stats(valid_rel)

    # tuik_weighted: category-level TUIK-weighted average (deduped)
    cat_rel = product_deduped.groupby("tuik_category")["relative"].mean()
    present_codes = list(cat_rel.dropna().index)
    # Product-based group 04 items (utilities, fuels, maintenance) represent only the non-rent
    # part of group 04, so they carry (1 − _RENT_SHARE_OF_04) of its weight here.
    raw_w = {c: TUIK_WEIGHTS[c]["weight"] * ((1 - _RENT_SHARE_OF_04) if c == "04" else 1.0)
             for c in present_codes if c in TUIK_WEIGHTS}
    total_w = sum(raw_w.values())
    norm_w = {c: w / total_w * 100.0 for c, w in raw_w.items()} if total_w else {}
    missing_codes = [c for c in TUIK_WEIGHTS if c not in present_codes]
    if missing_codes:
        missing_weight = sum(TUIK_WEIGHTS[c]["weight"] for c in missing_codes)
        logger.debug(
            "tuik_weighted: %d TUIK categories absent (%s, combined weight %.2f%%) — "
            "their weight is redistributed proportionally to tracked categories.",
            len(missing_codes), ",".join(sorted(missing_codes)), missing_weight,
        )
    tuik_weighted = (
        float(sum(cat_rel[c] * norm_w[c] / 100.0 for c in norm_w if pd.notna(cat_rel.get(c))))
        if norm_w else None
    )

    # Per-category metrics: derive s_basic from product_deduped (deduped prices per category)
    sector_metrics: dict[str, dict] = {}
    for code, grp in product_deduped.groupby("tuik_category"):
        s_cur  = grp["price"].sum()
        s_past = grp["past_price"].sum()
        s_basic = float((s_cur / s_past - 1) * 100) if s_past else None
        s_rel = grp["relative"].dropna()
        s_avg = float(s_rel.mean()) if not s_rel.empty else None
        s_median = float(s_rel.median()) if not s_rel.empty else None
        s_median_nonzero = _dist_stats(s_rel)["median_nonzero"]
        sector_metrics[str(code)] = {
            "basic_index": s_basic,
            "avg_inflation": s_avg,
            "median_inflation": s_median,
            "median_inflation_nonzero": s_median_nonzero,
        }

    return product_deduped, basic_index, avg_inflation, median_inflation, tuik_weighted, sector_metrics, dist_stats


# ── TÜİK-method CPI on the full COICOP weight tree ────────────────────────────

_RENT_SUBCLASS = "04110"   # "Actual rental payments made by tenants for main residence"


ELEMENTARY_FORMULAS = ("jevons", "carli", "dutot", "median")


def _tuik_cpi(products: pd.DataFrame, rent_rel: float | None = None, elementary: str = "jevons") -> dict:
    """Subclass-weighted CPI change following TÜİK's index structure.

    products   : one row per deduplicated product with `item_code` (7-digit COICOP)
                 and `relative` (% change); output of _compute_metrics.
    rent_rel   : % change of rent; enters as subclass 04110 when given.
    elementary : formula of the item (elementary aggregate) relative: "jevons"
                 (default, geometric mean of price ratios), "carli" (arithmetic mean
                 of ratios), "dutot" (ratio of mean prices) or "median" (median ratio).

    Method
      1. Elementary aggregate = 7-digit item. Its relative is the Jevons index
         (geometric mean of product price ratios), as TÜİK uses for elementary
         aggregates.
      2. Subclass (5-digit, the most detailed level with published weights) =
         unweighted mean of its item relatives (TÜİK does not publish item weights).
      3. Upper levels (class 4 → group 3 → division 2 → all items) = Laspeyres-type
         weighted mean of child relatives with the 2026 basket weights. Children
         without data are left out and their weight is redistributed inside the
         parent, i.e. a missing subclass is imputed with its class's movement,
         a missing class with its group's, and so on up the tree.
    Products without a valid code in the 2026 basket are excluded and counted.

    Returns dict with:
      headline       % change of all items (None when nothing is covered)
      nodes          {code: % change} for every covered node at levels 2–5
      coverage_pct   share of basket weight (subclass level) observed directly
      n_items, n_subclasses, n_products, n_unclassified
    """
    empty = {"headline": None, "nodes": {}, "coverage_pct": 0.0, "n_items": 0,
             "n_subclasses": 0, "n_products": 0, "n_unclassified": 0}
    if elementary not in ELEMENTARY_FORMULAS:
        raise ValueError(f"unknown elementary formula {elementary!r}; use one of {ELEMENTARY_FORMULAS}")
    cols = ["item_code", "relative"] + (["price", "past_price"] if elementary == "dutot" else [])
    if products is None or products.empty or "item_code" not in products:
        df = pd.DataFrame(columns=cols)
    else:
        df = products[cols].dropna(subset=["relative"]).copy()
    df["item_code"] = df["item_code"].fillna("").astype(str)
    df["sub"] = df["item_code"].map(subclass_of)
    n_unclassified = int((df["sub"] == "").sum())
    df = df[df["sub"] != ""]

    sub_rel: dict[str, float] = {}
    n_items = 0
    if not df.empty:
        ratio = df["relative"].astype(float) / 100.0 + 1.0
        by_item = ["sub", "item_code"]
        if elementary == "jevons":
            item_rel = np.expm1(np.log(ratio).groupby([df["sub"], df["item_code"]]).mean())
        elif elementary == "carli":
            item_rel = ratio.groupby([df["sub"], df["item_code"]]).mean() - 1.0
        elif elementary == "median":
            item_rel = ratio.groupby([df["sub"], df["item_code"]]).median() - 1.0
        else:  # dutot
            sums = df.groupby(by_item)[["price", "past_price"]].sum()
            item_rel = (sums["price"] / sums["past_price"] - 1.0).dropna()
        n_items = len(item_rel)
        sub_rel = item_rel.groupby(level=0).mean().to_dict()                    # fraction
    if rent_rel is not None and pd.notna(rent_rel):
        sub_rel[_RENT_SUBCLASS] = rent_rel / 100.0
    if not sub_rel:
        return {**empty, "n_unclassified": n_unclassified}

    nodes: dict[str, float] = dict(sub_rel)
    level_rel = sub_rel
    for lvl in (4, 3, 2, 0):
        acc: dict[str, list[float]] = {}
        for code, r in level_rel.items():
            w = WEIGHT_TREE.get(code, 0.0)
            if w <= 0:
                continue
            a = acc.setdefault(code[:lvl], [0.0, 0.0])
            a[0] += w * r
            a[1] += w
        level_rel = {code: s / w for code, (s, w) in acc.items() if w > 0}
        if lvl:
            nodes.update(level_rel)

    headline = level_rel.get("")
    coverage = sum(SUBCLASS_WEIGHTS.get(c, 0.0) for c in sub_rel)
    return {
        "headline": headline * 100.0 if headline is not None else None,
        "nodes": {c: r * 100.0 for c, r in nodes.items()},
        "coverage_pct": coverage / sum(SUBCLASS_WEIGHTS.values()) * 100.0,
        "n_items": n_items,
        "n_subclasses": len(sub_rel),
        "n_products": int(len(df)),
        "n_unclassified": n_unclassified,
    }


def _core_measures(cpi: dict, trim_pct: float = 8.0) -> dict:
    """Weighted median and trimmed mean over the observed subclasses of a _tuik_cpi result.

    Cleveland Fed style: subclasses are sorted by their % change; the weighted median is
    the change at 50% of cumulative (observed, renormalised) weight; the trimmed mean drops
    trim_pct % of weight from each tail (8 % → the Cleveland Fed 16 % trimmed mean) and
    takes the weighted mean of the rest.
    """
    subs = [(r, SUBCLASS_WEIGHTS[c]) for c, r in cpi.get("nodes", {}).items()
            if len(c) == 5 and SUBCLASS_WEIGHTS.get(c, 0) > 0 and pd.notna(r)]
    if not subs:
        return {"weighted_median": None, "trimmed_mean": None}
    subs.sort()
    rel = np.array([r for r, _ in subs], dtype=float)
    w = np.array([w for _, w in subs], dtype=float)
    w = w / w.sum()
    cum_hi = np.cumsum(w)
    cum_lo = cum_hi - w
    wmed = float(rel[np.searchsorted(cum_hi, 0.5)])
    lo, hi = trim_pct / 100.0, 1.0 - trim_pct / 100.0
    kept = np.clip(np.minimum(cum_hi, hi) - np.maximum(cum_lo, lo), 0.0, None)  # weight left per subclass
    tmean = float((rel * kept).sum() / kept.sum()) if kept.sum() > 0 else None
    return {"weighted_median": wmed, "trimmed_mean": tmean}


# ── Main calculate function ───────────────────────────────────────────────────

def calculate_turkey_inflation(
    target_date: str | None = None,
    compare_date: str | None = None,
) -> None:
    if target_date:
        base_date = datetime.strptime(target_date, "%Y-%m-%d")
    else:
        base_date = datetime.today()
    today_str = base_date.strftime("%Y-%m-%d")

    logger.info("Loading current data for %s …", today_str)
    df_current, stores_today, n_before = _load_all_stores(today_str)

    if df_current.empty:
        logger.warning("No data found for %s — aborting.", today_str)
        return

    logger.info(
        "Loaded %d stores, %d raw rows, %d unique (store, product) pairs",
        len(stores_today), n_before, len(df_current),
    )

    # Compute rent cities once — used for coverage log, summary metadata, and every interval.
    rent_cities = _rent_city_prices(today_str)

    # Coverage is reported from product data only; group 04 (rent) is not included here
    # because it only enters metrics when past rent data is also available for the interval.
    present_codes = list(df_current["tuik_category"].unique())
    coverage_pct, coverage_str = _coverage_report(present_codes)
    full_coverage_pct, _ = _coverage_report(present_codes + (["04"] if rent_cities else []))
    logger.info("\n%s", coverage_str)
    if rent_cities:
        logger.info(
            "  Rent data present for %s (%d source/city pairs, group 04 weight %.2f%%) "
            "— will be included in tuik_weighted_full when past data allows.",
            today_str, len(rent_cities), TUIK_WEIGHTS["04"]["weight"],
        )

    _OUT_DIR.mkdir(parents=True, exist_ok=True)

    if compare_date:
        intervals = {"compare": compare_date}
        effective_compare_date = compare_date
    else:
        intervals = {
            f"{days}d": (base_date - timedelta(days=days)).strftime("%Y-%m-%d")
            for days in [15, 30]
        }
        effective_compare_date = min(intervals.values())

    category_store_counts = df_current.groupby("tuik_category")["store"].nunique()
    category_product_counts = df_current.groupby("tuik_category")["canonical_key"].nunique()

    summary_row: dict = {
        "date": today_str,
        "compare_date": effective_compare_date,
        "n_stores": len(stores_today),
        "n_products_raw": n_before,  # store×product row count before intra-store dedup
        "n_products_deduped": int(df_current[["canonical_key", "tuik_category"]].drop_duplicates().shape[0]),
        "basket_coverage_pct": round(coverage_pct, 2),
        "basket_coverage_full_pct": round(full_coverage_pct, 2),
    }
    for code, cnt in category_store_counts.items():
        summary_row[f"n_stores_{code}"] = int(cnt)
    if rent_cities:
        summary_row["n_stores_04"] = len(rent_cities)
    for code, cnt in category_product_counts.items():
        summary_row[f"n_products_{code}"] = int(cnt)

    # Detail base: one row per unique (canonical_key, tuik_category) at current date
    detail_base = (
        df_current
        .groupby(["canonical_key", "tuik_category", "sector"], as_index=False)
        .agg(
            product_key=("product_key", "first"),
            store=("store", lambda s: ",".join(sorted(s.unique()))),
        )
    )

    for label, past_str in intervals.items():
        logger.info("Computing interval %s (vs %s) …", label, past_str)
        df_past, _, _ = _load_all_stores(past_str)

        if df_past.empty:
            logger.info("  No past data for %s — skipping interval %s.", past_str, label)
            for key in ["avg_inflation", "median_inflation", "median_inflation_nonzero",
                        "pct_increased", "pct_decreased", "pct_unchanged",
                        "basic_index", "tuik_weighted_products",
                        "tuik_weighted_full", "n_products_matched",
                        "tuik_cpi", "tuik_cpi_full", "tuik_cpi_coverage_pct"]:
                summary_row[f"{key}_{label}"] = None
            continue

        product_deduped, basic_idx, avg_inf, median_inf, tuik_w_products, sector_metrics, dist_stats = _compute_metrics(df_current, df_past)

        # Attach per-product relative to detail frame
        if not product_deduped.empty:
            rel_col = product_deduped[["canonical_key", "tuik_category", "relative"]].rename(
                columns={"relative": f"relative_{label}"}
            )
            detail_base = detail_base.merge(rel_col, on=["canonical_key", "tuik_category"], how="left")

        summary_row[f"avg_inflation_{label}"] = avg_inf
        summary_row[f"median_inflation_{label}"] = median_inf
        summary_row[f"median_inflation_nonzero_{label}"] = dist_stats.get("median_nonzero")
        summary_row[f"pct_increased_{label}"] = dist_stats.get("pct_increased")
        summary_row[f"pct_decreased_{label}"] = dist_stats.get("pct_decreased")
        summary_row[f"pct_unchanged_{label}"] = dist_stats.get("pct_unchanged")
        summary_row[f"basic_index_{label}"] = basic_idx
        summary_row[f"tuik_weighted_products_{label}"] = tuik_w_products
        summary_row[f"n_products_matched_{label}"] = len(product_deduped)

        # Pass pre-loaded current prices — avoids re-reading disk on every interval.
        rent_inf = _rent_relative(rent_cities, past_str)

        if rent_inf is not None and tuik_w_products is not None:
            cat_rel = product_deduped.groupby("tuik_category")["relative"].mean()
            cat_rel_full = cat_rel.copy()
            # group 04 = TÜİK-weighted mix of rent and the product-based 04 items (utilities, fuels…)
            if pd.notna(cat_rel_full.get("04")):
                cat_rel_full["04"] = _RENT_SHARE_OF_04 * rent_inf + (1 - _RENT_SHARE_OF_04) * cat_rel_full["04"]
            else:
                cat_rel_full["04"] = rent_inf
            present_all = list(cat_rel_full.dropna().index)
            norm_w_all = normalised_weights(present_all)
            tuik_w_full = float(sum(
                cat_rel_full[c] * norm_w_all[c] / 100.0
                for c in norm_w_all
                if pd.notna(cat_rel_full.get(c))
            )) if norm_w_all else tuik_w_products
        else:
            tuik_w_full = tuik_w_products
        summary_row[f"tuik_weighted_full_{label}"] = tuik_w_full

        # Subclass-weighted CPI on the full 2026 COICOP weight tree (TÜİK method).
        cpi = _tuik_cpi(product_deduped)
        cpi_full = _tuik_cpi(product_deduped, rent_inf) if rent_inf is not None else cpi
        summary_row[f"tuik_cpi_{label}"] = cpi["headline"]
        summary_row[f"tuik_cpi_full_{label}"] = cpi_full["headline"]
        summary_row[f"tuik_cpi_coverage_pct_{label}"] = round(cpi_full["coverage_pct"], 2)
        for code, val in cpi_full["nodes"].items():
            if len(code) == 2:
                summary_row[f"tuik_cpi_{code}_{label}"] = val

        # Per-category breakdown
        for code, m in sector_metrics.items():
            summary_row[f"avg_inflation_{code}_{label}"] = m["avg_inflation"]
            summary_row[f"median_inflation_{code}_{label}"] = m["median_inflation"]
            summary_row[f"median_inflation_nonzero_{code}_{label}"] = m["median_inflation_nonzero"]
            summary_row[f"basic_index_{code}_{label}"] = m["basic_index"]
        if rent_inf is not None:
            # Stored under its own key to distinguish from product-level avg_inflation columns.
            summary_row[f"rent_inflation_04_{label}"] = rent_inf

        logger.info(
            "  [%s] basic_index=%s  avg=%s  tuik_products=%s  tuik_full=%s  tuik_cpi_full=%s (coverage %.1f%%)",
            label,
            f"{basic_idx:.3f}%" if basic_idx is not None else "N/A",
            f"{avg_inf:.3f}%"   if avg_inf is not None else "N/A",
            f"{tuik_w_products:.3f}%" if tuik_w_products is not None else "N/A",
            f"{tuik_w_full:.3f}%"     if tuik_w_full is not None else "N/A",
            f"{cpi_full['headline']:.3f}%" if cpi_full["headline"] is not None else "N/A",
            cpi_full["coverage_pct"],
        )

    detail_file = _OUT_DIR / f"turkey_inflation_{today_str}.csv"
    detail_base.to_csv(detail_file, index=False, encoding="utf-8")
    logger.info("Saved per-product detail: %s", detail_file)

    summary_file = _OUT_DIR / "turkey_inflation_summary.csv"
    df_new = pd.DataFrame([summary_row])
    try:
        if summary_file.exists():
            df_existing = pd.read_csv(summary_file)
            compare_str = str(summary_row["compare_date"])
            same = (df_existing["date"] == today_str) & (
                df_existing["compare_date"].astype(str) == compare_str
            )
            df_existing = df_existing[~same]
            df_final = pd.concat([df_existing, df_new], ignore_index=True)
            df_final = df_final.sort_values("date").reset_index(drop=True)
            df_final.to_csv(summary_file, index=False, encoding="utf-8")
        else:
            df_new.to_csv(summary_file, index=False, encoding="utf-8")
        logger.info("Updated summary: %s", summary_file)
    except Exception as e:
        logger.error("Failed to write summary: %s", e)


# ── Monthly TÜİK-style CPI ────────────────────────────────────────────────────
#
# TÜİK collects prices throughout the month and compares monthly average prices.
# This mode does the same with the daily scrapes:
#   * monthly price of a (store, product) = mean of its daily prices in the month
#   * month-over-month (MoM) change = matched-product comparison of month M with
#     M-1, aggregated with _tuik_cpi (subclass weights, Jevons items)
#   * MoM changes are chained into an index (first month with data = 100);
#     year-over-year (YoY) and year-to-date (YTD) are read off that index, as TÜİK
#     does, instead of matching products twelve months apart.
# A month stays "provisional" (month-to-date average) until _FINAL_AFTER_DAYS
# days of the next month have passed, then it is computed once more as "final"
# and not recomputed afterwards unless --recompute is given.

_MONTHLY_SUMMARY = _OUT_DIR / "turkey_cpi_monthly.csv"
_FIRST_MONTH = "2026-02"     # first month with scraped data; index base (=100)
_FINAL_AFTER_DAYS = 3        # late scrapes / the audit's 2-day backfill land by then
_MONTH_KEYS = ["store", "canonical_key", "tuik_category", "sector"]
_MAIN_CODES = sorted(TUIK_WEIGHTS)


def _month_add(month: str, k: int) -> str:
    y, m = map(int, month.split("-"))
    m += k
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return f"{y:04d}-{m:02d}"


def _month_end(month: str) -> datetime:
    return datetime.strptime(_month_add(month, 1) + "-01", "%Y-%m-%d") - timedelta(days=1)


def _load_day(date_str: str) -> tuple[str, pd.DataFrame, dict[str, float]]:
    """Worker: one day's deduplicated product pool and rent city means."""
    df, _, _ = _load_all_stores(date_str)
    return date_str, df, _rent_city_prices(date_str)


def _load_month_average(
    month: str,
    until: datetime,
    workers: int,
    anchor: dict | None = None,
    compute_chain: bool = False,
) -> dict | None:
    """Average price per (store, product) and rent per (source, city) over the month's days.

    When `compute_chain=True`, also compounds day-over-day TÜİK-weighted CPI links across the
    month starting from `anchor` (the last available day of the preceding month) in the same
    single streaming pass over the daily files.
    """
    from concurrent.futures import ProcessPoolExecutor

    start = datetime.strptime(month + "-01", "%Y-%m-%d")
    last = min(_month_end(month), until)
    days = [(start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range((last - start).days + 1)]
    if not days:
        return None
    logger.info("Loading %s: %d days with %d workers …", month, len(days), workers)

    acc: pd.DataFrame | None = None
    rent_acc: dict[str, list[float]] = {}
    days_with_data: list[str] = []
    last_day_df: pd.DataFrame | None = None
    last_day_rent: dict[str, float] = {}

    prev_day_str: str | None = anchor.get("last_day") if (compute_chain and anchor) else None
    prev_day_df: pd.DataFrame | None = anchor.get("last_day_df") if (compute_chain and anchor) else None
    prev_day_rent: dict[str, float] = dict(anchor.get("last_day_rent") or {}) if (compute_chain and anchor) else {}
    chain_full = 1.0
    chain_prod = 1.0
    chain_rent = 1.0
    has_chain_full = False
    has_chain_prod = False
    has_chain_rent = False
    chain_n_days = 0
    chain_nodes_full: dict[str, float] = {}
    chain_nodes_prod: dict[str, float] = {}

    with ProcessPoolExecutor(max_workers=workers) as ex:
        for date_str, df, rent in ex.map(_load_day, days):
            for city, price in rent.items():
                rent_acc.setdefault(city, []).append(price)
            if rent:
                last_day_rent = rent
            if df.empty:
                continue
            days_with_data.append(date_str)
            last_day_df = df

            if compute_chain:
                if prev_day_df is not None and not prev_day_df.empty:
                    prod_deduped, _, _, _, _, _, _ = _compute_metrics(df, prev_day_df)
                    own = (
                        prod_deduped[
                            prod_deduped["item_code"].astype(str).str[:2]
                            == prod_deduped["tuik_category"].astype(str)
                        ]
                        if not prod_deduped.empty
                        else prod_deduped
                    )
                    cpi_d = _tuik_cpi(own)
                    rent_d = (
                        _rent_change(rent, prev_day_rent, prev_day_str or "")
                        if (rent and prev_day_rent)
                        else None
                    )
                    cpi_d_full = _tuik_cpi(own, rent_d) if rent_d is not None else cpi_d
                    if cpi_d_full["headline"] is not None:
                        chain_full *= 1.0 + cpi_d_full["headline"] / 100.0
                        has_chain_full = True
                        chain_n_days += 1
                    if cpi_d["headline"] is not None:
                        chain_prod *= 1.0 + cpi_d["headline"] / 100.0
                        has_chain_prod = True
                    if rent_d is not None:
                        chain_rent *= 1.0 + rent_d / 100.0
                        has_chain_rent = True
                    for code, val in cpi_d_full["nodes"].items():
                        if val is not None and pd.notna(val):
                            chain_nodes_full[code] = chain_nodes_full.get(code, 1.0) * (1.0 + val / 100.0)
                    for code, val in cpi_d["nodes"].items():
                        if val is not None and pd.notna(val):
                            chain_nodes_prod[code] = chain_nodes_prod.get(code, 1.0) * (1.0 + val / 100.0)
                prev_day_str = date_str
                prev_day_df = df
                if rent:
                    prev_day_rent = rent

            part = df[_MONTH_KEYS + ["product_key", "item_code", "price"]].assign(n=1)
            part = part.rename(columns={"price": "price_sum"})
            acc = part if acc is None else (
                pd.concat([acc, part], ignore_index=True)
                .groupby(_MONTH_KEYS, as_index=False)
                .agg(product_key=("product_key", "first"), item_code=("item_code", "first"),
                     price_sum=("price_sum", "sum"), n=("n", "sum"))
            )
    if acc is None:
        return None
    acc["price"] = acc["price_sum"] / acc["n"]
    chained = None
    if compute_chain:
        chained = {
            "headline": (chain_full - 1.0) * 100.0 if has_chain_full else None,
            "headline_products": (chain_prod - 1.0) * 100.0 if has_chain_prod else None,
            "rent": (chain_rent - 1.0) * 100.0 if has_chain_rent else None,
            "n_days": chain_n_days,
            "nodes": {c: (f - 1.0) * 100.0 for c, f in chain_nodes_full.items()},
            "nodes_products": {c: (f - 1.0) * 100.0 for c, f in chain_nodes_prod.items()},
        }
    logger.info("  %s: %d days with data, %d (store, product) pairs", month, len(days_with_data), len(acc))
    return {
        "prices": acc.drop(columns=["price_sum", "n"]),
        "rent": {c: sum(v) / len(v) for c, v in rent_acc.items()},
        "n_days": len(days_with_data),
        "last_day": max(days_with_data),
        "last_day_df": last_day_df,
        "last_day_rent": last_day_rent,
        "chained": chained,
    }


def _monthly_change(month: str, cur: dict, prev: dict) -> tuple[dict, pd.DataFrame]:
    """MoM row for the monthly summary and the per-node detail table."""
    product_deduped, basic_idx, avg_inf, _, tuik_w, _, dist = _compute_metrics(cur["prices"], prev["prices"])
    rent_inf = _rent_change(cur["rent"], prev["rent"], _month_add(month, -1))
    cpi = _tuik_cpi(product_deduped)
    cpi_full = _tuik_cpi(product_deduped, rent_inf) if rent_inf is not None else cpi
    chained = cur.get("chained") or {}
    ch_nodes = chained.get("nodes") or {}
    ch_nodes_prod = chained.get("nodes_products") or {}

    row = {
        "month": month,
        "compare_month": _month_add(month, -1),
        "n_days": cur["n_days"],
        "n_days_compare": prev["n_days"],
        "data_until": cur["last_day"],
        "n_products_matched": len(product_deduped),
        "n_items": cpi_full["n_items"],
        "n_subclasses": cpi_full["n_subclasses"],
        "n_products_unclassified": cpi_full["n_unclassified"],
        "coverage_pct": round(cpi_full["coverage_pct"], 2),
        "cpi_mom": cpi_full["headline"],
        "chained_cpi_mom": chained.get("headline"),
        "cpi_mom_products": cpi["headline"],
        "chained_cpi_mom_products": chained.get("headline_products"),
        "rent_mom": rent_inf,
        "chained_rent_mom": chained.get("rent"),
        "chained_n_days": chained.get("n_days"),
        "basic_index_mom": basic_idx,
        "avg_inflation_mom": avg_inf,
        "tuik_weighted_products_mom": tuik_w,
        "median_inflation_nonzero_mom": dist.get("median_nonzero"),
        "pct_increased": dist.get("pct_increased"),
        "pct_decreased": dist.get("pct_decreased"),
    }
    for code in _MAIN_CODES:
        row[f"mom_{code}"] = cpi_full["nodes"].get(code)
    for code in _MAIN_CODES:
        row[f"chained_mom_{code}"] = ch_nodes.get(code)

    detail = pd.DataFrame(
        [
            {
                "code": code,
                "level": len(code),
                "name_en": CODE_NAMES.get(code, ("", ""))[1],
                "name_tr": CODE_NAMES.get(code, ("", ""))[0],
                "weight": WEIGHT_TREE.get(code),
                "mom_pct": cpi_full["nodes"].get(code),
                "chained_mom_pct": ch_nodes.get(code),
                "mom_products_pct": cpi["nodes"].get(code),
                "chained_mom_products_pct": ch_nodes_prod.get(code),
            }
            for code in sorted(WEIGHT_TREE)
        ]
    )
    return row, detail


def _rebuild_chain(df: pd.DataFrame) -> pd.DataFrame:
    """Chain Normal and Chained MoM changes into index levels (base month = 100) and derive YoY / YTD.

    Missing division changes are imputed with the headline change for that month
    so division indices stay chained. A month without a headline change breaks
    the chain (index left empty from there on).
    """
    df = df.sort_values("month").reset_index(drop=True)
    level: float | None = None
    ch_level: float | None = None
    ch_prod_level: float | None = None
    group_level: dict[str, float | None] = {c: None for c in _MAIN_CODES}
    ch_group_level: dict[str, float | None] = {c: None for c in _MAIN_CODES}
    idx, ch_idx, ch_prod_idx = [], [], []
    gidx = {c: [] for c in _MAIN_CODES}
    ch_gidx = {c: [] for c in _MAIN_CODES}

    for _, r in df.iterrows():
        mom = r.get("cpi_mom")
        ch_mom = r.get("chained_cpi_mom")
        ch_prod_mom = r.get("chained_cpi_mom_products")

        if r["month"] == _FIRST_MONTH:
            level = 100.0
            ch_level = 100.0
            ch_prod_level = 100.0
            group_level = {c: 100.0 for c in _MAIN_CODES}
            ch_group_level = {c: 100.0 for c in _MAIN_CODES}
        else:
            if level is None or mom is None or pd.isna(mom):
                level = None
                group_level = {c: None for c in _MAIN_CODES}
            else:
                level = level * (1 + mom / 100)
                for c in _MAIN_CODES:
                    g = r.get(f"mom_{c}")
                    g = mom if g is None or pd.isna(g) else g
                    group_level[c] = group_level[c] * (1 + g / 100) if group_level[c] is not None else None

            if ch_level is None or ch_mom is None or pd.isna(ch_mom):
                ch_level = None
                ch_group_level = {c: None for c in _MAIN_CODES}
            else:
                ch_level = ch_level * (1 + ch_mom / 100)
                for c in _MAIN_CODES:
                    cg = r.get(f"chained_mom_{c}")
                    cg = ch_mom if cg is None or pd.isna(cg) else cg
                    ch_group_level[c] = ch_group_level[c] * (1 + cg / 100) if ch_group_level[c] is not None else None

            if ch_prod_level is None or ch_prod_mom is None or pd.isna(ch_prod_mom):
                ch_prod_level = None
            else:
                ch_prod_level = ch_prod_level * (1 + ch_prod_mom / 100)

        idx.append(level)
        ch_idx.append(ch_level)
        ch_prod_idx.append(ch_prod_level)
        for c in _MAIN_CODES:
            gidx[c].append(group_level[c])
            ch_gidx[c].append(ch_group_level[c])

    df["index"] = idx
    df["chained_index"] = ch_idx
    df["chained_index_products"] = ch_prod_idx
    for c in _MAIN_CODES:
        df[f"index_{c}"] = gidx[c]
    for c in _MAIN_CODES:
        df[f"chained_index_{c}"] = ch_gidx[c]

    by_month = df.set_index("month")

    def _ratio(col: str, month: str, base_month: str) -> float | None:
        if base_month not in by_month.index or col not in by_month.columns:
            return None
        a, b = by_month.at[month, col], by_month.at[base_month, col]
        if a is None or b is None or pd.isna(a) or pd.isna(b) or b == 0:
            return None
        return (a / b - 1) * 100

    df["cpi_yoy"] = [_ratio("index", m, _month_add(m, -12)) for m in df["month"]]
    df["cpi_ytd"] = [_ratio("index", m, f"{int(m[:4]) - 1}-12") for m in df["month"]]
    df["chained_cpi_yoy"] = [_ratio("chained_index", m, _month_add(m, -12)) for m in df["month"]]
    df["chained_cpi_ytd"] = [_ratio("chained_index", m, f"{int(m[:4]) - 1}-12") for m in df["month"]]
    for c in _MAIN_CODES:
        df[f"yoy_{c}"] = [_ratio(f"index_{c}", m, _month_add(m, -12)) for m in df["month"]]
    return df


def _update_main_readme(df: pd.DataFrame) -> None:
    """Update the Monthly Inflation section in the root README.md."""
    readme_path = _PROJECT_ROOT / "README.md"
    if not readme_path.exists() or df.empty:
        return
    start_marker = "<!-- MONTHLY_INFLATION_START -->"
    end_marker = "<!-- MONTHLY_INFLATION_END -->"
    text = readme_path.read_text(encoding="utf-8")
    if start_marker not in text or end_marker not in text:
        return

    def _f(v, nd=2, signed=False):
        if v is None or pd.isna(v):
            return "–"
        val = float(val_raw) if (val_raw := v) is not None else 0.0
        if abs(val) < 1e-12:
            val = 0.0
        return f"{val:+.{nd}f}%" if signed else f"{val:.{nd}f}"

    def _n(v):
        return "–" if v is None or pd.isna(v) else f"{int(v):,}"

    lines = [
        start_marker,
        "## Monthly Inflation (TÜİK-Weighted CPI — Normal vs. Chained)",
        "",
        "> Updated automatically on the 1st of every month via [`.github/workflows/monthly_inflation.yml`](.github/workflows/monthly_inflation.yml) | "
        "CSV: [`turkey_cpi_monthly.csv`](Inflations/Datas/Final_Reports/turkey_cpi_monthly.csv) | "
        "Methodology: [Normal vs. Chained Monthly Inflation](#normal-monthly-average-vs-chained-monthly-inflation)",
        "",
        "| Month | Status | Normal MoM % | Chained MoM % | Normal Ex-Rent % | Chained Ex-Rent % | Normal Index (`2026-02=100`) | Chained Index (`2026-02=100`) | Coverage % | Matched Products | Days |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    sorted_df = df.sort_values("month", ascending=False)
    for _, r in sorted_df.head(13).iterrows():
        lines.append(
            f"| `{r['month']}` | {r.get('status', '–')} | "
            f"**{_f(r.get('cpi_mom'), signed=True)}** | **{_f(r.get('chained_cpi_mom'), signed=True)}** | "
            f"{_f(r.get('cpi_mom_products'), signed=True)} | {_f(r.get('chained_cpi_mom_products'), signed=True)} | "
            f"{_f(r.get('index'))} | {_f(r.get('chained_index'))} | "
            f"{_f(r.get('coverage_pct'), 1)}% | {_n(r.get('n_products_matched'))} | {_n(r.get('n_days'))} |"
        )

    # Render Category-by-Category Normal vs. Chained breakdown for the latest complete month
    valid_months = sorted_df[sorted_df["cpi_mom"].notna()]
    complete_months = valid_months[
        (valid_months["status"] == "final") | (valid_months["n_days"].fillna(0) >= 25)
    ]
    cat_row = complete_months.iloc[0] if not complete_months.empty else (valid_months.iloc[0] if not valid_months.empty else None)
    if cat_row is not None:
        m_label = cat_row["month"]
        lines.extend([
            "",
            f"### Category Breakdown (`{m_label}`) — Normal vs. Chained Inflation",
            "",
            f"> Full COICOP subclass breakdown CSV: [`turkey_cpi_monthly_{m_label}.csv`](Inflations/Datas/Final_Reports/turkey_cpi_monthly_{m_label}.csv)",
            "",
            "| Code | Category | Weight | Normal MoM % | Chained MoM % |",
            "| :---: | :--- | :---: | :---: | :---: |",
        ])
        for code in _MAIN_CODES:
            en_name = CODE_NAMES.get(code, ("", code))[1] or TUIK_WEIGHTS[code]["name"]
            wt = TUIK_WEIGHTS[code]["weight"]
            norm_v = _f(cat_row.get(f"mom_{code}"), signed=True)
            chain_v = _f(cat_row.get(f"chained_mom_{code}"), signed=True)
            lines.append(f"| `{code}` | {en_name} | `{wt:.2f}%` | **{norm_v}** | **{chain_v}** |")
        lines.append(
            f"| **Total** | **Monthly Headline Inflation (Full CPI, incl. Rent)** | **`100.00%`** | "
            f"**{_f(cat_row.get('cpi_mom'), signed=True)}** | **{_f(cat_row.get('chained_cpi_mom'), signed=True)}** |"
        )
        lines.append(
            f"| **Ex-Rent** | **Monthly Inflation (Products Only, excl. Rent)** | — | "
            f"**{_f(cat_row.get('cpi_mom_products'), signed=True)}** | **{_f(cat_row.get('chained_cpi_mom_products'), signed=True)}** |"
        )

    lines.append(end_marker)
    block = "\n".join(lines)

    before = text.split(start_marker, 1)[0]
    after = text.split(end_marker, 1)[1]
    readme_path.write_text(before + block + after, encoding="utf-8")
    logger.info("Updated root README.md with monthly Normal vs Chained CPI tables")


def _write_step_summary(df: pd.DataFrame) -> None:
    """Append a markdown table to the GitHub Actions job summary when available."""
    import os
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path or df.empty:
        return

    def f(v, nd=2):
        return "–" if v is None or pd.isna(v) else f"{v:.{nd}f}"

    def n(v):
        return "" if v is None or pd.isna(v) else str(int(v))

    lines = [
        "## Web-based CPI (TÜİK 2026 weights — Normal vs. Chained)",
        "",
        "| Month | Status | Normal MoM % | Chained MoM % | Normal Index | Chained Index | Coverage % | Matched products | Days |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for _, r in df.sort_values("month", ascending=False).head(13).iterrows():
        lines.append(
            f"| {r['month']} | {r['status']} | {f(r.get('cpi_mom'))} | {f(r.get('chained_cpi_mom'))} | "
            f"{f(r.get('index'))} | {f(r.get('chained_index'))} | {f(r.get('coverage_pct'), 1)} | "
            f"{n(r.get('n_products_matched'))} | {n(r.get('n_days'))} |"
        )
    with open(path, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def _monthly_plan(months: list[str] | None, today: str | None, recompute: bool):
    """Returns (today as datetime, existing monthly summary, months to compute)."""
    now = datetime.strptime(today, "%Y-%m-%d") if today else datetime.today()
    now = now.replace(hour=0, minute=0, second=0, microsecond=0)
    existing = (
        pd.read_csv(_MONTHLY_SUMMARY, dtype={"month": str, "compare_month": str})
        if _MONTHLY_SUMMARY.exists() else pd.DataFrame(columns=["month", "status"])
    )
    if months:
        return now, existing, sorted(set(months))
    final_done = set(existing.loc[existing["status"] == "final", "month"])
    targets, m = [], _FIRST_MONTH
    while m <= now.strftime("%Y-%m"):
        if recompute or m not in final_done:
            targets.append(m)
        m = _month_add(m, 1)
    return now, existing, targets


def months_with_data_needed(months: list[str] | None = None, today: str | None = None,
                            recompute: bool = False) -> list[str]:
    """Months whose raw files a monthly run reads (targets and the month before each)."""
    _, _, targets = _monthly_plan(months, today, recompute)
    need = set(targets) | {_month_add(m, -1) for m in targets if m > _FIRST_MONTH}
    return sorted(need)


def calculate_monthly_cpi(
    months: list[str] | None = None,
    today: str | None = None,
    recompute: bool = False,
    workers: int | None = None,
    update_readme: bool = False,
) -> pd.DataFrame:
    """Compute (or refresh) monthly CPI rows and rewrite the monthly summary.

    Without `months`, every month from _FIRST_MONTH up to the current one that is
    not yet final is computed; the current month is provisional.
    """
    import os
    workers = workers or min(os.cpu_count() or 2, 8)
    now, existing, targets = _monthly_plan(months, today, recompute)
    current_month = now.strftime("%Y-%m")
    if not targets:
        logger.info("All months up to %s are final — nothing to do.", current_month)
        _write_step_summary(existing)
        if update_readme:
            _update_main_readme(existing)
        return existing

    _OUT_DIR.mkdir(parents=True, exist_ok=True)
    cache: dict[str, dict | None] = {}

    def month_avg(month: str, anchor: dict | None = None, compute_chain: bool = False) -> dict | None:
        if month not in cache or (compute_chain and cache[month] is not None and cache[month].get("chained") is None):
            cache[month] = _load_month_average(month, now, workers, anchor=anchor, compute_chain=compute_chain)
        return cache[month]

    new_rows = []
    for month in targets:
        status = "final" if now >= _month_end(month) + timedelta(days=_FINAL_AFTER_DAYS) else "provisional"
        if month == _FIRST_MONTH:
            cur = month_avg(month, anchor=None, compute_chain=False)
            new_rows.append({"month": month, "status": status, "n_days": cur["n_days"] if cur else 0,
                             "data_until": cur["last_day"] if cur else None})
            continue
        prev = month_avg(_month_add(month, -1), anchor=None, compute_chain=False)
        cur = month_avg(month, anchor=prev, compute_chain=True)
        if prev is not None:
            prev["last_day_df"] = None
        # Keep the cache to the two months a sequential backfill needs.
        for k in [k for k in cache if k < _month_add(month, -1)]:
            del cache[k]
        if not cur or not prev:
            logger.warning("%s: no data for %s — MoM not computed.", month,
                           month if not cur else _month_add(month, -1))
            new_rows.append({"month": month, "status": status, "n_days": cur["n_days"] if cur else 0})
            continue
        row, detail = _monthly_change(month, cur, prev)
        row["status"] = status
        new_rows.append(row)
        detail.to_csv(_OUT_DIR / f"turkey_cpi_monthly_{month}.csv", index=False, encoding="utf-8")
        logger.info(
            "%s [%s]: Normal MoM %s | Chained MoM %s (products: normal %s, chained %s; rent %s), coverage %.1f%%, %d products matched",
            month, status,
            f"{row['cpi_mom']:.2f}%" if row["cpi_mom"] is not None else "N/A",
            f"{row['chained_cpi_mom']:.2f}%" if row.get("chained_cpi_mom") is not None else "N/A",
            f"{row['cpi_mom_products']:.2f}%" if row["cpi_mom_products"] is not None else "N/A",
            f"{row['chained_cpi_mom_products']:.2f}%" if row.get("chained_cpi_mom_products") is not None else "N/A",
            f"{row['rent_mom']:.2f}%" if row["rent_mom"] is not None else "N/A",
            row["coverage_pct"], row["n_products_matched"],
        )

    new_df = pd.DataFrame(new_rows)
    keep = existing[~existing["month"].isin(new_df["month"])] if not existing.empty else existing
    out = pd.concat([keep, new_df], ignore_index=True) if not keep.empty else new_df
    derived = (
        ["index", "chained_index", "chained_index_products", "cpi_yoy", "cpi_ytd", "chained_cpi_yoy", "chained_cpi_ytd"]
        + [f"index_{c}" for c in _MAIN_CODES]
        + [f"chained_index_{c}" for c in _MAIN_CODES]
        + [f"yoy_{c}" for c in _MAIN_CODES]
    )
    out = _rebuild_chain(out.drop(columns=[c for c in derived if c in out.columns]))
    lead = [
        "month", "status",
        "cpi_mom", "chained_cpi_mom",
        "cpi_mom_products", "chained_cpi_mom_products",
        "cpi_yoy", "chained_cpi_yoy",
        "cpi_ytd", "chained_cpi_ytd",
        "index", "chained_index", "chained_index_products",
        "coverage_pct",
    ]
    out = out[[c for c in lead if c in out.columns] + [c for c in out.columns if c not in lead]]
    out.to_csv(_MONTHLY_SUMMARY, index=False, encoding="utf-8")
    logger.info("Updated monthly summary: %s", _MONTHLY_SUMMARY)
    _write_step_summary(out)
    if update_readme:
        _update_main_readme(out)
    return out

# ── CLI ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Turkey-wide inflation calculator")
    parser.add_argument(
        "--date", default=None,
        help="Target (current) date in YYYY-MM-DD format (default: today)",
    )
    parser.add_argument(
        "--compare", default=None,
        help="Comparison (past) date in YYYY-MM-DD format for a single arbitrary interval",
    )
    parser.add_argument(
        "--monthly", action="store_true",
        help="TÜİK-style monthly CPI (monthly average prices, MoM chained into YoY/YTD); "
             "computes every month that is not final yet",
    )
    parser.add_argument(
        "--month", action="append", default=None, metavar="YYYY-MM",
        help="With --monthly: compute only this month (repeatable)",
    )
    parser.add_argument(
        "--recompute", action="store_true",
        help="With --monthly: recompute months already marked final",
    )
    parser.add_argument(
        "--workers", type=int, default=None,
        help="With --monthly: processes used to load days in parallel",
    )
    parser.add_argument(
        "--list-months", action="store_true",
        help="With --monthly: only print the months whose raw data the run needs (for CI sparse checkout)",
    )
    parser.add_argument(
        "--update-readme", action="store_true",
        help="With --monthly: update the Monthly Inflation table in root README.md",
    )
    args = parser.parse_args()

    if args.list_months:
        print(" ".join(months_with_data_needed(args.month, today=args.date, recompute=args.recompute)))
        sys.exit(0)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )
    if args.monthly or args.month:
        calculate_monthly_cpi(args.month, today=args.date, recompute=args.recompute, workers=args.workers, update_readme=args.update_readme)
    else:
        calculate_turkey_inflation(args.date, args.compare)
