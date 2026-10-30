"""
run_clothing_scrapers.py
========================

Daily runner for all COICOP group 03 (Clothing & Footwear) scrapers.

The server cron calls this file from the repository root, e.g.

    0 0 * * * cd /home/tugcey/InflationResearchStudy && \
        flock -n /tmp/clothing_scrapers.lock \
        venv/bin/python3 run_clothing_scrapers.py >> logs/cron_master.log 2>&1

What it does
------------
1. Runs every scraper listed in SCRAPERS as a separate subprocess
   (2 in parallel by default), with the scraper's own folder as CWD.
2. Writes each scraper's stdout/stderr to logs/<YYYY-MM-DD>/03_Clothing__<Store>.log
3. After a scraper exits, checks InflationItems/Datas/03_Clothing/<Store>/ for a CSV
   that was created/modified during the run and has at least MIN_ROWS data rows.
   -> DATA_OK / NO_DATA / PROCESS_ERROR / TIMEOUT
4. After all scrapers finish, runs standardize_group03.py for the run's date, which
   appends the TÜİK basket code columns (category_number, sub_category_number) to
   that day's CSVs. Its output goes to logs/<YYYY-MM-DD>/03_Clothing__standardize.log
5. Prints a final summary and exits with code 1 if any scraper or the code step failed.

Usage
-----
    python run_clothing_scrapers.py                 # run everything
    python run_clothing_scrapers.py Zara Civil      # run only the given stores
    python run_clothing_scrapers.py --workers 3     # change parallelism
    python run_clothing_scrapers.py --list          # list configured scrapers
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

def _find_repo_root() -> Path:
    cur = Path(__file__).resolve()
    for p in cur.parents:
        if (p / "InflationItems").is_dir():
            return p
    return cur.parent.parent

REPO_ROOT = _find_repo_root()
CODES_DIR = REPO_ROOT / "InflationItems" / "Codes" / "03_Clothing"
DATAS_DIR = REPO_ROOT / "InflationItems" / "Datas" / "03_Clothing"
LOGS_DIR = REPO_ROOT / "logs"

# Prefer the project virtualenv if it exists, otherwise the current interpreter.
_VENV_PY = REPO_ROOT / "venv" / "bin" / "python3"
PYTHON = str(_VENV_PY) if _VENV_PY.exists() else sys.executable

MIN_ROWS = 10                 # a CSV with fewer data rows is treated as "no data"
DEFAULT_TIMEOUT = 2 * 60 * 60  # 2 hours per scraper

STANDARDIZE_SCRIPT = CODES_DIR / "standardize_group03.py"
STANDARDIZE_TIMEOUT = 30 * 60  # 30 minutes per day of files

# (store name == data folder name, script path relative to CODES_DIR, timeout seconds)
SCRAPERS: list[tuple[str, str, int]] = [
    ("addax",           "addax/scraper.py",                         DEFAULT_TIMEOUT),
    ("adL",             "adL/adL_scraper.py",                       DEFAULT_TIMEOUT),
    ("Altınyıldız",     "Altınyıldız/altinyildiz_scraper.py",       DEFAULT_TIMEOUT),
    ("Avva",            "Avva/avva_scraper.py",                     DEFAULT_TIMEOUT),
    ("Bershka",         "Bershka/scripts/run_scraper.py",           DEFAULT_TIMEOUT),
    ("beymenclub",      "beymenclub/beymenclubscraper.py",          DEFAULT_TIMEOUT),
    ("Civil",           "Civil/civil_scraper.py",                   DEFAULT_TIMEOUT),
    ("Colins",          "Colins/colins-scraper.py",                 DEFAULT_TIMEOUT),
    ("Defacto",         "Defacto/clothingScraper.py",               DEFAULT_TIMEOUT),
    ("DryCenter",       "DryCenter/drycenter_scraper.py",           DEFAULT_TIMEOUT),
    ("DryCleanExpress", "DryCleanExpress/drycleanexpress_scraper.py", DEFAULT_TIMEOUT),
    ("H&M",             "H&M/hm_scraper.py",                        DEFAULT_TIMEOUT),
    ("Koton",           "Koton/scripts/main.py",                    DEFAULT_TIMEOUT),
    ("LCWaikiki",       "LCWaikiki/lcwaikiki_scraper.py",           DEFAULT_TIMEOUT),
    ("Loft",            "Loft/loftscraper.py",                      DEFAULT_TIMEOUT),
    ("Lufian",          "Lufian/lufian_scraper.py",                 DEFAULT_TIMEOUT),
    ("Mudo",            "Mudo/scrape_mudo.py",                      DEFAULT_TIMEOUT),
    ("PullandBear",     "PullandBear/main.py",                      DEFAULT_TIMEOUT),
    ("Stradivarius",    "Stradivarius/StradivariusScraper.py",      DEFAULT_TIMEOUT),
    ("Temiz",           "Temiz/temiz_scraper.py",                   DEFAULT_TIMEOUT),
    ("TerzilerOdasi",   "TerzilerOdasi/terziler_odasi_scraper.py",  DEFAULT_TIMEOUT),
    ("Vakko",           "Vakko/vakko_master_scraper.py",            DEFAULT_TIMEOUT),
    ("Zara",            "Zara/zara_scraper.py",                     DEFAULT_TIMEOUT),
]


def count_rows(path: Path) -> int:
    """Number of non-empty lines minus the header."""
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return max(0, sum(1 for line in f if line.strip()) - 1)
    except OSError:
        return 0


def fresh_csvs(store: str, since: float) -> list[tuple[Path, int]]:
    """CSV files under the store's data folder modified after `since`."""
    store_dir = DATAS_DIR / store
    if not store_dir.exists():
        return []
    result = []
    for csv_path in store_dir.rglob("*.csv"):
        try:
            if csv_path.stat().st_mtime >= since:
                result.append((csv_path, count_rows(csv_path)))
        except OSError:
            continue
    return result


