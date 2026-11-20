"""Collect current transport tariffs. See README.md for output and scope."""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from common import EvidenceClient, now, save_receipt, write_csv
from sources import SOURCES

DEFAULT_OUTPUT_ROOT = Path(__file__).resolve().parents[4] / "Datas"
SOURCE_GROUPS = {"PetrolOfisi": "FuelAndTariffs", "Opet": "FuelAndTariffs",
                 "IsikSurucu": "Services", "TUVTURK": "Services", "YurticiKargo": "Services"}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=list(SOURCES), action="append", help="Repeat to limit sources; default is all registered sources")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT, help="InflationItems/Datas root; category/group/source paths are appended")
    parser.add_argument("--evidence-root", type=Path, required=True, help="Outside-repository folder for source captures and receipts")
    parser.add_argument("--date", type=date.fromisoformat, default=now().date(), help="Observation date; must be today's Istanbul date")
    args = parser.parse_args(argv)
    if args.date != now().date():
        parser.error("Live collection may only use today's Istanbul date; historical relabelling is disabled")
    failures = 0
    for name in args.source or list(SOURCES):
        slug, collect = SOURCES[name]
        folder = args.evidence_root / args.date.isoformat() / name
        client = EvidenceClient(folder)
        receipt = {"source": name, "observation_date": args.date.isoformat(), "started_at": now().isoformat()}
        try:
            rows, details = collect(client, args.date)
            if now().date() != args.date:
                raise ValueError("Date changed during collection; rerun for the new day")
            output = args.output_root / "07_Transport" / SOURCE_GROUPS[name] / name / f"{slug}_{args.date}.csv"
            sha = write_csv(output, rows)
            receipt.update(status="ok", rows=len(rows), output=str(output), output_sha256=sha, details=details)
            print(f"{name}: OK ({len(rows)} rows) {output}", flush=True)
        except Exception as exc:
            failures += 1
            receipt.update(status="failed", error=f"{type(exc).__name__}: {exc}")
            print(f"{name}: FAILED {receipt['error']}", flush=True)
        finally:
            receipt.update(finished_at=now().isoformat(), requests=client.requests)
            save_receipt(folder / "receipt.json", receipt)
            client.session.close()
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
