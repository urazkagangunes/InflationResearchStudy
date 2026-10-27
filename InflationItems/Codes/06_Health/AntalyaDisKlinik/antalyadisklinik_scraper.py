import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "AntalyaDisKlinik"
URL = "https://antalyadisklinik.com/dis/fiyatlar/49"
MIN_ROWS = 20
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402


def parse_tl(text):
    match = re.search(r"\d[\d.]*(?:,\d+)?", text)
    if not match:
        return None
    return float(match.group(0).replace(".", "").replace(",", "."))


def scrape():
    response = requests.get(URL, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    rows, skipped_eur = [], 0
    for table in soup.find_all("table"):
        section = ""
        for tr in table.find_all("tr"):
            cells = [c.get_text(" ", strip=True) for c in tr.find_all(["td", "th"])]
            cells = [c for c in cells if c]
            if len(cells) == 1:
                section = cells[0]
                continue
            if len(cells) != 2:
                continue
            name, price_text = cells
            # Implants and crowns are quoted in EUR for health tourists; only TL rows are kept.
            if "€" in price_text or "TL" not in price_text:
                skipped_eur += 1
                continue
            price = parse_tl(price_text)
            if price:
                rows.append((name, price, section))
    return rows, skipped_eur


def write_csv(rows):
    today = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{STORE.lower()}_{today}.csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(coicop.row(name, price, section, STORE) for name, price, section in rows)
    return path


def main():
    start = time.time()
    rows, skipped = scrape()
    if len(rows) < MIN_ROWS:
        print(f"{STORE}: only {len(rows)} rows (expected >= {MIN_ROWS}), nothing written", file=sys.stderr)
        sys.exit(1)
    path = write_csv(rows)
    print(f"{STORE}: {len(rows)} rows, {skipped} non-TL rows skipped, {time.time() - start:.1f}s -> {path}")


if __name__ == "__main__":
    main()