def run_one(store: str, rel_script: str, timeout: int, log_dir: Path) -> dict:
    script = CODES_DIR / rel_script
    log_path = log_dir / f"03_Clothing__{store}.log"
    print(f"\n[RUNNING] 03_Clothing / {store}\n          {script.relative_to(REPO_ROOT)}", flush=True)

    if not script.exists():
        print(f"[MISSING] {store}: script not found", flush=True)
        return {"store": store, "status": "MISSING", "elapsed": 0.0, "script": rel_script}

    env = dict(os.environ)
    env.setdefault("PYTHONUNBUFFERED", "1")
    env.setdefault("PYTHONIOENCODING", "utf-8")

    start = time.time()
    status = "PROCESS_ERROR"
    with open(log_path, "w", encoding="utf-8") as log:
        try:
            proc = subprocess.run(
                [PYTHON, str(script)],
                cwd=str(script.parent),
                stdout=log,
                stderr=subprocess.STDOUT,
                timeout=timeout,
                env=env,
            )
            exit_code = proc.returncode
        except subprocess.TimeoutExpired:
            exit_code = None
            status = "TIMEOUT"
    elapsed = time.time() - start

    csvs = [(p, n) for p, n in fresh_csvs(store, start) if n >= MIN_ROWS]
    if csvs:
        status = "DATA_OK"
        print(f"[DATA_OK] {store}: {len(csvs)} valid CSV ({max(n for _, n in csvs)} rows)", flush=True)
    else:
        if status != "TIMEOUT":
            status = "NO_DATA" if exit_code == 0 else "PROCESS_ERROR"
        print(f"[NO_DATA] {store}: no new or updated CSV", flush=True)
        if exit_code not in (0, None):
            print(f"[PROCESS_ERROR] {store} (exit={exit_code})", flush=True)

    print(f"[{status}] 03_Clothing / {store} ({elapsed:.1f}s)", flush=True)
    return {"store": store, "status": status, "elapsed": elapsed, "script": rel_script}


def add_basket_codes(dates: list[str], log_dir: Path) -> bool:
    """Runs standardize_group03.py once per date so the new CSVs get their basket codes."""
    log_path = log_dir / "03_Clothing__standardize.log"
    print(f"\n[RUNNING] 03_Clothing basket codes for {', '.join(dates)}\n"
          f"          {STANDARDIZE_SCRIPT.relative_to(REPO_ROOT)}", flush=True)

    env = dict(os.environ)
    env.setdefault("PYTHONUNBUFFERED", "1")
    env.setdefault("PYTHONIOENCODING", "utf-8")

    ok = True
    with open(log_path, "w", encoding="utf-8") as log:
        for day in dates:
            try:
                proc = subprocess.run(
                    [PYTHON, str(STANDARDIZE_SCRIPT), day],
                    cwd=str(CODES_DIR),
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    timeout=STANDARDIZE_TIMEOUT,
                    env=env,
                )
                ok = ok and proc.returncode == 0
            except subprocess.TimeoutExpired:
                ok = False

    # Show the script's own count and any skipped or failed files in the main log too
    for line in log_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith(("Standardized", "Skipped", "Failed")):
            print(f"          {line}", flush=True)
    status = "CODES_OK" if ok else "CODES_ERROR"
    print(f"[{status}] 03_Clothing basket codes ({log_path.relative_to(REPO_ROOT)})", flush=True)
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description="Run all 03_Clothing scrapers.")
    parser.add_argument("stores", nargs="*", help="Only run these stores (default: all)")
    parser.add_argument("--workers", type=int, default=2, help="Parallel scrapers (default 2)")
    parser.add_argument("--list", action="store_true", help="List configured scrapers and exit")
    args = parser.parse_args()

    if args.list:
        for store, rel, _ in SCRAPERS:
            print(f"{store:14s} {rel}")
        return 0

    selected = SCRAPERS
    if args.stores:
        wanted = {s.lower() for s in args.stores}
        selected = [s for s in SCRAPERS if s[0].lower() in wanted]
        if not selected:
            print(f"No matching stores for: {args.stores}")
            return 2

    started = datetime.now()
    log_dir = LOGS_DIR / started.strftime("%Y-%m-%d")
    log_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 70)
    print(f"03_Clothing daily run started at {started:%Y-%m-%d %H:%M:%S}")
    print(f"[PARALLEL] Running {len(selected)} scraper(s) with {args.workers} workers")

    results = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = [pool.submit(run_one, store, rel, timeout, log_dir) for store, rel, timeout in selected]
        for fut in as_completed(futures):
            results.append(fut.result())

    # Scrapers name files by the day they ran, so a run past midnight has two dates
    dates = sorted({started.strftime("%Y-%m-%d"), datetime.now().strftime("%Y-%m-%d")})
    codes_ok = add_basket_codes(dates, log_dir)

    failed = sorted((r for r in results if r["status"] != "DATA_OK"), key=lambda r: r["store"])
    print("\n" + "=" * 70)
    print("FINAL SUMMARY")
    print("=" * 70)
    print(f"Total:      {len(results)}")
    print(f"Successful: {len(results) - len(failed)}")
    print(f"Failed:     {len(failed)}")
    print(f"Codes:      {'OK' if codes_ok else 'FAILED'} ({', '.join(dates)})")
    if failed:
        print("\nFailed scrapers:")
        for r in failed:
            print(f" - 03_Clothing / {r['store']} [{r['status']}]: {r['script']}")
    return 1 if failed or not codes_ok else 0


if __name__ == "__main__":
    sys.exit(main())
