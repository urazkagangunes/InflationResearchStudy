"""Run the whole CPI category 11 collection.

    python Code/run_all.py            # full run (restaurants take about 25 minutes)
    python Code/run_all.py --quick    # small sample to check that everything works
    python Code/run_all.py --audit audit.csv   # also list every item and its classification

From Python: ``from run_all import run_all; report = run_all()``.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
import sys
import traceback

sys.path.insert(0, str(Path(__file__).resolve().parent))

from accommodation_scraper import AccommodationScraper  # noqa: E402
from accommodation_scraper.config import AccommodationConfig  # noqa: E402
from restaurant_scraper.config import RestaurantConfig  # noqa: E402
from restaurant_scraper.scraper import RestaurantScraper  # noqa: E402
from scraper_common.hierarchy import CATEGORY_CSV, DATA_ROOT, PROJECT_ROOT, Category, Hierarchy  # noqa: E402
from scraper_common.output import (EMPTY, FAILED, SUCCESS, CategoryOutcome, capture_run_date,  # noqa: E402
                                   result_path, validate_rows, write_result_csv)


def console_log(message: str) -> None:
    """print() that survives consoles without UTF-8 (₺ or emoji in names)."""
    try:
        print(message, flush=True)
    except UnicodeEncodeError:
        encoding = getattr(sys.stdout, "encoding", None) or "ascii"
        print(message.encode(encoding, "replace").decode(encoding), flush=True)


@dataclass
class ReportEntry:
    code: str
    name: str
    status: str
    row_count: int
    message: str
    path: Path | None = None


@dataclass
class RunReport:
    run_date: date
    entries: list[ReportEntry] = field(default_factory=list)

    def with_status(self, status: str) -> list[ReportEntry]:
        return [entry for entry in self.entries if entry.status == status]

    @property
    def ok(self) -> bool:
        return not self.with_status(FAILED)


def _run_scraper(label: str, scraper, targets: list[Category], log) -> dict[str, CategoryOutcome]:
    log(f"\n=== {label} scraper: {len(targets)} categories ===")
    try:
        return scraper.run(targets)
    except Exception as error:  # one scraper failing must not stop the other
        log(traceback.format_exc())
        return {category.code: CategoryOutcome.failed(f"{label} scraper crashed: {type(error).__name__}: {error}")
                for category in targets}


def _finalise(category: Category, outcome: CategoryOutcome | None, data_root: Path, run_date: date) -> ReportEntry:
    def entry(status, message, path=None, rows=0):
        return ReportEntry(category.code, category.name, status, rows, message, path)

    if outcome is None:
        return entry(FAILED, "scraper returned no result for this category")
    if outcome.status == FAILED:
        return entry(FAILED, outcome.message or "failed")
    if outcome.status not in (SUCCESS, EMPTY) or (outcome.status == SUCCESS) != bool(outcome.rows):
        return entry(FAILED, f"inconsistent outcome {outcome.status!r} with {len(outcome.rows)} rows")
    problems = validate_rows(outcome.rows, category)
    if problems:
        shown = "; ".join(problems[:3]) + (f"; +{len(problems) - 3} more" if len(problems) > 3 else "")
        return entry(FAILED, f"validation failed, existing file kept: {shown}")
    path = result_path(category, data_root, run_date)
    try:
        write_result_csv(path, outcome.rows)
    except OSError as error:
        return entry(FAILED, f"could not write {path}: {error}")
    return entry(outcome.status, outcome.message, path, len(outcome.rows))


def run_all(*, quick: bool = False, data_root: Path = DATA_ROOT, csv_path: Path = CATEGORY_CSV,
            audit_path: Path | None = None, restaurant_scraper=None, accommodation_scraper=None,
            now: datetime | None = None, log=console_log) -> RunReport:
    """Collect every terminal category of CPI class 11 and save one CSV each.

    ``audit_path`` optionally receives a CSV of every collected menu item with
    its assigned category or exclusion reason (keep it outside Data). Hotels
    and dormitory fees go to a second file next to it, "<name>-accommodation.csv".
    """
    # 1. Category hierarchy (raises if the CSV no longer matches the README mapping).
    hierarchy = Hierarchy.load(csv_path)
    # 2. One run date for every file, then the matching output folders.
    run_date = capture_run_date(now)
    for category in hierarchy.terminals:
        category.folder(data_root).mkdir(parents=True, exist_ok=True)
    log(f"CPI category 11 run {run_date:%y-%m-%d} (Europe/Istanbul): {len(hierarchy.terminals)} categories")

    # 3-4. Both scrapers; each returns one outcome per category.
    restaurant_scraper = restaurant_scraper or RestaurantScraper(
        RestaurantConfig.quick() if quick else RestaurantConfig(), log=log, audit_path=audit_path)
    accommodation_scraper = accommodation_scraper or AccommodationScraper(
        AccommodationConfig.quick() if quick else AccommodationConfig(), run_date=run_date, log=log,
        audit_path=audit_path and audit_path.with_name(f"{audit_path.stem}-accommodation{audit_path.suffix}"))
    outcomes = {}
    outcomes.update(_run_scraper("Restaurant", restaurant_scraper, hierarchy.restaurant_targets, log))
    outcomes.update(_run_scraper("Accommodation", accommodation_scraper, hierarchy.accommodation_targets, log))

    # 5-6. Validate and save; a failed category keeps any existing file.
    report = RunReport(run_date)
    for category in hierarchy.terminals:
        report.entries.append(_finalise(category, outcomes.get(category.code), data_root, run_date))

    # 7. Report.
    log(f"\n=== Results for {run_date:%y-%m-%d} ===")
    for entry in report.entries:
        where = ""
        if entry.path is not None:
            try:
                where = f" -> {entry.path.relative_to(PROJECT_ROOT)}"
            except ValueError:
                where = f" -> {entry.path}"
        log(f"{entry.status.upper():8} {entry.code}  {entry.name}: {entry.message}{where}")
    log(f"{len(report.with_status(SUCCESS))} succeeded, {len(report.with_status(EMPTY))} empty, "
        f"{len(report.with_status(FAILED))} failed")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--quick", action="store_true", help="collect a small sample (about 3 minutes)")
    parser.add_argument("--audit", type=Path, metavar="CSV",
                        help="also write every collected item and its classification to this CSV")
    parser.add_argument("--data-root", type=Path, default=DATA_ROOT, metavar="DIR",
                        help="write results under this folder instead of Data (for test runs)")
    args = parser.parse_args(argv)
    report = run_all(quick=args.quick, audit_path=args.audit, data_root=args.data_root)
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
