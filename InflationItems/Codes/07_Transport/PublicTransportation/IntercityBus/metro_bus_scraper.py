"""Public-transport entry point for the unchanged fixed Metro bus cohort."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE.parents[3] / "Datas" / "07_Transport"
sys.path.insert(0, str(HERE.parents[1] / "Services"))
from additional_services_scraper import TSI, collect


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=["metro"], default="metro")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT, help="Root of category07 Datas")
    parser.add_argument("--evidence-root", type=Path, default=Path.cwd() / "metro-bus-evidence")
    args = parser.parse_args()
    result = collect("metro", args.output_root, args.evidence_root, datetime.now(TSI), HERE / "quote_config.json")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
