#!/usr/bin/env python3
"""
check_data_quality.py — Week 1, task 3: missing days and corrupted files.

Complements the repo's `check_daily_data.py` (which only checks, day by day, that
a non-empty file exists for each store). This script reads the CONTENT of the
files and checks the rules from README.md / AGENTS.md:

  * file name in `<name>_YYYY-MM-DD.csv` format (otherwise ignored by turkey_inflation.py)
  * required columns: product_name, price, category_number, sub_category_number
  * readable CSV, not empty, readable and positive prices
  * missing days (gaps) per store, over the whole history or a period
  * several files for the same day, change of name prefix, non-CSV files

Read-only: it modifies nothing in the repo.

Examples (from the repo root):
    python check_data_quality.py InflationItems/Datas
    python check_data_quality.py InflationItems/Datas --since 2026-10-01
    python check_data_quality.py InflationItems/Datas --category 01_Food --report dq_issues.csv --json dq_summary.json

Exit code: 0 if no ERROR, 1 otherwise.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

# --------------------------------------------------------------------------- #
# Repo rules (README.md "Data rules" + AGENTS.md)
# --------------------------------------------------------------------------- #
STRICT_NAME_RE = re.compile(r"^(?P<prefix>.+?)_(?P<date>\d{4}-\d{2}-\d{2})\.csv$", re.IGNORECASE)
# Non-standard formats seen in the repo: 20261023_0305, 2026_10_06, 06.10.2026 ...
LOOSE_DATE_RE = re.compile(r"(\d{4})[-_.]?(\d{2})[-_.]?(\d{2})|(\d{2})[._-](\d{2})[._-](\d{4})")

PRODUCT_ALIASES = ["product_name", "product name", "isim"]
PRICE_ALIASES = ["price", "fiyat", "product cost"]
REQUIRED_EXTRA = ["category_number", "sub_category_number"]

# Categories where a 0 TL price is plausible (free fees, waivers)
ZERO_PRICE_OK = ("12_insurance",)


def zero_ok(store: str) -> bool:
    return store.lower().startswith(ZERO_PRICE_OK)


IGNORED_FILES = {".gitkeep", ".ds_store", "thumbs.db", "desktop.ini"}
ENCODINGS = ("utf-8-sig", "cp1254", "latin-1")  # cp1254 = Turkish Windows


@dataclass
class Issue:
    severity: str   # ERROR | WARNING | INFO
    kind: str
    store: str      # <Category>/<Store>
    file: str       # path relative to the scanned folder
    date: str
    detail: str


# --------------------------------------------------------------------------- #
def loose_date(name: str) -> date | None:
    m = LOOSE_DATE_RE.search(name)
    if not m:
        return None
    try:
        if m.group(1):
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        return date(int(m.group(6)), int(m.group(5)), int(m.group(4)))
    except ValueError:
        return None


def find_col(columns, aliases) -> str | None:
    low = {str(c).strip().lower(): c for c in columns}
    for a in aliases:
        if a in low:
            return low[a]
    return None


def read_csv(path: Path) -> tuple[pd.DataFrame | None, str | None, str | None]:
    """(df, encoding, error). Comma first (repo rule), then separator sniffing."""
    last = None
    for enc in ENCODINGS:
        for kw in ({"sep": ","}, {"sep": None, "engine": "python"}):
            try:
                df = pd.read_csv(path, encoding=enc, dtype=str, keep_default_na=False,
                                 na_values=[""], **kw)
                if kw["sep"] is None:
                    return df, enc, None
                # one single column while the file contains ';' → wrong separator
                if df.shape[1] == 1 and ";" in str(df.columns[0]):
                    continue
                return df, enc, None
            except UnicodeDecodeError as e:
                last = f"encoding: {e.reason}"
                break  # next encoding
            except pd.errors.EmptyDataError:
                return None, enc, "empty"
            except Exception as e:
                last = f"{type(e).__name__}: {str(e).splitlines()[0][:150]}"
    return None, None, last


def to_price(s: pd.Series) -> pd.Series:
    """'129.50', '38,00TL', '₺1.299,90', '1,299.90' → float (NaN if unreadable)."""
    x = s.astype(str).str.replace(r"[^\d,.\-]", "", regex=True)
    comma_dec = x.str.contains(r",\d{1,2}$", regex=True)
    x = x.where(~comma_dec, x.str.replace(".", "", regex=False).str.replace(",", ".", regex=False))
    x = x.str.replace(",", "", regex=False)
    return pd.to_numeric(x, errors="coerce")


# --------------------------------------------------------------------------- #
def scan(root: Path, since: date | None, until: date | None, category: str | None,
         min_rows: int, jump: float):
    issues: list[Issue] = []
    days_by_store: dict[str, dict[date, list[str]]] = defaultdict(lambda: defaultdict(list))
    prefixes: dict[str, Counter] = defaultdict(Counter)
    n_read = 0

    def add(sev, kind, store, rel, d, detail):
        issues.append(Issue(sev, kind, store, rel, d.isoformat() if d else "", detail))

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.name.lower() in IGNORED_FILES:
            continue
        rel = path.relative_to(root).as_posix()
        parts = rel.split("/")
        if category and not parts[0].lower().startswith(category.lower()):
            continue
        store = "/".join(parts[:-1]) or "."

        if path.suffix.lower() != ".csv":
            add("WARNING", "non_csv_file", store, rel, None,
                f"non-CSV file in a data folder ({path.stat().st_size} bytes)")
            continue

        m = STRICT_NAME_RE.match(path.name)
        if m:
            try:
                d = date.fromisoformat(m.group("date"))
            except ValueError:
                d = None
        else:
            d = None
        if d is None:
            ld = loose_date(path.name)
            if (since and ld and ld < since) or (until and ld and ld > until):
                continue
            add("ERROR", "bad_filename", store, rel, ld,
                "date not in _YYYY-MM-DD.csv format → ignored by turkey_inflation.py")
            continue
        if (since and d < since) or (until and d > until):
            continue

        days_by_store[store][d].append(rel)
        prefixes[store][m.group("prefix").lower()] += 1
        n_read += 1

        if path.stat().st_size == 0:
            add("ERROR", "empty_file", store, rel, d, "0 bytes")
            continue
        df, enc, err = read_csv(path)
        if err:
            add("ERROR", "empty_file" if err == "empty" else "invalid_csv", store, rel, d, err)
            continue
        if enc != "utf-8-sig":
            add("WARNING", "encoding", store, rel, d, f"read as {enc}, not UTF-8")
        if len(df) < min_rows:
            add("ERROR", "empty_file", store, rel, d, f"{len(df)} data row(s)")
            continue

        pcol = find_col(df.columns, PRODUCT_ALIASES)
        prcol = find_col(df.columns, PRICE_ALIASES)
        cols = [str(c).strip() for c in df.columns]
        if pcol is None or prcol is None:
            add("ERROR", "missing_columns", store, rel, d,
                f"product/price columns missing → file not read. Columns: {cols}")
            continue
        missing_extra = [c for c in REQUIRED_EXTRA if c not in [x.lower() for x in cols]]
        if missing_extra:
            add("WARNING", "missing_category_cols", store, rel, d,
                f"missing {missing_extra} (AGENTS.md rule 4: file deleted weekly)")
        if pcol != "product_name" or prcol != "price":
            add("INFO", "column_alias", store, rel, d,
                f"accepted alias: '{pcol}'/'{prcol}' instead of product_name/price")

        p = to_price(df[prcol])
        n_bad = int(p.isna().sum())
        if n_bad == len(df):
            add("ERROR", "price_unreadable", store, rel, d, f"no numeric price in '{prcol}'")
        elif n_bad:
            add("WARNING", "price_partial", store, rel, d,
                f"{n_bad}/{len(df)} unreadable prices ({100*n_bad/len(df):.1f}%)")
        n_zero, n_neg = int((p == 0).sum()), int((p < 0).sum())
        if n_neg:
            add("WARNING", "price_negative", store, rel, d, f"{n_neg} negative price(s)")
        if n_zero:
            # 0 TL can be legitimate (free fee in 12_Insurance), suspicious elsewhere
            add("INFO" if zero_ok(store) else "WARNING", "price_zero", store, rel, d,
                f"{n_zero} price(s) = 0")
        n_empty_name = int(df[pcol].isna().sum())
        if n_empty_name:
            add("WARNING", "empty_product_name", store, rel, d, f"{n_empty_name} row(s) without a name")
        dup = int(df.duplicated().sum())
        if dup > max(5, 0.05 * len(df)):
            add("INFO", "duplicate_rows", store, rel, d, f"{dup} identical rows")

    # ------------------------------------------------------------------ #
    summary: dict[str, dict] = {}
    bad = {i.file for i in issues if i.severity == "ERROR"}
    for store, days in sorted(days_by_store.items()):
        # a store that started after --since is not "missing" before its first file
        lo, hi = max(since or min(days), min(days)), until or max(days)
        expected = [lo + timedelta(k) for k in range((hi - lo).days + 1)]
        missing = [x for x in expected if x not in days]
        usable = [x for x in expected if any(f not in bad for f in days.get(x, []))]
        for x in missing:
            add("ERROR", "missing_day", store, "", x, "no file for this day")
        for x, fs in days.items():
            if len(fs) > 1:
                add("INFO", "several_files_same_day", store, ", ".join(Path(f).name for f in fs), x,
                    f"{len(fs)} files (the official audit keeps the largest)")
        if len(prefixes[store]) > 1:
            add("INFO", "prefix_variants", store, "", None,
                "name prefixes: " + ", ".join(f"{k} ({v})" for k, v in prefixes[store].most_common()))
        summary[store] = {
            "first_day": min(days).isoformat(), "last_day": max(days).isoformat(),
            "expected_days": len(expected), "missing_days": len(missing),
            "coverage_pct": round(100 * (len(expected) - len(missing)) / len(expected), 1),
            "usable_pct": round(100 * len(usable) / len(expected), 1),
            "last_seen_days_ago": (date.today() - max(days)).days,
        }
    summary["_total"] = {
        "files_read": n_read, "stores": len(days_by_store),
        **{s.lower() + "s": sum(i.severity == s for i in issues) for s in ("ERROR", "WARNING", "INFO")},
        "by_kind": dict(Counter(i.kind for i in issues).most_common()),
    }
    return issues, summary


def ranges(ds: list[str]) -> str:
    xs = sorted(date.fromisoformat(x) for x in ds)
    out, a, b = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - b == timedelta(1):
            b = x
            continue
        out.append(str(a) if a == b else f"{a}→{b}")
        a = b = x
    out.append(str(a) if a == b else f"{a}→{b}")
    return ", ".join(out)


def print_report(issues, summary, verbose: bool):
    t = summary["_total"]
    print(f"\n=== {t['files_read']} dated files, {t['stores']} stores — "
          f"{t['errors']} ERROR, {t['warnings']} WARNING, {t['infos']} INFO ===")
    print("By type:", ", ".join(f"{k}={v}" for k, v in t["by_kind"].items()), "\n")

    print(f"{'Store':<45}{'Period':<25}{'Cover.':>8}{'Usable':>8}{'Missing':>9}")
    for s, v in summary.items():
        if s.startswith("_"):
            continue
        flag = "  ⚠" if v["usable_pct"] < 90 else ""
        print(f"{s[:44]:<45}{v['first_day']+'→'+v['last_day'][5:]:<25}"
              f"{v['coverage_pct']:>7}%{v['usable_pct']:>7}%{v['missing_days']:>9}{flag}")

    miss = defaultdict(list)
    for i in issues:
        if i.kind == "missing_day":
            miss[i.store].append(i.date)
    if miss:
        print("\n--- Missing days ---")
        for s, ds in miss.items():
            print(f"  {s}: {ranges(ds)}")

    shown = [i for i in issues if i.kind != "missing_day" and (verbose or i.severity != "INFO")]
    if shown:
        print("\n--- File issues ---")
        # group identical (store, kind) to avoid 200 identical lines
        grp = defaultdict(list)
        for i in shown:
            grp[(i.severity, i.kind, i.store)].append(i)
        for (sev, kind, store), its in sorted(grp.items()):
            ex = its[0]
            more = f"  (+{len(its)-1} other files)" if len(its) > 1 else ""
            print(f"  [{sev}] {kind:<24} {ex.file or store}  — {ex.detail}{more}")
    print()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", type=Path, help="data folder, e.g. InflationItems/Datas")
    ap.add_argument("--since", type=date.fromisoformat, help="start of the period (YYYY-MM-DD)")
    ap.add_argument("--until", type=date.fromisoformat, help="end of the period (YYYY-MM-DD)")
    ap.add_argument("--category", help="filter, e.g. 01_Food or 03")
    ap.add_argument("--min-rows", type=int, default=1)
    ap.add_argument("--jump", type=float, default=0.8, help="(reserved, week 2: price jump threshold)")
    ap.add_argument("--verbose", action="store_true", help="also show INFO lines")
    ap.add_argument("--report", type=Path, help="CSV of all issues")
    ap.add_argument("--json", type=Path, help="JSON summary + issues")
    a = ap.parse_args()
    if not a.root.is_dir():
        print(f"Folder not found: {a.root}", file=sys.stderr)
        return 2

    issues, summary = scan(a.root, a.since, a.until, a.category, a.min_rows, a.jump)
    print_report(issues, summary, a.verbose)
    if a.report:
        with a.report.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(Issue.__dataclass_fields__))
            w.writeheader()
            w.writerows(asdict(i) for i in issues)
        print(f"CSV report: {a.report}")
    if a.json:
        a.json.write_text(json.dumps({"summary": summary, "issues": [asdict(i) for i in issues]},
                                     indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"JSON: {a.json}")
    return 1 if summary["_total"]["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
