"""Run every provider scraper under Codes/ and save one CSV per provider under Datas/.

    python Codes/run_all.py                      # full run (about 10 minutes)
    python Codes/run_all.py --quick              # a few Domino's pages, to check that everything works
    python Codes/run_all.py --only "Domino's" Enuygun   # providers whose path contains one of these
    python Codes/run_all.py --audit audit.csv    # also list every item read and what happened to it

From Python: ``from run_all import run_all; report = run_all()``.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
import sys
import traceback

sys.path.insert(0, str(Path(__file__).resolve().parent))

from scraper_common.http import PoliteClient  # noqa: E402
from scraper_common.output import (EMPTY, FAILED, SUCCESS, Outcome, capture_run_date,  # noqa: E402
                                   validate_rows, write_result_csv)
from scraper_common.paths import CODES_ROOT, DATAS_ROOT, PROJECT_ROOT, result_filename  # noqa: E402
from scraper_common.providers import Context, Provider, StoppingClient, discover  # noqa: E402

REQUEST_DELAY = 5.0      # seconds between requests (all hosts share one queue)
REQUEST_TIMEOUT = 90.0   # hotel searches query many suppliers and can be slow
AUDIT_FIELDS = ("provider", "section", "item", "price", "code", "result", "published")


def console_log(message: str) -> None:
    """print() that survives consoles without UTF-8 (₺ or Turkish letters)."""
    try:
        print(message, flush=True)
    except UnicodeEncodeError:
        encoding = getattr(sys.stdout, "encoding", None) or "ascii"
        print(message.encode(encoding, "replace").decode(encoding), flush=True)


@dataclass
class ReportEntry:
    provider: str
    kind: str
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


def _collect(provider: Provider, context: Context) -> tuple[Outcome, set[str]]:
    """The provider's outcome and the codes its rows may carry."""
    allowed = provider.allowed_codes()
    try:
        module = provider.load()
        allowed = provider.allowed_codes(module)
        outcome = module.collect(context)
    except Exception as error:  # one provider failing must not stop the others
        context.log(traceback.format_exc())
        return Outcome.failed(f"scraper crashed: {type(error).__name__}: {error}"), allowed
    if not isinstance(outcome, Outcome):
        return Outcome.failed(f"collect() returned {type(outcome).__name__}, not an Outcome"), allowed
    return outcome, allowed


def _finalise(provider: Provider, outcome: Outcome, allowed: set[str], datas_root: Path,
              run_date: date) -> ReportEntry:
    def entry(status, message, path=None, rows=0):
        return ReportEntry(provider.name, provider.kind, status, rows, message, path)

    if outcome.status == FAILED:
        return entry(FAILED, outcome.message or "failed")
    if outcome.status not in (SUCCESS, EMPTY) or (outcome.status == SUCCESS) != bool(outcome.rows):
        return entry(FAILED, f"inconsistent outcome {outcome.status!r} with {len(outcome.rows)} rows")
    problems = validate_rows(outcome.rows, allowed)
    if problems:
        shown = "; ".join(problems[:3]) + (f"; +{len(problems) - 3} more" if len(problems) > 3 else "")
        return entry(FAILED, f"validation failed, existing file kept: {shown}")
    # Only a completed, validated collection replaces a file of the same date.
    path = provider.data_folder(datas_root) / result_filename(provider.name, run_date)
    try:
        write_result_csv(path, outcome.rows)
    except OSError as error:
        return entry(FAILED, f"could not write {path}: {error}")
    return entry(outcome.status, outcome.message, path, len(outcome.rows))


def _write_audit(path: Path, entries: list[dict], log) -> None:
    """Every item read and what happened to it. UTF-8 with a BOM so
    spreadsheet programs show Turkish letters; not a result file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, AUDIT_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(entries)
    log(f"[audit] {len(entries)} items written to {path}")


def run_all(*, quick: bool = False, only: list[str] | None = None, codes_root: Path = CODES_ROOT,
            datas_root: Path = DATAS_ROOT, audit_path: Path | None = None, client=None,
            now: datetime | None = None, log=console_log) -> RunReport:
    """Run the providers in turn and save each one's CSV; return the report."""
    # 1. One run date for every file.
    run_date = capture_run_date(now)
    providers = discover(codes_root)
    if only:
        wanted = [text.casefold() for text in only]
        # The path, so that a booking site ("Enuygun") selects all its cities.
        providers = [p for p in providers if any(text in p.relative.as_posix().casefold() for text in wanted)]
    log(f"Run {run_date:%Y-%m-%d} (Europe/Istanbul): {len(providers)} providers")

    # 2. Every provider, sharing one polite client; a host that refuses
    #    access is not asked again in this run.
    shared = StoppingClient(client or PoliteClient(REQUEST_DELAY, REQUEST_TIMEOUT))
    report = RunReport(run_date)
    audit: list[dict] = []
    for provider in providers:
        provider.data_folder(datas_root).mkdir(parents=True, exist_ok=True)
        log(f"\n=== {provider.relative.as_posix()} ===")
        context = Context(shared, run_date, log=log, quick=quick, provider=provider.name, audit=audit)
        report.entries.append(_finalise(provider, *_collect(provider, context), datas_root, run_date))
        entry = report.entries[-1]
        log(f"{entry.status.upper()}: {entry.message}")

    # 3. Report.
    log(f"\n=== Results for {run_date:%Y-%m-%d} ===")
    for entry in report.entries:
        where = ""
        if entry.path is not None:
            try:
                where = f" -> {entry.path.relative_to(PROJECT_ROOT)}"
            except ValueError:
                where = f" -> {entry.path}"
        log(f"{entry.status.upper():8} {entry.provider} ({entry.row_count} rows): {entry.message}{where}")
    log(f"{len(report.with_status(SUCCESS))} succeeded, {len(report.with_status(EMPTY))} empty, "
        f"{len(report.with_status(FAILED))} failed")
    if audit_path is not None:
        _write_audit(audit_path, audit, log)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--quick", action="store_true", help="read only a few Domino's product pages")
    parser.add_argument("--only", nargs="+", metavar="NAME", help="run only providers whose path contains NAME")
    parser.add_argument("--audit", type=Path, metavar="CSV",
                        help="also write every item read and its classification to this CSV")
    parser.add_argument("--data-root", type=Path, default=DATAS_ROOT, metavar="DIR",
                        help="write results under this folder instead of Datas (for test runs)")
    args = parser.parse_args(argv)
    report = run_all(quick=args.quick, only=args.only, audit_path=args.audit, datas_root=args.data_root)
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
