"""
run_group10.py
==============
Master parallel runner for TÜİK Category 10 (Education Services / Eğitim Hizmetleri).
Subcategories:
  101: Early childhood and primary education
  102: Secondary education
  104: Tertiary education

Usage:
    python3 runs/run_group10.py                # Run all Category 10 scrapers
    python3 runs/run_group10.py --workers 2    # Concurrency limit
    python3 runs/run_group10.py --list         # List configured scrapers
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, date
from pathlib import Path


def _find_repo_root() -> Path:
    cur = Path(__file__).resolve()
    for p in cur.parents:
        if (p / "InflationItems").is_dir():
            return p
    return cur.parent.parent


REPO_ROOT = _find_repo_root()
CODES_DIR = REPO_ROOT / "InflationItems" / "Codes" / "10_Education"
DATAS_DIR = REPO_ROOT / "InflationItems" / "Datas" / "10_Education"
LOGS_DIR = REPO_ROOT / "logs" / "group10"

_VENV_PY = REPO_ROOT / ".venv" / "bin" / "python3"
if not _VENV_PY.exists():
    _VENV_PY = REPO_ROOT / "venv" / "bin" / "python3"
PYTHON = str(_VENV_PY) if _VENV_PY.exists() else sys.executable

MIN_ROWS = 5
DEFAULT_TIMEOUT = 3600  # 1 hour per scraper

STANDARDIZE_SCRIPT = CODES_DIR / "standardize_group10_headers.py"

# Configured Category 10 Scrapers (Name, relative script path, timeout)
SCRAPERS: list[tuple[str, str, int]] = [
    # Subcategory 101: Early childhood and primary
    ("Primary_Preschool", "Primary_Preschool/preschool_primary_scraper.py", DEFAULT_TIMEOUT),
    ("Private_Primary_School", "Private_Primary_School/private_primary_school_scraper.py", DEFAULT_TIMEOUT),
    ("OkulComTr_Preschool", "OkulComTr_Preschool/okul_preschool_scraper.py", DEFAULT_TIMEOUT),
    ("MajorChains_Primary", "MajorChains_Primary/chains_primary_scraper.py", DEFAULT_TIMEOUT),

    # Subcategory 102: Secondary education
    ("Kolejo_Secondary", "Kolejo/scrape_kolejo.py", DEFAULT_TIMEOUT),
    ("OkulComTr_Secondary", "OkulComTr_Secondary/okul_secondary_scraper.py", DEFAULT_TIMEOUT),
    ("Prestigious_HighSchools", "Prestigious_HighSchools/prestigious_highschools_scraper.py", DEFAULT_TIMEOUT),

    # Subcategory 104: Tertiary education
    ("Private_University", "Private_University/PrivateUniScraper.py", DEFAULT_TIMEOUT),
    ("Open_Education", "Open_Education/OpenEducationScraper.py", DEFAULT_TIMEOUT),
    ("Top_Foundation_Universities", "Top_Foundation_Universities/top_universities_scraper.py", DEFAULT_TIMEOUT),
]


def count_rows(path: Path) -> int:
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return max(0, sum(1 for line in f if line.strip()) - 1)
    except OSError:
        return 0


def run_single_scraper(name: str, rel_path: str, timeout: int, today_str: str) -> dict:
    script_path = CODES_DIR / rel_path
    log_file = LOGS_DIR / f"{name}_{today_str}.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)

    if not script_path.exists():
        return {
            "name": name,
            "status": "NOT_FOUND",
            "duration": 0.0,
            "error": f"Script not found: {script_path}",
        }

    start_time = time.time()
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"

    try:
        with open(log_file, "w", encoding="utf-8") as out:
            proc = subprocess.run(
                [PYTHON, str(script_path)],
                cwd=str(script_path.parent),
                stdout=out,
                stderr=subprocess.STDOUT,
                timeout=timeout,
                env=env,
            )
        duration = time.time() - start_time
        status = "SUCCESS" if proc.returncode == 0 else "ERROR"
        return {
            "name": name,
            "status": status,
            "duration": round(duration, 1),
            "exit_code": proc.returncode,
            "log": str(log_file),
        }
    except subprocess.TimeoutExpired:
        duration = time.time() - start_time
        return {
            "name": name,
            "status": "TIMEOUT",
            "duration": round(duration, 1),
            "log": str(log_file),
        }
    except Exception as e:
        duration = time.time() - start_time
        return {
            "name": name,
            "status": "EXCEPTION",
            "duration": round(duration, 1),
            "error": str(e),
            "log": str(log_file),
        }


def main():
    parser = argparse.ArgumentParser(description="TÜİK Category 10 (Education) Master Runner")
    parser.add_argument("--workers", type=int, default=2, help="Number of concurrent workers (default: 2)")
    parser.add_argument("--list", action="store_true", help="List all configured scrapers")
    parser.add_argument("names", nargs="*", help="Optional specific scraper names to run")
    args = parser.parse_args()

    if args.list:
        print("Configured Category 10 Scrapers:")
        for name, path, timeout in SCRAPERS:
            print(f"  - {name:28} -> {path} (timeout: {timeout}s)")
        return

    today_str = date.today().strftime("%Y-%m-%d")
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    to_run = SCRAPERS
    if args.names:
        filter_names = set(args.names)
        to_run = [s for s in SCRAPERS if s[0] in filter_names]

    print("=" * 70)
    print(f"  TÜİK Category 10 (Education Services) Scraping Run: {today_str}")
    print(f"  Scrapers to execute: {len(to_run)} | Workers: {args.workers}")
    print("=" * 70)

    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(run_single_scraper, name, path, timeout, today_str): name
            for name, path, timeout in to_run
        }
        for future in as_completed(futures):
            res = future.result()
            results.append(res)
            print(f"[{res['status']:7}] {res['name']:28} ({res['duration']}s)")

    # Standardization pass
    print("\n" + "-" * 70)
    print("Running Category 10 Header Standardization...")
    if STANDARDIZE_SCRIPT.exists():
        subprocess.run([PYTHON, str(STANDARDIZE_SCRIPT), today_str], cwd=str(REPO_ROOT))

    # Inflation Calculation pass
    INFLATION_SCRIPT = REPO_ROOT / "Inflations" / "Codes" / "10_Education" / "group10_inflation.py"
    if INFLATION_SCRIPT.exists():
        print("\n" + "-" * 70)
        print("Running Category 10 Inflation Calculation...")
        subprocess.run([PYTHON, str(INFLATION_SCRIPT), "--date", today_str], cwd=str(REPO_ROOT))

    print("\n" + "=" * 70)
    print("  Execution Summary:")
    print("=" * 70)
    for res in sorted(results, key=lambda x: x["name"]):
        print(f"  {res['name']:28} : {res['status']:10} ({res['duration']}s)")

    has_failures = any(r["status"] != "SUCCESS" for r in results)
    sys.exit(1 if has_failures else 0)


if __name__ == "__main__":
    main()
