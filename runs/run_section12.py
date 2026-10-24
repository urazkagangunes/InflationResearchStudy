
from pathlib import Path
from datetime import datetime
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

BASE = ROOT / "InflationItems/Codes/12_Insurance/MoneyTransferFees"

SCRAPERS = [
    "Akbank/akbank_scraper.py",
    "DenizBank/denizbank_scraper.py",
    "GarantiBBVA/garanti_bbva_scraper.py",
    "IsBank/isbank_scraper.py",
    "YapiKredi/yapikredi_scraper.py",
]


def main():
    print(f"\nSection 12 scraping started: {datetime.now()}", flush=True)

    successful = 0
    failed = 0

    for scraper in SCRAPERS:
        script_path = BASE / scraper

        print(f"\nRunning: {scraper}", flush=True)

        try:
            result = subprocess.run(
                [sys.executable, str(script_path)],
                cwd=str(ROOT),
                timeout=180,
                check=False,
            )

            if result.returncode == 0:
                successful += 1
                print(f"SUCCESS: {scraper}", flush=True)
            else:
                failed += 1
                print(
                    f"FAILED: {scraper} (exit code {result.returncode})",
                    flush=True,
                )

        except (subprocess.TimeoutExpired, OSError) as error:
            failed += 1
            print(f"ERROR: {scraper} - {error}", flush=True)

    print("\n-----------------------------", flush=True)
    print(f"Successful scrapers: {successful}", flush=True)
    print(f"Failed scrapers: {failed}", flush=True)
    print(f"Finished: {datetime.now()}", flush=True)

    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
