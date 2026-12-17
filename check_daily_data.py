#!/usr/bin/env python3
"""
check_daily_data.py — Universal Daily Scraping Audit & Matrix Tracker

Audits whether daily price datasets were collected across all categories.
Generates:
  1. Per-category day-by-day matrix CSVs:
     InflationItems/Logs/Audit/categories/{category}_daily_status.csv
     (Tracks row-by-row scrapers and day-by-day status: SUCCESS, MISSING, EMPTY)
  2. Master all-categories matrix CSV:
     InflationItems/Logs/Audit/all_categories_daily_status.csv
  3. Master audit history CSV:
     InflationItems/Logs/Audit/daily_audit_history.csv
  4. Daily summary reports:
     InflationItems/Logs/Audit/daily_report_YYYY-MM-DD.txt (.json)
     including "possibly stale" warnings: a store whose file today is byte-identical to its
     files of the previous days (a scraper that re-saves an old file reports SUCCESS otherwise).

Usage:
    python check_daily_data.py                     # Audit today across all categories
    python check_daily_data.py --date 2026-10-17   # Audit specific date
    python check_daily_data.py --backfill 7        # Backfill matrix for last 7 days
    python check_daily_data.py --category 13       # Audit only Group 13
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
    ISTANBUL_TZ = ZoneInfo("Europe/Istanbul")
except Exception:
    ISTANBUL_TZ = timezone(timedelta(hours=3))


def get_istanbul_now() -> datetime:
    """Returns current datetime in Europe/Istanbul timezone (UTC+3)."""
    return datetime.now(ISTANBUL_TZ)


BASE_DIR = Path(__file__).resolve().parent
DATAS_DIR = BASE_DIR / "InflationItems" / "Datas"
AUDIT_LOG_DIR = BASE_DIR / "InflationItems" / "Logs" / "Audit"
CATEGORIES_LOG_DIR = AUDIT_LOG_DIR / "categories"
AUDIT_HISTORY_CSV = AUDIT_LOG_DIR / "daily_audit_history.csv"
ALL_CATEGORIES_MATRIX_CSV = AUDIT_LOG_DIR / "all_categories_daily_status.csv"
DAILY_INFLATION_CSV = AUDIT_LOG_DIR / "daily_inflation_summary.csv"


ALL_13_CATEGORIES = [
    "01_Food",
    "02_Alcohol_Tobacco",
    "03_Clothing",
    "04_Housing",
    "05_Furnishings",
    "06_Health",
    "07_Transport",
    "08_Communication",
    "09_Recreation",
    "10_Education",
    "11_Restaurants",
    "12_Insurance",
    "13_Personal_Care",
]

# Stores explicitly included (if a category is present, ONLY these stores are audited)
INCLUDED_STORES = {
    "04_Housing": {
        "aski", "armut", "aygaz", "baskentgaz", "epdk", "emlakjet", "hepsiemlak",
        "igdas", "iski", "izsu", "ipragaz", "izmirgaz", "komurdeposu", "milangaz",
        "mogaz", "odunal", "odunmarket", "tki", "tetik", "ulusoy", "yakgelsin",
    },
    "11_Restaurants": {
        "ankara üniversitesi", "başkent üniversitesi", "bilkent üniversitesi",
        "özyeğin üniversitesi", "istanbul beykent üniversitesi", "i̇stanbul beykent üniversitesi",
        "istanbul teknik üniversitesi", "i̇stanbul teknik üniversitesi", "ankara", "antalya",
        "bursa", "diyarbakir", "erzurum", "gaziantep", "istanbul", "i̇stanbul", "izmir", "i̇zmir",
        "konya", "trabzon", "burger king", "domino's", "komagene", "köfteci yusuf",
        "little caesars", "mcdonald's", "oses çiğ köfte", "simit sarayı", "starbucks", "tavuk dünyası",
        "akdenizuniversitesi", "bingoluniversitesi", "anzelha", "aşkana mantı", "askana manti",
        "pizza bulls", "publin", "terra pizza",
    },
}

# Stores explicitly excluded from audit per category (e.g. decommissioned/dormant scrapers)
EXCLUDED_STORES = {
    "01_Food": {"onur", "sozsanal", "sözsanal"},
    "02_Alcohol_Tobacco": {"karekod"},
    "03_Clothing": {"inflationdata"},
    "05_Furnishings": {"nalburdayim", "nalburdayım"},
    "06_Health": {
        "dentist",
        "diagnostic&surgical services",
        "physical_therapy",
        "medicine&glasses&lenses",
        "medicine_glasses_lenses",
        "doctor",
    },
    "08_Communication": {"vatancomputer", "vatan computer", "teknoraks", "egemek", "tod"},
    "09_Recreation": {"kitapyurdu"},
    "12_Insurance": {"akbank", "garantibbva", "garanti", "isbank", "isbankasi", "işbankası"},
    "13_Personal_Care": {"boyner"},
}

# Subpaths or path patterns that should be excluded (e.g. decommissioned nested subdirectories)
EXCLUDED_STORE_PATHS = {
    "06_Health": {"0613102_contact_lenses", "0613102"},
    "07_Transport": {"datas", "motor_bicyle_car"},
    "11_Restaurants": {
        "archive", "accommodation", "food and beverage",
        "restaurants and accommodation", "traveltourism",
        "restaurantmealpricesvenuehallrentalfees",
    },
}


def is_store_excluded(category: str, store_name: str) -> bool:
    """Checks whether a store in a given category is excluded from audit tracking."""
    s = store_name.strip().replace("\\", "/")
    parts = [p.strip() for p in s.split("/") if p.strip()]
    if not parts:
        return False

    cat = category.strip()
    if not cat or cat not in ALL_13_CATEGORIES:
        if parts[0] in ALL_13_CATEGORIES:
            cat = parts[0]

    parts_lower = [p.lower() for p in parts]
    excluded_paths = EXCLUDED_STORE_PATHS.get(cat, set())
    if any(p in excluded_paths for p in parts_lower):
        return True

    base_name = parts_lower[-1]
    if cat in INCLUDED_STORES:
        if base_name not in INCLUDED_STORES[cat]:
            return True
    if base_name in EXCLUDED_STORES.get(cat, set()):
        return True
    return False


def count_csv_rows(file_path: Path) -> int:
    """Fast row counter for CSV files (excluding header)."""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            count = sum(1 for line in f if line.strip())
            return max(0, count - 1)
    except Exception:
        return 0


def get_all_store_dirs(category_filter: str | None = None) -> list[Path]:
    """Discovers all store directories across all 13 official categories."""
    if not DATAS_DIR.exists():
        return []

    cats_to_check = ALL_13_CATEGORIES
    if category_filter:
        filt = category_filter.strip().lower()
        cats_to_check = [c for c in ALL_13_CATEGORIES if filt in c.lower()]

    all_stores = []
    for cat in cats_to_check:
        cat_dir = DATAS_DIR / cat
        if not cat_dir.exists():
            continue
        stores = set()
        for csv_file in cat_dir.glob("**/*.csv"):
            store_dir = csv_file.parent
            if store_dir == cat_dir or store_dir.name in ALL_13_CATEGORIES:
                continue
            rel_store_str = store_dir.relative_to(cat_dir).as_posix()
            if is_store_excluded(cat, rel_store_str) or is_store_excluded(cat, store_dir.name):
                # e.g. 04_Housing/Hepsiemlak/<city>/: the cities are not on the allow-list, but
                # their included parent is the store. Audit the parent instead of dropping them.
                parent = _included_parent(cat, cat_dir, store_dir)
                if parent is not None:
                    stores.add(parent)
                continue
            stores.add(store_dir)
        all_stores.extend(sorted(list(stores)))

    return all_stores


def _included_parent(cat: str, cat_dir: Path, store_dir: Path) -> Path | None:
    """Nearest ancestor of an excluded folder that is itself on the category's allow-list
    (INCLUDED_STORES), e.g. Hepsiemlak for 04_Housing/Hepsiemlak/Adana. None otherwise."""
    allowed = INCLUDED_STORES.get(cat)
    if not allowed:
        return None
    p = store_dir.parent
    while p != cat_dir and cat_dir in p.parents:
        rel = p.relative_to(cat_dir).as_posix()
        if p.name.lower() in allowed and not is_store_excluded(cat, rel):
            return p
        p = p.parent
    return None


def _subfolder_files(store_dir: Path, category: str, pattern: str) -> list[Path]:
    """Files for the date in subfolders that are not audited on their own (e.g. one folder per
    city under Hepsiemlak). Used only when the store folder has no file of its own that day."""
    cat_dir = DATAS_DIR / category
    out = []
    for f in sorted(store_dir.rglob(pattern)):
        if f.parent == store_dir:
            continue
        if is_store_excluded(category, f.parent.relative_to(cat_dir).as_posix()):
            out.append(f)
    return out


def get_active_store_dirs(days_cutoff: int = 7, category_filter: str | None = None) -> list[Path]:
    """Alias for backwards compatibility, returns all known store directories across categories."""
    return get_all_store_dirs(category_filter=category_filter)


def audit_store(store_dir: Path, target_date: str) -> dict:
    """Checks if a store directory contains a valid CSV for the target date."""
    rel_path = store_dir.relative_to(DATAS_DIR)
    parts = rel_path.parts
    category = parts[0]
    subcategory = "/".join(parts[1:-1]) if len(parts) > 2 else ""
    store_name = parts[-1]

    pattern = f"*{target_date}*.csv"
    matches = list(store_dir.glob(pattern))

    if not matches:
        sub = _subfolder_files(store_dir, category, pattern)
        if sub:
            rows = sum(count_csv_rows(f) for f in sub)
            return {
                "category": category,
                "subcategory": subcategory,
                "store": store_name,
                "relative_dir": str(rel_path),
                "status": "SUCCESS" if rows > 0 else "EMPTY",
                "file_name": f"{len(sub)} files in subfolders",
                "file_path": "",
                "row_count": rows,
                "file_size_kb": round(sum(f.stat().st_size for f in sub) / 1024.0, 1),
            }

    if not matches:
        return {
            "category": category,
            "subcategory": subcategory,
            "store": store_name,
            "relative_dir": str(rel_path),
            "status": "MISSING",
            "file_name": "",
            "file_path": "",
            "row_count": 0,
            "file_size_kb": 0.0,
        }

    target_file = max(matches, key=lambda f: f.stat().st_size)
    size_bytes = target_file.stat().st_size
    size_kb = round(size_bytes / 1024.0, 1)
    rows = count_csv_rows(target_file)

    status = "SUCCESS" if rows > 0 else "EMPTY"

    return {
        "category": category,
        "subcategory": subcategory,
        "store": store_name,
        "relative_dir": str(rel_path),
        "status": status,
        "file_name": target_file.name,
        "file_path": str(target_file),
        "row_count": rows,
        "file_size_kb": size_kb,
    }


def update_matrix_file(matrix_path: Path, target_date: str, scraper_status_map: dict[str, str], row_header: str = "scraper") -> None:
    """
    Updates or creates a day-by-day status matrix CSV.
    Columns: [row_header, date1, date2, ..., target_date]
    Rows: Each scraper with its status for that day.
    """
    matrix_path.parent.mkdir(parents=True, exist_ok=True)

    data = {}  # scraper -> {date: status_string}
    dates = []

    if matrix_path.exists():
        try:
            with open(matrix_path, "r", encoding="utf-8-sig") as f:
                reader = csv.reader(f)
                header = next(reader, None)
                if header and len(header) > 1:
                    dates = header[1:]
                    for row in reader:
                        if not row:
                            continue
                        item_name = row[0]
                        data[item_name] = {d: val for d, val in zip(dates, row[1:])}
        except Exception:
            data = {}
            dates = []

    if target_date not in dates:
        dates.append(target_date)
        dates.sort()

    for item_name, status_str in scraper_status_map.items():
        if item_name not in data:
            data[item_name] = {}
        data[item_name][target_date] = status_str

    # Clean up any excluded scrapers or stray category names from historical rows
    category_names_set = set(ALL_13_CATEGORIES) | {c.lower() for c in ALL_13_CATEGORIES}
    category_from_path = matrix_path.stem.replace("_daily_status", "")
    for item_name in list(data.keys()):
        if item_name in category_names_set:
            data.pop(item_name, None)
            continue
        cat = category_from_path if category_from_path in ALL_13_CATEGORIES else item_name.split("/")[0]
        store = item_name.split("/")[-1]
        if is_store_excluded(cat, item_name) or is_store_excluded(cat, store):
            data.pop(item_name, None)
            continue

    with open(matrix_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([row_header] + dates)
        for item_name in sorted(data.keys()):
            row = [item_name] + [data[item_name].get(d, "N/A") for d in dates]
            writer.writerow(row)


def get_previous_day_data(target_date: str, compare_date: str | None = None) -> tuple[str | None, dict[str, dict]]:
    """
    Finds the reference comparison date (calendar yesterday or latest prior date with audit data)
    and loads the store status and row counts for that date.
    Returns: (ref_date, prev_data_map)
    where prev_data_map keys are relative_dir strings (e.g. '01_Food/CarrefourSA')
    as well as (category, store) tuples.
    """
    ref_date = compare_date
    all_dates = []
    history_records_by_date = {}

    if AUDIT_HISTORY_CSV.exists():
        try:
            with open(AUDIT_HISTORY_CSV, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    d = r.get("date")
                    if not d:
                        continue
                    if d not in history_records_by_date:
                        history_records_by_date[d] = []
                    history_records_by_date[d].append(r)
            all_dates = sorted(list(history_records_by_date.keys()))
        except Exception:
            history_records_by_date = {}
            all_dates = []

    if not ref_date:
        # Try calendar yesterday first
        calendar_yesterday = None
        try:
            dt = datetime.strptime(target_date, "%Y-%m-%d")
            calendar_yesterday = (dt - timedelta(days=1)).strftime("%Y-%m-%d")
        except Exception:
            pass

        if calendar_yesterday and calendar_yesterday in history_records_by_date:
            ref_date = calendar_yesterday
        else:
            prior_dates = [d for d in all_dates if d < target_date]
            if prior_dates:
                ref_date = prior_dates[-1]
            elif calendar_yesterday:
                ref_date = calendar_yesterday

    if not ref_date:
        return None, {}

    prev_data = {}
    if ref_date in history_records_by_date:
        for r in history_records_by_date[ref_date]:
            sub = r.get("subcategory", "")
            cat = r.get("category", "")
            store = r.get("store", "")
            rel_dir = f"{cat}/{sub}/{store}" if sub else f"{cat}/{store}"
            try:
                row_cnt = int(r.get("row_count", 0))
            except (ValueError, TypeError):
                row_cnt = 0
            entry = {
                "category": cat,
                "subcategory": sub,
                "store": store,
                "relative_dir": rel_dir,
                "status": r.get("status", ""),
                "row_count": row_cnt,
            }
            prev_data[rel_dir] = entry
            prev_data[(cat, store)] = entry
    else:
        # Fallback to scanning disk for ref_date if history not yet present
        all_stores = get_all_store_dirs()
        for s_dir in all_stores:
            res = audit_store(s_dir, ref_date)
            prev_data[res["relative_dir"]] = res
            prev_data[(res["category"], res["store"])] = res

    return ref_date, prev_data


STALE_MIN_DAYS = 3        # flag a file identical to the files of the previous 2+ collected days
STALE_LOOKBACK_DAYS = 90
STALE_MAX_GAP_DAYS = 3    # stop looking back after this many consecutive days without a file


def _file_md5(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def detect_stale_files(
    results: list[dict],
    target_date: str,
    min_days: int = STALE_MIN_DAYS,
    min_rows: int = 10,
) -> list[dict]:
    """
    Stores whose file for target_date is byte-identical to their files of the previous
    collected days. A scraper that fails and re-saves an old file still reports SUCCESS
    with a normal row count, so its prices look frozen (0 % inflation) until someone looks.
    Fixed tariff lists can legitimately stay identical for weeks; large retail catalogues
    cannot. Only files are compared (size first, then MD5), never their contents.
    """
    warnings = []
    day0 = datetime.strptime(target_date, "%Y-%m-%d")
    for r in results:
        if r.get("status") != "SUCCESS" or not r.get("file_path") or r.get("row_count", 0) < min_rows:
            continue
        cur = Path(r["file_path"])
        store_dir = cur.parent
        try:
            size = cur.stat().st_size
        except OSError:
            continue
        cur_hash = None
        same, since, gap = 0, target_date, 0
        for i in range(1, STALE_LOOKBACK_DAYS + 1):
            d = (day0 - timedelta(days=i)).strftime("%Y-%m-%d")
            prev = list(store_dir.glob(f"*{d}*.csv"))
            if not prev:
                gap += 1
                if gap > STALE_MAX_GAP_DAYS:
                    break
                continue
            gap = 0
            prev_file = max(prev, key=lambda f: f.stat().st_size)
            if prev_file.stat().st_size != size:
                break
            cur_hash = cur_hash or _file_md5(cur)
            if _file_md5(prev_file) != cur_hash:
                break
            same += 1
            since = d
        if same + 1 >= min_days:
            warnings.append({
                "category": r.get("category", ""),
                "subcategory": r.get("subcategory", ""),
                "store": r.get("store", ""),
                "relative_dir": r.get("relative_dir", ""),
                "identical_since": since,
                "identical_files": same + 1,
                "row_count": r.get("row_count", 0),
            })
    warnings.sort(key=lambda w: (w["identical_files"], w["row_count"]), reverse=True)
    return warnings


def detect_data_loss_warnings(
    results: list[dict],
    prev_data: dict[str, dict],
    loss_threshold_pct: float = 10.0,
    min_rows: int = 10,
) -> list[dict]:
    """
    Identifies scrapers where data was collected today (status == SUCCESS and row_count > 0),
    but the row count dropped by >= loss_threshold_pct compared to the reference day.
    """
    warnings = []
    for r in results:
        # Only check scrapers where data was collected today
        if r.get("status") != "SUCCESS" or r.get("row_count", 0) <= 0:
            continue

        rel_dir = r.get("relative_dir", "")
        cat = r.get("category", "")
        store = r.get("store", "")

        prev_entry = prev_data.get(rel_dir) or prev_data.get((cat, store))
        if not prev_entry:
            continue

        # If reference day was not SUCCESS, we don't treat today as a drop
        if prev_entry.get("status") != "SUCCESS":
            continue

        prev_rows = prev_entry.get("row_count", 0)
        curr_rows = r.get("row_count", 0)

        if prev_rows < min_rows:
            continue

        if curr_rows < prev_rows:
            loss_rows = prev_rows - curr_rows
            drop_pct = (loss_rows / prev_rows) * 100.0
            if drop_pct >= loss_threshold_pct:
                warnings.append({
                    "category": cat,
                    "subcategory": r.get("subcategory", ""),
                    "store": store,
                    "relative_dir": rel_dir,
                    "prev_rows": prev_rows,
                    "curr_rows": curr_rows,
                    "loss_rows": loss_rows,
                    "drop_pct": round(drop_pct, 1),
                })

    # Sort by largest percentage drop, then largest absolute loss
    warnings.sort(key=lambda x: (x["drop_pct"], x["loss_rows"]), reverse=True)
    return warnings


def _compute_interval_metrics(ti, df_cur, rent_cities, target_date: str, compare_date: str) -> dict | None:
    """Computes inflation metrics for a single (target_date, compare_date) pair."""
    from tuik_config import ITEM_CODES, SUBCLASS_WEIGHTS, TUIK_WEIGHTS, normalised_weights

    df_past, _, _ = ti._load_all_stores(compare_date)
    if df_past.empty:
        return None

    product_deduped, basic_idx, avg_inf, median_inf, tuik_w_products, sector_metrics, dist_stats = ti._compute_metrics(df_cur, df_past)
    if product_deduped.empty:
        return None

    # Restrict COICOP CPI & subcategory coverage to each category's own folder (no cross-store spillover)
    own_folder_products = product_deduped[
        product_deduped["item_code"].astype(str).str[:2] == product_deduped["tuik_category"].astype(str)
    ]

    cpi = ti._tuik_cpi(own_folder_products)
    rent_inf = ti._rent_relative(rent_cities, compare_date)
    cpi_full = ti._tuik_cpi(own_folder_products, rent_inf) if rent_inf is not None else cpi

    tuik_w_full = tuik_w_products
    if rent_inf is not None and tuik_w_products is not None:
        cat_rel = product_deduped.groupby("tuik_category")["relative"].mean()
        cat_rel_full = cat_rel.copy()
        if ti.pd.notna(cat_rel_full.get("04")):
            cat_rel_full["04"] = ti._RENT_SHARE_OF_04 * rent_inf + (1 - ti._RENT_SHARE_OF_04) * cat_rel_full["04"]
        else:
            cat_rel_full["04"] = rent_inf
        present_all = list(cat_rel_full.dropna().index)
        norm_w_all = normalised_weights(present_all)
        if norm_w_all:
            tuik_w_full = float(sum(
                cat_rel_full[c] * norm_w_all[c] / 100.0
                for c in norm_w_all
                if ti.pd.notna(cat_rel_full.get(c))
            ))

    matched_items = set(own_folder_products.loc[own_folder_products["relative"].notna(), "item_code"].astype(str)) - {""}
    if rent_inf is not None:
        matched_items.add("0411001")

    categories = {}
    total_cov_items = 0
    total_all_items = 0
    for code in sorted(TUIK_WEIGHTS.keys()):
        cpi_val = cpi_full["nodes"].get(code)
        sec = sector_metrics.get(code, {})
        all_subs = [s for s in SUBCLASS_WEIGHTS if s.startswith(code)]
        cov_subs = [s for s in all_subs if s in cpi_full["nodes"]]
        total_sub_w = sum(SUBCLASS_WEIGHTS[s] for s in all_subs)
        cov_sub_w = sum(SUBCLASS_WEIGHTS[s] for s in cov_subs)
        subcat_cov_pct = (cov_sub_w / total_sub_w * 100.0) if total_sub_w > 0 else 0.0
        all_items = [i for i in ITEM_CODES if i.startswith(code)]
        cov_items = [i for i in all_items if i in matched_items]
        total_cov_items += len(cov_items)
        total_all_items += len(all_items)
        categories[code] = {
            "name": TUIK_WEIGHTS[code].get("name", code),
            "weight": TUIK_WEIGHTS[code].get("weight", 0.0),
            "cpi": cpi_val,
            "avg": sec.get("avg_inflation"),
            "dutot": sec.get("basic_index"),
            "n_products": int((product_deduped["tuik_category"] == code).sum()),
            "subcat_cov_pct": round(subcat_cov_pct, 1),
            "subcat_cov_count": len(cov_subs),
            "subcat_total_count": len(all_subs),
            "item_cov_count": len(cov_items),
            "item_total_count": len(all_items),
        }

    return {
        "compare_date": compare_date,
        "n_products_matched": int(len(product_deduped)),
        "item_cov_count": total_cov_items,
        "item_total_count": total_all_items,
        "tuik_cpi_full": cpi_full["headline"],
        "tuik_cpi": cpi["headline"],
        "tuik_weighted_full": tuik_w_full,
        "tuik_weighted_products": tuik_w_products,
        "avg_inflation": avg_inf,
        "basic_index": basic_idx,
        "median_inflation": median_inf,
        "median_inflation_nonzero": dist_stats.get("median_nonzero"),
        "pct_increased": dist_stats.get("pct_increased"),
        "pct_decreased": dist_stats.get("pct_decreased"),
        "pct_unchanged": dist_stats.get("pct_unchanged"),
        "rent_inflation_04": rent_inf,
        "coverage_pct": round(cpi_full["coverage_pct"], 2),
        "categories": categories,
    }


def compute_daily_inflation(target_date: str, compare_date: str | None = None) -> dict | None:
    """Computes daily (1d), weekly (7d), and monthly (30d) inflation metrics via turkey_inflation.py."""
    codes_dir = BASE_DIR / "Inflations" / "Codes"
    if not codes_dir.exists():
        return None
    try:
        import logging
        if str(codes_dir) not in sys.path:
            sys.path.insert(0, str(codes_dir))
        import turkey_inflation as ti
    except Exception as exc:
        print(f"  [inflation] Skipping inflation calculation (engine unavailable: {exc})", file=sys.stderr)
        return None

    base_dt = datetime.strptime(target_date, "%Y-%m-%d")
    intervals_spec = {
        "1d": compare_date or (base_dt - timedelta(days=1)).strftime("%Y-%m-%d"),
        "7d": (base_dt - timedelta(days=7)).strftime("%Y-%m-%d"),
        "30d": (base_dt - timedelta(days=30)).strftime("%Y-%m-%d"),
    }

    prev_level = ti.logger.level
    ti.logger.setLevel(logging.WARNING)
    try:
        df_cur, stores_cur, _ = ti._load_all_stores(target_date)
        if df_cur.empty:
            return None
        rent_cities = ti._rent_city_prices(target_date)

        computed = {}
        for label, past_str in intervals_spec.items():
            res = _compute_interval_metrics(ti, df_cur, rent_cities, target_date, past_str)
            if res is not None:
                computed[label] = res

        if not computed:
            return None

        return {
            "date": target_date,
            "n_stores": len(stores_cur),
            "intervals": computed,
        }
    except Exception as exc:
        print(f"  [inflation] Failed to compute inflation for {target_date}: {exc}", file=sys.stderr)
        return None
    finally:
        ti.logger.setLevel(prev_level)


_CHAIN_COLS = [
    "chained_index_full", "chained_index_products",
    "chained_cum_full", "chained_cum_products",
    "chained_mtd_full", "chained_7d_full", "chained_30d_full",
]


def _parse_float(val) -> float | None:
    if val is None or str(val).strip() == "":
        return None
    try:
        return float(val)
    except Exception:
        return None


def _rebuild_daily_chain(rows: list[dict]) -> list[dict]:
    """Chains daily 1d TÜİK-weighted CPI links into cumulative, MTD, 7d, and 30d chained series."""
    rows = sorted(rows, key=lambda r: r.get("date", ""))
    if not rows:
        return rows

    idx_full = 100.0
    idx_prod = 100.0
    # Seed the day before the first row as base = 100.0
    first_dt = datetime.strptime(rows[0]["date"], "%Y-%m-%d")
    base_date_str = (first_dt - timedelta(days=1)).strftime("%Y-%m-%d")
    idx_full_by_date: dict[str, float] = {base_date_str: 100.0}
    idx_prod_by_date: dict[str, float] = {base_date_str: 100.0}
    mtd_factor: dict[str, float] = {}

    for r in rows:
        d = r.get("date", "")
        r1d_full = _parse_float(r.get("tuik_cpi_full_1d"))
        r1d_prod = _parse_float(r.get("tuik_cpi_1d"))

        if r1d_full is not None:
            idx_full = idx_full * (1.0 + r1d_full / 100.0)
            ym = d[:7]
            mtd_factor[ym] = mtd_factor.get(ym, 1.0) * (1.0 + r1d_full / 100.0)
        if r1d_prod is not None:
            idx_prod = idx_prod * (1.0 + r1d_prod / 100.0)

        idx_full_by_date[d] = idx_full
        idx_prod_by_date[d] = idx_prod

        dt = datetime.strptime(d, "%Y-%m-%d")
        d7 = (dt - timedelta(days=7)).strftime("%Y-%m-%d")
        d30 = (dt - timedelta(days=30)).strftime("%Y-%m-%d")

        c7 = ((idx_full / idx_full_by_date[d7] - 1.0) * 100.0) if d7 in idx_full_by_date else None
        c30 = ((idx_full / idx_full_by_date[d30] - 1.0) * 100.0) if d30 in idx_full_by_date else None
        cmtd = ((mtd_factor[d[:7]] - 1.0) * 100.0) if d[:7] in mtd_factor else None

        r["chained_index_full"] = round(idx_full, 4)
        r["chained_index_products"] = round(idx_prod, 4)
        r["chained_cum_full"] = round(idx_full - 100.0, 4)
        r["chained_cum_products"] = round(idx_prod - 100.0, 4)
        r["chained_mtd_full"] = "" if cmtd is None else round(cmtd, 4)
        r["chained_7d_full"] = "" if c7 is None else round(c7, 4)
        r["chained_30d_full"] = "" if c30 is None else round(c30, 4)

    return rows


def save_daily_inflation_summary(inflation_data: dict) -> None:
    """Upserts a row (1d, 7d, 30d metrics + chained index) into InflationItems/Logs/Audit/daily_inflation_summary.csv."""
    if not inflation_data or not inflation_data.get("intervals"):
        return

    def _fmt(val):
        return "" if val is None else round(float(val), 4)

    interval_labels = ["1d", "7d", "30d"]
    cat_codes = [f"{i:02d}" for i in range(1, 14)]
    interval_metrics = [
        "compare_date", "n_products_matched", "coverage_pct",
        "tuik_cpi_full", "tuik_cpi", "tuik_weighted_full", "tuik_weighted_products",
        "avg_inflation", "basic_index", "median_inflation", "median_inflation_nonzero",
        "pct_increased", "pct_decreased", "pct_unchanged", "rent_inflation_04",
    ]
    fieldnames = ["date", "n_stores"] + _CHAIN_COLS
    for lbl in interval_labels:
        fieldnames.extend(f"{m}_{lbl}" for m in interval_metrics)
    for lbl in interval_labels:
        fieldnames.extend(f"cpi_{c}_{lbl}" for c in cat_codes)
    for lbl in interval_labels:
        fieldnames.extend(f"cov_{c}_{lbl}" for c in cat_codes)

    row = {
        "date": inflation_data["date"],
        "n_stores": inflation_data["n_stores"],
    }
    for lbl in interval_labels:
        idata = inflation_data["intervals"].get(lbl)
        if not idata:
            for m in interval_metrics:
                row[f"{m}_{lbl}"] = ""
            for c in cat_codes:
                row[f"cpi_{c}_{lbl}"] = ""
                row[f"cov_{c}_{lbl}"] = ""
            continue
        row[f"compare_date_{lbl}"] = idata["compare_date"]
        row[f"n_products_matched_{lbl}"] = idata["n_products_matched"]
        row[f"coverage_pct_{lbl}"] = idata["coverage_pct"]
        for m in interval_metrics[3:]:
            row[f"{m}_{lbl}"] = _fmt(idata.get(m))
        for c in cat_codes:
            cinfo = idata.get("categories", {}).get(c, {})
            row[f"cpi_{c}_{lbl}"] = _fmt(cinfo.get("cpi"))
            row[f"cov_{c}_{lbl}"] = _fmt(cinfo.get("subcat_cov_pct"))

    existing = []
    if DAILY_INFLATION_CSV.exists():
        try:
            with open(DAILY_INFLATION_CSV, "r", encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    if r.get("date") != row["date"]:
                        existing.append(r)
        except Exception:
            existing = []

    existing.append(row)
    existing = _rebuild_daily_chain(existing)

    # Attach chained metrics for target_date back onto inflation_data for report rendering
    first_dt = datetime.strptime(existing[0]["date"], "%Y-%m-%d")
    base_date_str = (first_dt - timedelta(days=1)).strftime("%Y-%m-%d")
    for r in existing:
        if r.get("date") == row["date"]:
            inflation_data["chain"] = {
                "base_date": base_date_str,
                "index_full": _parse_float(r.get("chained_index_full")),
                "index_products": _parse_float(r.get("chained_index_products")),
                "cum_full": _parse_float(r.get("chained_cum_full")),
                "cum_products": _parse_float(r.get("chained_cum_products")),
                "mtd_full": _parse_float(r.get("chained_mtd_full")),
                "7d_full": _parse_float(r.get("chained_7d_full")),
                "30d_full": _parse_float(r.get("chained_30d_full")),
            }
            break

    with open(DAILY_INFLATION_CSV, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(existing)


def load_cached_daily_inflation(target_date: str) -> dict | None:
    """Loads previously computed 1d/7d/30d inflation row for target_date from daily_inflation_summary.csv."""
    if not DAILY_INFLATION_CSV.exists():
        return None
    try:
        from tuik_config import TUIK_WEIGHTS
    except Exception:
        try:
            codes_dir = BASE_DIR / "Inflations" / "Codes"
            if str(codes_dir) not in sys.path:
                sys.path.insert(0, str(codes_dir))
            from tuik_config import TUIK_WEIGHTS
        except Exception:
            return None

    def _fval(v):
        if v is None or str(v).strip() == "":
            return None
        try:
            return float(v)
        except Exception:
            return None

    try:
        with open(DAILY_INFLATION_CSV, "r", encoding="utf-8-sig") as f:
            all_rows = list(csv.DictReader(f))
        first_base_date = ""
        if all_rows and all_rows[0].get("date"):
            fdt = datetime.strptime(all_rows[0]["date"], "%Y-%m-%d")
            first_base_date = (fdt - timedelta(days=1)).strftime("%Y-%m-%d")
        for r in all_rows:
            if r.get("date") != target_date:
                continue
            intervals = {}
            for lbl in ["1d", "7d", "30d"]:
                cmp_d = (r.get(f"compare_date_{lbl}") or "").strip()
                if not cmp_d:
                    continue
                cats = {}
                for code in sorted(TUIK_WEIGHTS.keys()):
                    cats[code] = {
                        "name": TUIK_WEIGHTS[code].get("name", code),
                        "weight": TUIK_WEIGHTS[code].get("weight", 0.0),
                        "cpi": _fval(r.get(f"cpi_{code}_{lbl}")),
                        "subcat_cov_pct": _fval(r.get(f"cov_{code}_{lbl}")),
                    }
                intervals[lbl] = {
                    "compare_date": cmp_d,
                    "n_products_matched": int(float(r.get(f"n_products_matched_{lbl}") or 0)),
                    "coverage_pct": float(r.get(f"coverage_pct_{lbl}") or 0.0),
                    "tuik_cpi_full": _fval(r.get(f"tuik_cpi_full_{lbl}")),
                    "tuik_cpi": _fval(r.get(f"tuik_cpi_{lbl}")),
                    "tuik_weighted_full": _fval(r.get(f"tuik_weighted_full_{lbl}")),
                    "tuik_weighted_products": _fval(r.get(f"tuik_weighted_products_{lbl}")),
                    "avg_inflation": _fval(r.get(f"avg_inflation_{lbl}")),
                    "basic_index": _fval(r.get(f"basic_index_{lbl}")),
                    "median_inflation": _fval(r.get(f"median_inflation_{lbl}")),
                    "median_inflation_nonzero": _fval(r.get(f"median_inflation_nonzero_{lbl}")),
                    "pct_increased": _fval(r.get(f"pct_increased_{lbl}")),
                    "pct_decreased": _fval(r.get(f"pct_decreased_{lbl}")),
                    "pct_unchanged": _fval(r.get(f"pct_unchanged_{lbl}")),
                    "rent_inflation_04": _fval(r.get(f"rent_inflation_04_{lbl}")),
                    "categories": cats,
                }
            if intervals:
                chain = None
                if r.get("chained_index_full"):
                    chain = {
                        "base_date": first_base_date,
                        "index_full": _fval(r.get("chained_index_full")),
                        "index_products": _fval(r.get("chained_index_products")),
                        "cum_full": _fval(r.get("chained_cum_full")),
                        "cum_products": _fval(r.get("chained_cum_products")),
                        "mtd_full": _fval(r.get("chained_mtd_full")),
                        "7d_full": _fval(r.get("chained_7d_full")),
                        "30d_full": _fval(r.get("chained_30d_full")),
                    }
                return {
                    "date": target_date,
                    "n_stores": int(float(r.get("n_stores") or 0)),
                    "intervals": intervals,
                    "chain": chain,
                }
    except Exception:
        return None
    return None


def record_audit_results(
    target_date: str,
    results: list[dict],
    checked_at: str,
    loss_warnings: list[dict] | None = None,
    ref_date: str | None = None,
    loss_threshold_pct: float = 10.0,
    inflation_data: dict | None = None,
    stale_warnings: list[dict] | None = None,
) -> None:
    """
    Records audit results:
      - Appends/updates master history CSV
      - Updates per-category day-by-day matrix CSVs
      - Updates master all-categories day-by-day matrix CSV
      - Writes daily summary JSON and text reports
    """
    AUDIT_LOG_DIR.mkdir(parents=True, exist_ok=True)
    CATEGORIES_LOG_DIR.mkdir(parents=True, exist_ok=True)

    # Filter out excluded stores and stray category names
    category_names_set = set(ALL_13_CATEGORIES) | {c.lower() for c in ALL_13_CATEGORIES}
    results = [
        r for r in results
        if not is_store_excluded(r["category"], r["relative_dir"])
        and not is_store_excluded(r["category"], r["store"])
        and r["store"] not in category_names_set
        and r["relative_dir"] not in category_names_set
    ]

    # 1. Update Master History CSV
    fieldnames = [
        "date", "category", "subcategory", "store", "status",
        "row_count", "file_size_kb", "file_name", "checked_at"
    ]

    existing_rows = []
    if AUDIT_HISTORY_CSV.exists():
        try:
            with open(AUDIT_HISTORY_CSV, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    if r.get("date") != target_date:
                        cat = r.get("category", "")
                        store = r.get("store", "")
                        subcat = r.get("subcategory", "")
                        store_ident = f"{subcat}/{store}".strip("/") if subcat else store
                        if is_store_excluded(cat, store_ident) or is_store_excluded(cat, store):
                            continue
                        existing_rows.append(r)
        except Exception:
            existing_rows = []

    for r in results:
        existing_rows.append({
            "date": target_date,
            "category": r["category"],
            "subcategory": r["subcategory"],
            "store": r["store"],
            "status": r["status"],
            "row_count": r["row_count"],
            "file_size_kb": r["file_size_kb"],
            "file_name": r["file_name"],
            "checked_at": checked_at,
        })

    with open(AUDIT_HISTORY_CSV, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_rows)

    # 2. Update Per-Category Day-by-Day Matrices
    by_category = {}
    master_matrix_map = {}

    for r in results:
        cat = r["category"]
        scraper_name = r["relative_dir"].replace(f"{cat}/", "")
        status_display = r["status"]
        if r["status"] == "SUCCESS":
            status_display = f"SUCCESS ({r['row_count']:,})"

        by_category.setdefault(cat, {})[scraper_name] = status_display
        master_matrix_map[r["relative_dir"]] = status_display

    for cat, status_map in by_category.items():
        cat_matrix_file = CATEGORIES_LOG_DIR / f"{cat}_daily_status.csv"
        update_matrix_file(cat_matrix_file, target_date, status_map, row_header="scraper")

    # 3. Update Master All-Categories Matrix
    update_matrix_file(ALL_CATEGORIES_MATRIX_CSV, target_date, master_matrix_map, row_header="category_scraper")

    # 4. Write Daily Markdown Report in reports/ subfolder (single unified report format)
    if inflation_data:
        save_daily_inflation_summary(inflation_data)

    reports_dir = AUDIT_LOG_DIR / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    daily_md_file = reports_dir / f"daily_report_{target_date}.md"
    readme_md_file = AUDIT_LOG_DIR / "README.md"

    md_content = generate_report_markdown(
        target_date,
        results,
        checked_at,
        loss_warnings=loss_warnings,
        ref_date=ref_date,
        loss_threshold_pct=loss_threshold_pct,
        inflation_data=inflation_data,
        stale_warnings=stale_warnings,
    )
    with open(daily_md_file, "w", encoding="utf-8") as f:
        f.write(md_content)
    with open(readme_md_file, "w", encoding="utf-8") as f:
        f.write(md_content)


def render_csv_matrix_as_markdown(csv_path: Path, max_days: int = 7) -> str:
    """Reads a category's _daily_status.csv and converts the last `max_days` columns into a visual Markdown table."""
    if not csv_path.exists():
        return "_Matrix file not generated yet._\n"
    try:
        with open(csv_path, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames or []
            if not fieldnames:
                return ""
            row_key = fieldnames[0]
            date_cols = [c for c in fieldnames[1:]][-max_days:]
            category_names_set = set(ALL_13_CATEGORIES) | {c.lower() for c in ALL_13_CATEGORIES}
            category_from_path = csv_path.stem.replace("_daily_status", "")
            rows = []
            for r in reader:
                val = r.get(row_key, "")
                if not val or val in category_names_set:
                    continue
                cat = category_from_path if category_from_path in ALL_13_CATEGORIES else val.split("/")[0]
                store = val.split("/")[-1]
                if is_store_excluded(cat, val) or is_store_excluded(cat, store):
                    continue
                rows.append(r)

        if not rows or not date_cols:
            return ""

        lines = []
        header = "| Scraper / Source | " + " | ".join(f"`{d}`" for d in date_cols) + " |"
        sep = "| :--- | " + " | ".join(":---:" for _ in date_cols) + " |"
        lines.append(header)
        lines.append(sep)

        for r in rows:
            name = r.get(row_key, "")
            cells = []
            for d in date_cols:
                val = r.get(d, "MISSING")
                if val.startswith("SUCCESS"):
                    cnt = val.replace("SUCCESS", "").strip()
                    cells.append(f"✅ {cnt}")
                elif val == "EMPTY":
                    cells.append("⚠️ EMPTY")
                else:
                    cells.append("❌ MISSING")
            lines.append(f"| `{name}` | " + " | ".join(cells) + " |")

        return "\n".join(lines) + "\n"
    except Exception:
        return ""


def generate_report_markdown(
    target_date: str,
    results: list[dict],
    checked_at: str,
    loss_warnings: list[dict] | None = None,
    ref_date: str | None = None,
    loss_threshold_pct: float = 10.0,
    inflation_data: dict | None = None,
    stale_warnings: list[dict] | None = None,
) -> str:
    """Formats audit results and 7-day CSV matrices into a rich GitHub Flavored Markdown dashboard."""
    category_names_set = set(ALL_13_CATEGORIES) | {c.lower() for c in ALL_13_CATEGORIES}
    results = [
        r for r in results
        if not is_store_excluded(r["category"], r["relative_dir"])
        and not is_store_excluded(r["category"], r["store"])
        and r["store"] not in category_names_set
        and r["relative_dir"] not in category_names_set
    ]

    by_category = {}
    for r in results:
        by_category.setdefault(r["category"], []).append(r)

    total_checked = len(results)
    total_success = sum(1 for r in results if r["status"] == "SUCCESS")
    total_rows = sum(r["row_count"] for r in results)
    overall_pct = (total_success / total_checked * 100) if total_checked > 0 else 0.0

    md = []
    md.append(f"# 📊 TÜİK Inflation Data Collection — Daily Audit & CSV Matrix Dashboard")
    md.append(f"> **Audit Date:** `{target_date}` | **Updated At:** `{checked_at}` | **Overall Success:** `{total_success}/{total_checked}` (**{overall_pct:.1f}%**) | **Total Items Collected:** `{total_rows:,}`\n")
    md.append(
        f"🧭 **Quick Jump:** [💹 **1. Daily / Weekly / Monthly Inflation**](#1--inflation-summary-{target_date}) | "
        f"[📈 **2. 13 Categories Status**](#2--13-categories-daily-status-table) | "
        f"[🗓️ **3. 7-Day CSV Matrices**](#3-️-7-day-csv-tracking-matrices)\n\n"
        f"📁 **Data Files:** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv) | "
        f"[`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | "
        f"[`daily_audit_history.csv`](./daily_audit_history.csv)\n"
    )

    # 1. Daily / Weekly / Monthly Inflation Summary (Placed at the very top for immediate visibility)
    intervals = (inflation_data or {}).get("intervals", {})
    if intervals:
        def _fpct(v):
            return "N/A" if v is None else f"{v:+.2f}%"

        lbl_titles = {"1d": "Daily (1d)", "7d": "Weekly (7d)", "30d": "Monthly (30d)"}
        avail = [lbl for lbl in ["1d", "7d", "30d"] if lbl in intervals]

        md.append("\n---\n")
        md.append(f"## 1. 💹 Inflation Summary (`{target_date}`)\n")
        glance_parts = []
        for l in avail:
            lbl_short = {"1d": "today (`1d`)", "7d": "this week (`7d`)", "30d": "over 30 days (`30d`)"}[l]
            v = intervals[l].get("tuik_cpi_full")
            if v is not None:
                glance_parts.append(f"**{v:+.2f}%** {lbl_short}")
        if glance_parts:
            md.append(f"> **At a Glance:** TÜİK-weighted headline inflation is {', '.join(glance_parts)}.\n")
        chain = (inflation_data or {}).get("chain") or {}
        if chain.get("index_full") is not None:
            base_lbl = f"base `{chain['base_date']}=100`" if chain.get("base_date") else "base `100`"
            c_parts = [f"**Index:** `{chain['index_full']:.2f}` ({base_lbl})"]
            if chain.get("cum_full") is not None:
                c_parts.append(f"**Cumulative:** `{chain['cum_full']:+.2f}%`")
            if chain.get("mtd_full") is not None:
                c_parts.append(f"**Month-to-Date (`{target_date[:7]}`):** `{chain['mtd_full']:+.2f}%`")
            md.append(f"> 🔗 **Chained Daily CPI:** {' | '.join(c_parts)}\n")
        md.append(f"> 📈 **Accumulated History CSV (Daily / Weekly / Monthly + Chained):** [`daily_inflation_summary.csv`](./daily_inflation_summary.csv)\n")

        header_cols = " | ".join(
            f"{lbl_titles[l]}<br>`vs {intervals[l]['compare_date']}`" for l in avail
        )
        sep_cols = " | ".join(":---:" for _ in avail)
        md.append(f"| Metric | {header_cols} |")
        md.append(f"| :--- | {sep_cols} |")

        metric_rows = [
            ("**Headline CPI** *(TÜİK-Weighted, incl. Rent)*", "tuik_cpi_full", True),
            ("**Product CPI** *(TÜİK-Weighted, excl. Rent)*", "tuik_cpi", False),
            ("**Simple Average** *(Carli — equal product weight)*", "avg_inflation", False),
            ("**Basket Total Change** *(Dutot — sum of prices)*", "basic_index", False),
            ("**Rent Only** *(Housing `0411`)*", "rent_inflation_04", False),
        ]
        for label_md, key, bold in metric_rows:
            vals = []
            for l in avail:
                s = _fpct(intervals[l].get(key))
                vals.append(f"**{s}**" if bold and s != "N/A" else s)
            md.append(f"| {label_md} | " + " | ".join(vals) + " |")

        if chain.get("index_full") is not None:
            chain_row = []
            for l in avail:
                if l == "1d":
                    cv = intervals[l].get("tuik_cpi_full")
                elif l == "7d":
                    cv = chain.get("7d_full")
                elif l == "30d":
                    cv = chain.get("30d_full")
                else:
                    cv = None
                cs = _fpct(cv)
                chain_row.append(f"**{cs}**" if cs != "N/A" else "N/A")
            md.append("| **Chained CPI** *(compounded daily `1d` links)* | " + " | ".join(chain_row) + " |")

        md.append("| **Matched Products** *(same item on both dates)* | " + " | ".join(f"{intervals[l]['n_products_matched']:,}" for l in avail) + " |")
        md.append("| **TÜİK Basket Coverage** *(share of CPI weight)* | " + " | ".join(f"{intervals[l]['coverage_pct']:.1f}%" for l in avail) + " |")
        if any(intervals[l].get("item_total_count") for l in avail):
            md.append(
                "| **Subcategory Coverage** *(COICOP subcategories)* | "
                + " | ".join(
                    f"{intervals[l]['item_cov_count']}/{intervals[l]['item_total_count']} ({intervals[l]['item_cov_count']/intervals[l]['item_total_count']*100:.1f}%)"
                    if intervals[l].get("item_total_count") else "N/A"
                    for l in avail
                )
                + " |"
            )
        md.append(
            "| **Price Changes** *(Up / Down / Same)* | "
            + " | ".join(
                f"🔺 {intervals[l]['pct_increased']:.1f}% Up · 🔻 {intervals[l]['pct_decreased']:.1f}% Down · ➖ {intervals[l]['pct_unchanged']:.1f}% Same"
                if intervals[l].get("pct_increased") is not None else "N/A"
                for l in avail
            )
            + " |"
        )

        all_cats = {}
        for l in avail:
            for code, info in intervals[l].get("categories", {}).items():
                if code not in all_cats:
                    all_cats[code] = (info["name"], info["weight"])

        if all_cats:
            scraper_counts = {}
            for cat_name in ALL_13_CATEGORIES:
                c_res = by_category.get(cat_name, [])
                c_code = cat_name.split("_", 1)[0]
                scraper_counts[c_code] = (
                    sum(1 for r in c_res if r["status"] == "SUCCESS"),
                    len(c_res),
                )

            cat_hdr = " | ".join(f"{lbl_titles[l]}<br><sub>Inflation · Weight Cov · Subcategories</sub>" for l in avail)
            cat_sep = " | ".join(":---:" for _ in avail)
            md.append("\n<details open><summary><b>📊 Per-Category Inflation & Subcategory Coverage (01–13) (Click to collapse)</b></summary>\n\n")
            md.append(
                "_Each cell shows **Category Inflation %**, followed by **TÜİK weight coverage %** and **covered / total subcategories** (from each category's own folder)._\n\n"
            )
            md.append(f"| Code | Category | Weight | Scrapers | {cat_hdr} |")
            md.append(f"| :---: | :--- | :---: | :---: | {cat_sep} |")
            for code in sorted(all_cats.keys()):
                cname, cweight = all_cats[code]
                s_ok, s_tot = scraper_counts.get(code, (0, 0))
                scr_str = f"{s_ok}/{s_tot}" if s_tot else "—"
                cvals = []
                for l in avail:
                    cinfo = intervals[l].get("categories", {}).get(code, {})
                    v = cinfo.get("cpi")
                    cov_pct = cinfo.get("subcat_cov_pct")
                    it_n = cinfo.get("item_cov_count")
                    it_tot = cinfo.get("item_total_count")
                    cpi_str = f"**{_fpct(v)}**" if v is not None else "N/A"
                    sub_parts = []
                    if cov_pct is not None:
                        sub_parts.append(f"{cov_pct:.1f}% wt")
                    if it_tot:
                        sub_parts.append(f"{it_n}/{it_tot} subcats")
                    cov_str = f"<br><sub>{' · '.join(sub_parts)}</sub>" if sub_parts else ""
                    cvals.append(f"{cpi_str}{cov_str}")
                md.append(f"| `{code}` | {cname} | {cweight:.2f}% | {scr_str} | " + " | ".join(cvals) + " |")
            md.append("\n</details>\n")

    md.append("\n---\n")

    # 2. Overview table
    md.append("## 2. 📈 13 Categories Daily Status Table")
    md.append("| Category | Success / Total | Rate | Collected Items | Status | Category CSV Matrix |")
    md.append("| :--- | :---: | :---: | :---: | :---: | :---: |")

    for cat in ALL_13_CATEGORIES:
        cat_results = by_category.get(cat, [])
        if not cat_results:
            md.append(f"| **`{cat}`** | 0 / 0 | — | 0 rows | ⚪ **Not Yet Defined** | — |")
            continue
        cat_success = sum(1 for r in cat_results if r["status"] == "SUCCESS")
        cat_rows = sum(r["row_count"] for r in cat_results)
        pct = (cat_success / len(cat_results)) * 100 if cat_results else 0.0

        if pct == 100.0:
            badge = "🟢 **Complete (100%)**"
        elif pct >= 60.0:
            badge = "🟡 **Partial Success**"
        else:
            badge = "🔴 **Critical Missing**"

        csv_link = f"[📄 `{cat}_daily_status.csv`](./categories/{cat}_daily_status.csv)"
        md.append(f"| **`{cat}`** | {cat_success} / {len(cat_results)} | {pct:.1f}% | {cat_rows:,} rows | {badge} | {csv_link} |")

    md.append("\n---\n")

    # 3. Embedded 7-Day CSV Matrices per Category
    md.append("## 3. 🗓️ 7-Day CSV Tracking Matrices")
    md.append("The tables below directly display the current contents of `categories/*_daily_status.csv` files:\n")

    for cat in ALL_13_CATEGORIES:
        cat_results = by_category.get(cat, [])
        if not cat_results:
            continue
        cat_csv = CATEGORIES_LOG_DIR / f"{cat}_daily_status.csv"
        cat_success = sum(1 for r in cat_results if r["status"] == "SUCCESS")
        is_open = " open" if cat == "13_Personal_Care" or cat_success > 0 else ""
        md.append(f"<details{is_open}><summary><b>📂 {cat} — 7-Day CSV Matrix ({cat_success}/{len(cat_results)} Active)</b> — <a href='./categories/{cat}_daily_status.csv'>CSV File</a></summary>\n\n")
        md.append(render_csv_matrix_as_markdown(cat_csv, max_days=7))
        md.append("\n</details>\n")

    md.append("\n---\n")

    # 4. Missing Scrapers list
    missing_results = [r for r in results if r["status"] != "SUCCESS"]
    if missing_results:
        md.append("<details><summary><b>⚠️ 4. Sources Missing Data Today (Click to expand)</b></summary>\n\n")
        md.append("| Category | Scraper / Store | Status |")
        md.append("| :--- | :--- | :---: |")
        for r in sorted(missing_results, key=lambda x: (x["category"], x["relative_dir"])):
            store_name = r["relative_dir"].replace(f"{r['category']}/", "")
            md.append(f"| `{r['category']}` | `{store_name}` | ❌ {r['status']} |")
        md.append("\n</details>\n")
    else:
        md.append("### 🎉 Congratulations! Data collection is fully complete across all categories.\n")

    # 5. Significant Data Loss Warnings (Data collected but dropped vs last day)
    md.append("\n---\n")
    loss_warnings = loss_warnings or []
    threshold_str = f"{loss_threshold_pct:g}"
    if ref_date and loss_warnings:
        md.append(f"<details open><summary><b>⚠️ 5. Significant Data Loss Warnings (Data Collected but Dropped &ge; {threshold_str}% vs. {ref_date})</b></summary>\n\n")
        md.append("| Category | Scraper / Store | Last Day Rows | Today Rows | Lost Rows | Drop % | Status |")
        md.append("| :--- | :--- | :---: | :---: | :---: | :---: | :---: |")
        for w in loss_warnings:
            store_name = w["relative_dir"].replace(f"{w['category']}/", "")
            severity = "⚠️ Severe Loss" if w["drop_pct"] >= 50.0 else "⚠️ Partial Loss"
            md.append(
                f"| `{w['category']}` | `{store_name}` | {w['prev_rows']:,} | {w['curr_rows']:,} | -{w['loss_rows']:,} | **-{w['drop_pct']:.1f}%** | {severity} |"
            )
        md.append("\n</details>\n")
    elif ref_date:
        md.append(f"### ✅ 5. Data Loss Audit: No significant data loss detected in collected datasets compared to `{ref_date}`.\n")

    # 6. Possibly stale files (today's file byte-identical to the previous days' files)
    md.append("\n---\n")
    stale_warnings = stale_warnings or []
    if stale_warnings:
        md.append(f"<details open><summary><b>⚠️ 6. Possibly Stale Files ({len(stale_warnings)} scraper(s): "
                  "today's file is byte-identical to the previous days' files)</b></summary>\n\n")
        md.append("Prices in these files have not changed since the date shown. Fixed tariff lists can be "
                  "legitimately unchanged; a large product catalogue usually means the scraper re-saved an old file.\n")
        md.append("| Category | Scraper / Store | Identical since | Identical files | Rows |")
        md.append("| :--- | :--- | :---: | :---: | :---: |")
        for w in stale_warnings:
            store_name = w["relative_dir"].replace(f"{w['category']}/", "")
            md.append(f"| `{w['category']}` | `{store_name}` | {w['identical_since']} | "
                      f"**{w['identical_files']}** | {w['row_count']:,} |")
        md.append("\n</details>\n")
    else:
        md.append("### ✅ 6. Stale File Audit: no file is identical to the previous days' files.\n")

    return "\n".join(md)


def generate_report_text(
    target_date: str,
    results: list[dict],
    checked_at: str,
    loss_warnings: list[dict] | None = None,
    ref_date: str | None = None,
    loss_threshold_pct: float = 10.0,
    inflation_data: dict | None = None,
    stale_warnings: list[dict] | None = None,
) -> str:
    """Formats audit results into a readable text report covering all 13 categories."""
    lines = []
    lines.append("=" * 80)
    lines.append(f"  TÜİK INFLATION DATA AUDIT REPORT — DATE: {target_date}")
    lines.append(f"  Audit Executed At: {checked_at}")
    lines.append("=" * 80)

    category_names_set = set(ALL_13_CATEGORIES) | {c.lower() for c in ALL_13_CATEGORIES}
    results = [
        r for r in results
        if not is_store_excluded(r["category"], r["relative_dir"])
        and not is_store_excluded(r["category"], r["store"])
        and r["store"] not in category_names_set
        and r["relative_dir"] not in category_names_set
    ]

    by_category = {}
    for r in results:
        by_category.setdefault(r["category"], []).append(r)

    total_checked = len(results)
    total_success = 0
    total_missing = 0
    total_empty = 0
    total_rows = 0

    for cat in ALL_13_CATEGORIES:
        cat_results = by_category.get(cat, [])
        if not cat_results:
            lines.append(f"\n[{cat}]  —  0/0 (Not Yet Defined)  [0 rows]")
            lines.append("-" * 80)
            lines.append("  ⚪ No data folder or scraper added yet for this category.")
            continue

        cat_success = sum(1 for r in cat_results if r["status"] == "SUCCESS")
        cat_missing = sum(1 for r in cat_results if r["status"] == "MISSING")
        cat_empty = sum(1 for r in cat_results if r["status"] == "EMPTY")
        cat_rows = sum(r["row_count"] for r in cat_results)

        total_success += cat_success
        total_missing += cat_missing
        total_empty += cat_empty
        total_rows += cat_rows

        pct = (cat_success / len(cat_results)) * 100 if cat_results else 0.0

        lines.append(f"\n[{cat}]  —  {cat_success}/{len(cat_results)} Succeeded ({pct:.1f}%)  [{cat_rows:,} rows]")
        lines.append(f"  Category Matrix CSV: InflationItems/Logs/Audit/categories/{cat}_daily_status.csv")
        lines.append("-" * 80)

        for r in sorted(cat_results, key=lambda x: (x["status"] != "SUCCESS", x["relative_dir"])):
            status_icon = "✓" if r["status"] == "SUCCESS" else "✗"
            path_display = r["relative_dir"].replace(f"{cat}/", "")
            if r["status"] == "SUCCESS":
                lines.append(f"  {status_icon} {path_display:<40} : SUCCESS ({r['row_count']:,} rows, {r['file_size_kb']} KB)")
            elif r["status"] == "EMPTY":
                lines.append(f"  {status_icon} {path_display:<40} : EMPTY (0 rows)")
            else:
                lines.append(f"  {status_icon} {path_display:<40} : MISSING")

    loss_warnings = loss_warnings or []
    if ref_date:
        threshold_str = f"{loss_threshold_pct:g}"
        lines.append("\n" + "=" * 80)
        lines.append(f"DATA LOSS WARNINGS (Data collected, but dropped >= {threshold_str}% vs. {ref_date}):")
        lines.append("-" * 80)
        if loss_warnings:
            for w in loss_warnings:
                path_display = w["relative_dir"].replace(f"{w['category']}/", "")
                lines.append(
                    f"  ⚠️  [{w['category']}] {path_display:<35} : {w['prev_rows']:,} -> {w['curr_rows']:,} rows (-{w['loss_rows']:,} rows, -{w['drop_pct']:.1f}%)"
                )
        else:
            lines.append("  ✓ No significant data loss detected in collected datasets.")

    stale_warnings = stale_warnings or []
    lines.append("\n" + "=" * 80)
    lines.append("POSSIBLY STALE FILES (today's file identical to the previous days' files):")
    lines.append("-" * 80)
    if stale_warnings:
        for w in stale_warnings:
            path_display = w["relative_dir"].replace(f"{w['category']}/", "")
            lines.append(f"  ⚠️  [{w['category']}] {path_display:<35} : identical since {w['identical_since']} "
                         f"({w['identical_files']} files, {w['row_count']:,} rows)")
    else:
        lines.append("  ✓ No stale files detected.")

    lines.append("\n" + "=" * 80)
    lines.append("OVERALL AUDIT SUMMARY:")
    overall_pct = (total_success / total_checked * 100) if total_checked > 0 else 0.0
    lines.append(f"  Total Scrapers Checked : {total_checked}")
    lines.append(f"  Successfully Collected : {total_success} ({overall_pct:.1f}%)")
    lines.append(f"  Missing Datasets       : {total_missing}")
    lines.append(f"  Empty Datasets         : {total_empty}")
    if ref_date:
        threshold_str = f"{loss_threshold_pct:g}"
        lines.append(f"  Data Loss Warnings     : {len(loss_warnings)} scraper(s) dropped >= {threshold_str}%")
    lines.append(f"  Possibly Stale Files   : {len(stale_warnings)} scraper(s)")
    if inflation_data and inflation_data.get("intervals"):
        for lbl in ["1d", "7d", "30d"]:
            idata = inflation_data["intervals"].get(lbl)
            if not idata:
                continue
            cpi_f = idata.get("tuik_cpi_full")
            avg_i = idata.get("avg_inflation")
            dut_i = idata.get("basic_index")
            lines.append(
                f"  Inflation [{lbl:>3} vs {idata['compare_date']}] : "
                f"TÜİK CPI={cpi_f:+.2f}% | Carli={avg_i:+.2f}% | Dutot={dut_i:+.2f}% "
                f"({idata['n_products_matched']:,} matched, {idata['coverage_pct']:.1f}% cov)"
                if cpi_f is not None else
                f"  Inflation [{lbl:>3} vs {idata['compare_date']}] : N/A"
            )
    lines.append(f"  Total Product Rows     : {total_rows:,}")
    lines.append(f"  Per-Category Matrices  : {CATEGORIES_LOG_DIR}/<category>_daily_status.csv")
    lines.append(f"  Master Matrix CSV      : {ALL_CATEGORIES_MATRIX_CSV}")
    lines.append("=" * 80)

    return "\n".join(lines)


def run_audit_for_date(
    target_date: str,
    category_filter: str | None = None,
    all_historical: bool = True,
    quiet: bool = False,
    compare_date: str | None = None,
    loss_threshold_pct: float = 10.0,
    min_rows: int = 10,
    compute_inflation: bool = True,
    stale_days: int = STALE_MIN_DAYS,
) -> tuple[int, int, int]:
    """Runs a single audit pass for target_date across all 13 categories and records all outputs."""
    checked_at = get_istanbul_now().strftime("%Y-%m-%d %H:%M:%S")

    store_dirs = get_all_store_dirs(category_filter=category_filter)

    if category_filter:
        cat_filter = category_filter.strip().lower()
        store_dirs = [
            s for s in store_dirs
            if cat_filter in s.relative_to(DATAS_DIR).parts[0].lower()
        ]

    if not store_dirs:
        return 0, 0, 0

    results = [audit_store(s, target_date) for s in store_dirs]

    ref_date, prev_data = get_previous_day_data(target_date, compare_date=compare_date)
    loss_warnings = detect_data_loss_warnings(
        results,
        prev_data,
        loss_threshold_pct=loss_threshold_pct,
        min_rows=min_rows,
    )
    stale_warnings = detect_stale_files(results, target_date, min_days=stale_days)

    inflation_data = None
    if compute_inflation and not category_filter:
        inflation_data = compute_daily_inflation(target_date, compare_date=compare_date)
    if inflation_data is None and not category_filter:
        inflation_data = load_cached_daily_inflation(target_date)

    record_audit_results(
        target_date,
        results,
        checked_at,
        loss_warnings=loss_warnings,
        ref_date=ref_date,
        loss_threshold_pct=loss_threshold_pct,
        inflation_data=inflation_data,
        stale_warnings=stale_warnings,
    )

    if not quiet:
        report_text = generate_report_text(
            target_date,
            results,
            checked_at,
            loss_warnings=loss_warnings,
            ref_date=ref_date,
            loss_threshold_pct=loss_threshold_pct,
            inflation_data=inflation_data,
            stale_warnings=stale_warnings,
        )
        print(report_text)

    success_count = sum(1 for r in results if r["status"] == "SUCCESS")
    missing_count = sum(1 for r in results if r["status"] != "SUCCESS")
    loss_count = len(loss_warnings)
    return success_count, missing_count, loss_count


def main():
    parser = argparse.ArgumentParser(description="Audit daily scraping collection across categories and update matrices.")
    parser.add_argument("--date", type=str, default=None, help="Target date YYYY-MM-DD (default: today)")
    parser.add_argument("--category", type=str, default=None, help="Filter to specific category (e.g. 13 or 13_Personal_Care)")
    parser.add_argument("--all-historical", action="store_true", help="Check against all historical stores, including dormant ones")
    parser.add_argument("--backfill", type=int, default=None, help="Backfill matrices for the last N days (e.g. --backfill 7)")
    parser.add_argument("--quiet", action="store_true", help="Suppress terminal output (logs written quietly)")
    parser.add_argument("--allow-missing", action="store_true", help="Exit with 0 even if datasets are missing (ideal for CI/CD audit)")
    parser.add_argument("--markdown-summary", action="store_true", help="Generate latest_summary.md for GitHub step summary")
    parser.add_argument("--loss-threshold", type=float, default=10.0, help="Percentage drop threshold to flag data loss warning (default: 10.0)")
    parser.add_argument("--min-rows", type=int, default=10, help="Minimum baseline rows to check for data loss (default: 10)")
    parser.add_argument("--compare-date", type=str, default=None, help="Explicit reference date YYYY-MM-DD for comparison (default: previous day)")
    parser.add_argument("--fail-on-loss", action="store_true", help="Exit with 1 if any data loss warning is detected")
    parser.add_argument("--no-inflation", action="store_true", help="Skip daily inflation calculation")
    parser.add_argument("--stale-days", type=int, default=STALE_MIN_DAYS,
                        help=f"Flag a store whose file is identical to its last N-1 files (default: {STALE_MIN_DAYS})")
    args = parser.parse_args()

    # Backfill mode
    if args.backfill and args.backfill > 0:
        print(f"🔄 Backfilling matrices for the last {args.backfill} days...")
        today = get_istanbul_now()
        for i in range(args.backfill - 1, -1, -1):
            day_str = (today - timedelta(days=i)).strftime("%Y-%m-%d")
            s, m, l = run_audit_for_date(
                day_str,
                category_filter=args.category,
                all_historical=args.all_historical,
                quiet=True,
                loss_threshold_pct=args.loss_threshold,
                min_rows=args.min_rows,
                compute_inflation=not args.no_inflation,
                stale_days=args.stale_days,
            )
            print(f"  Day {day_str}: {s} collected, {m} missing, {l} data loss warnings.")
        print(f"✅ Backfill complete! Matrices updated in {CATEGORIES_LOG_DIR}/")
        return

    # Single date mode
    target_date = args.date or get_istanbul_now().strftime("%Y-%m-%d")
    success_count, missing_count, loss_count = run_audit_for_date(
        target_date,
        category_filter=args.category,
        all_historical=args.all_historical,
        quiet=args.quiet,
        compare_date=args.compare_date,
        loss_threshold_pct=args.loss_threshold,
        min_rows=args.min_rows,
        compute_inflation=not args.no_inflation,
        stale_days=args.stale_days,
    )

    if args.fail_on_loss and loss_count > 0:
        sys.exit(1)

    if args.allow_missing:
        sys.exit(0)
    sys.exit(0 if missing_count == 0 else 1)


if __name__ == "__main__":
    main()
