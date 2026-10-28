import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "Armut"
BASE = "https://armut.com/fiyatlari/"
# (slug, service, region); the national page and İstanbul, the only city page whose band
# differed from the national one on 2026-10-27, plus the national pages of the closely
# related physiotherapy services.
PAGES = [
    ("fizik-tedavi-fizyoterapist_73", "Fizik Tedavi (Fizyoterapist)", "Türkiye"),
    ("istanbul-fizik-tedavi-fizyoterapist_73_34", "Fizik Tedavi (Fizyoterapist)", "İstanbul"),
    ("evde-fizik-tedavi_1314", "Evde Fizik Tedavi", "Türkiye"),
    ("manuel-terapi_1873", "Manuel Terapi", "Türkiye"),
    ("lenfodem-fizyoterapi_83741", "Lenfödem Fizyoterapi", "Türkiye"),
    ("manuel-lenf-drenaji_84966", "Manuel Lenf Drenajı", "Türkiye"),
    ("cocuk-fizyoterapist_82072", "Çocuk Fizyoterapist", "Türkiye"),
    ("spor-fizyoterapisti_79166", "Spor Fizyoterapisti", "Türkiye"),
]
MIN_ROWS = 12  # two ends of the band for each of the 8 pages
DELAY = 1.0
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
AVERAGE_RE = re.compile(r"Ortalama Fiyat\s+(?P<low>\d[\d.]*)\s*TL\s*-\s*(?P<high>\d[\d.]*)\s*TL")


def scrape_page(session, slug):
    response = session.get(BASE + slug, timeout=30)
    response.raise_for_status()
    text = BeautifulSoup(response.content, "html.parser").get_text(" ", strip=True)
    match = AVERAGE_RE.search(text)
    if not match:
        return None
    return float(match.group("low").replace(".", "")), float(match.group("high").replace(".", ""))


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
    session = requests.Session()
    session.headers.update(HEADERS)
    rows, missing = [], []
    for i, (slug, service, region) in enumerate(PAGES):
        if i:
            time.sleep(DELAY)
        result = scrape_page(session, slug)
        if result is None:
            missing.append(slug)
            continue
        low, high = result
        # Armut publishes a low-high band of its quotes; both ends are kept as prices.
        rows.append((f"{service} - {region} ortalama seans, alt sınır", low, service))
        rows.append((f"{service} - {region} ortalama seans, üst sınır", high, service))
        print(f"  {service} / {region}: {low:.0f} - {high:.0f} TL")
    if missing:
        print(f"  no average found on: {', '.join(missing)}")
    if len(rows) < MIN_ROWS:
        print(f"{STORE}: only {len(rows)} rows (expected >= {MIN_ROWS}), nothing written", file=sys.stderr)
        sys.exit(1)
    path = write_csv(rows)
    print(f"{STORE}: {len(rows)} rows, {time.time() - start:.1f}s -> {path}")


if __name__ == "__main__":
    main()
