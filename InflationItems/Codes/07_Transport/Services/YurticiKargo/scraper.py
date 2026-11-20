"""Collect YurticiKargo prices with the shared category 07 tariff collector."""
from pathlib import Path
import sys

CORE = Path(__file__).resolve().parents[2] / "Services" / "_tariff_core"
sys.path.insert(0, str(CORE))
from run_tariffs import main


if __name__ == "__main__":
    raise SystemExit(main(["--source", "YurticiKargo", *sys.argv[1:]]))
