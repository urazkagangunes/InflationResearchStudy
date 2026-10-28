import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "Fizyoterapistimiz"
URL = "https://fizyoterapistimiz.com/fizyoterapi-ucretleri/"
MIN_ROWS = 8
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

    updated = soup.select_one("p.fzt-meta time")
    rows = []
    for block in soup.select("section.fzt-block"):
        heading = block.select_one("h2.fzt-h2")
        section = heading.get_text(" ", strip=True).replace(" ,", ",") if heading else ""
        for card in block.select("div.fzt-pc"):
            name = card.select_one(".fzt-pc-name")
            amount = card.select_one(".fzt-pc-amount")
            if not name or not amount:
                continue
            price = parse_tl(amount.get_text(" ", strip=True))
            if price:
                rows.append((f"{section} - {name.get_text(' ', strip=True)}", price, section))
    return rows, updated.get("datetime") if updated else None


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
    rows, updated = scrape()
    if len(rows) < MIN_ROWS:
        print(f"{STORE}: only {len(rows)} rows (expected >= {MIN_ROWS}), nothing written", file=sys.stderr)
        sys.exit(1)
    path = write_csv(rows)
    print(f"{STORE}: {len(rows)} rows, page updated {updated}, {time.time() - start:.1f}s -> {path}")


if __name__ == "__main__":
    main()
