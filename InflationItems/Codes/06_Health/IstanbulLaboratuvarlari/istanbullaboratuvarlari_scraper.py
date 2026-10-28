import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "IstanbulLaboratuvarlari"
URL = "https://www.labistanbul.com.tr/kadikoy-ultrason.html"
MIN_ROWS = 25
SECTION = "Ultrason ve Renkli Doppler (SGK'lı indirimli)"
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
LINE_RE = re.compile(r"^(?P<name>.+?)\s+(?P<price>\d[\d.]*)\s*TL\s*$")


def scrape():
    response = requests.get(URL, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    start = soup.find(lambda tag: tag.name == "h2" and "fiyatlarımız için" in tag.get_text())
    if start is None:
        return []
    rows = []
    for p in start.find_all_next("p"):
        if "FİYATLARIMIZ" in p.get_text():
            break
        for br in p.find_all("br"):
            br.replace_with("\n")
        # Amounts are sometimes split across tags ("<strong>34</strong><strong>00 TL</strong>"),
        # so the text is joined without a separator.
        for line in p.get_text("").splitlines():
            match = LINE_RE.match(" ".join(line.split()))
            if match:
                price = float(match.group("price").replace(".", ""))
                rows.append((match.group("name"), price, SECTION))
    return rows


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
    rows = scrape()
    if len(rows) < MIN_ROWS:
        print(f"{STORE}: only {len(rows)} rows (expected >= {MIN_ROWS}), nothing written", file=sys.stderr)
        sys.exit(1)
    path = write_csv(rows)
    print(f"{STORE}: {len(rows)} rows, {time.time() - start:.1f}s -> {path}")


if __name__ == "__main__":
    main()
