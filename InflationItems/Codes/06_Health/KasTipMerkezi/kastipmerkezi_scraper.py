import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

STORE = "KasTipMerkezi"
PAGES = [
    ("MR (SGK'lı indirimli)",
     "https://www.kastipmerkezi.com.tr/goruntuleme-yontemleri/manyetik-rezonans-goruntuleme-mr-fiyatlari-ne-kadar/"),
    ("Bilgisayarlı Tomografi (SGK'lı indirimli)",
     "https://www.kastipmerkezi.com.tr/goruntuleme-yontemleri/bilgisayarli-tomografi-bt-fiyatlari-ne-kadar/"),
]
MIN_ROWS = 12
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
ITEM_RE = re.compile(r"^(?P<name>.+?)\s*(?:Fiyatı)?\s*:\s*(?P<price>\d[\d.]*)\s*TL")


def scrape_page(url, section):
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")
    modified = soup.find("meta", property="article:modified_time")

    intro = soup.find(lambda tag: tag.name == "p" and "fiyat listesi aşağıdaki" in tag.get_text())
    price_list = intro.find_next("ul") if intro else None
    rows = []
    for li in price_list.find_all("li") if price_list else []:
        text = " ".join(li.get_text(" ", strip=True).split()).replace(" )", ")").replace("( ", "(")
        match = ITEM_RE.match(text)
        if match:
            rows.append((match.group("name"), float(match.group("price").replace(".", "")), section))
    return rows, modified.get("content") if modified else None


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
    rows = []
    for i, (section, url) in enumerate(PAGES):
        if i:
            time.sleep(1)
        page_rows, modified = scrape_page(url, section)
        print(f"  {section}: {len(page_rows)} rows, page modified {modified}")
        rows.extend(page_rows)
    if len(rows) < MIN_ROWS:
        print(f"{STORE}: only {len(rows)} rows (expected >= {MIN_ROWS}), nothing written", file=sys.stderr)
        sys.exit(1)
    path = write_csv(rows)
    print(f"{STORE}: {len(rows)} rows, {time.time() - start:.1f}s -> {path}")


if __name__ == "__main__":
    main()
