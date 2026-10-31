"""Cigarette prices from a Rize Takip daily "güncel sigara fiyatları" article.

The article is plain text, one product per line ("MARLBORO EDGE: 123 TL"),
grouped under company headings. Each list is a new article with a new link
(14 and 22 October 2026, for instance), so the newest one is taken from the
site's news sitemap, which reaches back about four weeks. If it lists none,
nothing is written rather than an old list being filed as today's. A link can
still be passed as an argument.

A line with two prices ("130 TL'den 140 TL'ye") is left out, so that the old
price of a price rise is never read as the current one.

Output: rizetakip_YYYY-MM-DD.csv with product_name, price, category_number,
sub_category_number, in the data folder that mirrors this code folder
(InflationItems/Datas/02_Alcohol_Tobacco/RizeTakip). The codes come from the
group's coicop package: cigarettes get 0230101, the loose rolling tobacco
lines 0. If the day's file exists, nothing is fetched or written.
"""

import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402

NEWS_SITEMAP = "https://www.rizetakip.com/news-sitemap.xml"
ARTICLE = r"/Haber/guncel-zamli-sigara-fiyatlari-\d"
STORE = "RizeTakip"
# "PARLIAMENT MIDNIGHT: 140 TL" -> name, price
LINE = re.compile(r"^(.+?):\s*(\d[\d.,]*)\s*TL\.?$", re.IGNORECASE)


def parse_price(text):
    # "140", "1.050", "132,50" -> float
    numbers = re.findall(r"\d[\d.]*(?:,\d+)?", text)
    values = [float(n.replace(".", "").replace(",", ".")) for n in numbers]
    return round(sum(values) / len(values), 2) if values else None


def scrape(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for line in soup.get_text("\n").splitlines():
        line = " ".join(line.replace("\xa0", " ").split())
        m = LINE.match(line)
        if m:
            rows.append((m.group(1).strip(), m.group(2)))
    return rows


def main():
    day, folder = daily.today(), daily.data_dir(__file__)
    if daily.existing(folder, day):
        print(f"Today's file exists, left as it is: {daily.existing(folder, day)}")
        return
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        links = daily.sitemap_links(NEWS_SITEMAP, ARTICLE)
        if not links:
            print("No cigarette price article in the news sitemap; CSV not written.")
            sys.exit(1)
        url = links[0]
    print(f"Article: {url}")
    raw = scrape(url)

    rows, skipped = [], []
    for name, price_text in raw:
        price = parse_price(price_text)
        if price is None:
            skipped.append(f"{name}: {price_text}")
            continue
        # The article lists only cigarettes and loose tobacco.
        rows.append(coicop.row(name, price, "Sigara", STORE))

    if not rows:
        print("No prices found; CSV not written. Is the link a cigarette price article?")
        sys.exit(1)

    no_code = [r[0] for r in rows if r[3] == "0"]
    for name in no_code:
        print(f"No COICOP code for '{name}', written with 0")

    path, count = daily.save(rows, folder, STORE, day)

    for line in skipped:
        print(f"Skipped, price not readable: {line}")
    print(f"Written: {count} products -> {path}")


if __name__ == "__main__":
    main()