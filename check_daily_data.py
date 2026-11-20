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

Usage:
    python check_daily_data.py                     # Audit today across all categories
    python check_daily_data.py --date 2026-10-17   # Audit specific date
    python check_daily_data.py --backfill 7        # Backfill matrix for last 7 days
    python check_daily_data.py --category 13       # Audit only Group 13
"""

from __future__ import annotations

import argparse
import csv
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
                continue
            stores.add(store_dir)
        all_stores.extend(sorted(list(stores)))

    return all_stores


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


def record_audit_results(
    target_date: str,
    results: list[dict],
    checked_at: str,
    loss_warnings: list[dict] | None = None,
    ref_date: str | None = None,
    loss_threshold_pct: float = 10.0,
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
    md.append(f"📁 **Master CSV Matrix:** [`all_categories_daily_status.csv`](./all_categories_daily_status.csv) | **Audit History:** [`daily_audit_history.csv`](./daily_audit_history.csv)\n")

    # 1. Overview table
    md.append("## 1. 📈 13 Categories Daily Status Table")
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

    # 2. Embedded 7-Day CSV Matrices per Category
    md.append("## 2. 🗓️ 7-Day CSV Tracking Matrices")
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

    # 3. Missing Scrapers list
    missing_results = [r for r in results if r["status"] != "SUCCESS"]
    if missing_results:
        md.append("<details><summary><b>⚠️ 3. Sources Missing Data Today (Click to expand)</b></summary>\n\n")
        md.append("| Category | Scraper / Store | Status |")
        md.append("| :--- | :--- | :---: |")
        for r in sorted(missing_results, key=lambda x: (x["category"], x["relative_dir"])):
            store_name = r["relative_dir"].replace(f"{r['category']}/", "")
            md.append(f"| `{r['category']}` | `{store_name}` | ❌ {r['status']} |")
        md.append("\n</details>\n")
    else:
        md.append("### 🎉 Congratulations! Data collection is fully complete across all categories.\n")

    # 4. Significant Data Loss Warnings (Data collected but dropped vs last day)
    md.append("\n---\n")
    loss_warnings = loss_warnings or []
    threshold_str = f"{loss_threshold_pct:g}"
    if ref_date and loss_warnings:
        md.append(f"<details open><summary><b>⚠️ 4. Significant Data Loss Warnings (Data Collected but Dropped &ge; {threshold_str}% vs. {ref_date})</b></summary>\n\n")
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
        md.append(f"### ✅ 4. Data Loss Audit: No significant data loss detected in collected datasets compared to `{ref_date}`.\n")

    return "\n".join(md)


def generate_report_text(
    target_date: str,
    results: list[dict],
    checked_at: str,
    loss_warnings: list[dict] | None = None,
    ref_date: str | None = None,
    loss_threshold_pct: float = 10.0,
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

    record_audit_results(
        target_date,
        results,
        checked_at,
        loss_warnings=loss_warnings,
        ref_date=ref_date,
        loss_threshold_pct=loss_threshold_pct,
    )

    if not quiet:
        report_text = generate_report_text(
            target_date,
            results,
            checked_at,
            loss_warnings=loss_warnings,
            ref_date=ref_date,
            loss_threshold_pct=loss_threshold_pct,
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
    )

    if args.fail_on_loss and loss_count > 0:
        sys.exit(1)

    if args.allow_missing:
        sys.exit(0)
    sys.exit(0 if missing_count == 0 else 1)


if __name__ == "__main__":
    main()
