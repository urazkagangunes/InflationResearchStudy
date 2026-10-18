#!/usr/bin/env python3
"""
Private (vakıf) university tuition fees in Turkey -> CSV for the CPI project.

Source : https://universiteden.com/ucretler  (2026-2027 annual fees, one page)
Output : InflationItems/Datas/10_Education/Private_University/private_university_YYYY-MM-DD.csv
Columns: product_name, price, category_number, sub_category_number

Put this file in:  InflationItems/Codes/10_Education/Private_University/
It finds the Datas folder by itself, so you can run it from any directory:

    pip install requests beautifulsoup4
    python private_university.py
"""

import csv
import re
import sys
import time
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# ---------------------------------------------------------------- settings
SOURCE_URL = "https://universiteden.com/ucretler"
CATEGORY_NUMBER = 10              # 10 = Education
SUB_CATEGORY_NUMBER = 1040001     # 1040001 = Private university fee
DATA_SUBFOLDER = Path("Datas") / "10_Education" / "Private_University"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; StudentResearchBot/1.0; senior design project - price index)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY_SECONDS = 2     # pause between pages (only matters if the site paginates)
MAX_PAGES = 30
EXPECTED_UNIS = 94    # the site says it lists 94 universities (incl. Cyprus)

COLUMNS = ["product_name", "price", "category_number", "sub_category_number"]


# ---------------------------------------------------------------- where to save
def find_output_dir() -> Path:
    """Walk up from this script until we find the folder that contains 'Datas'."""
    here = Path(__file__).resolve().parent
    for folder in [here, *here.parents]:
        if (folder / "Datas").is_dir():
            return folder / DATA_SUBFOLDER
    # Not inside the project (e.g. testing alone): save next to the script
    print("WARNING: 'Datas' folder not found above this script; saving next to it.", file=sys.stderr)
    return here


# ---------------------------------------------------------------- scraping
def fetch(url: str, session: requests.Session) -> str:
    for attempt in range(3):
        try:
            r = session.get(url, headers=HEADERS, timeout=30)
            r.raise_for_status()
            r.encoding = "utf-8"   # the site is UTF-8; guessing can break 'ı', 'ü' etc.
            return r.text
        except requests.RequestException as e:
            print(f"  ! could not get {url} ({e}), retrying...", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"Failed to download {url}")


def parse_price(text: str):
    """'1.050.000 ₺/ Yıl' -> 1050000.0 ; '728.688,80 ₺/ Yıl' -> 728688.8 ; '-' -> None"""
    num = re.sub(r"[^\d.,]", "", text or "")
    if not re.search(r"\d", num):
        return None
    try:
        return float(num.replace(".", "").replace(",", "."))
    except ValueError:
        return None


TYPE_RE = re.compile(r"(\w+)[\s\W]*?\b(Vakıf|Devlet)\b", re.IGNORECASE)


def university_info(table):
    """Return (university name, city, type) from the heading above a fee table.

    All text between the university heading and its table is collected (e.g.
    'İstanbul Vakıf Üniversitesi Üniversite Profili →'), then searched for
    '<city> Vakıf' or '<city> Devlet', however the HTML tags are arranged.
    """
    h2 = table.find_previous(["h2", "h3"])
    if h2 is None:
        return "", "", ""
    name = " ".join(h2.get_text(" ", strip=True).split())

    parts = []
    for el in h2.next_elements:
        if el is table:
            break
        if isinstance(el, str) and el.strip():
            parts.append(el.strip())
    between = " ".join(" ".join(parts).split())
    between = between.replace(name, " ", 1)   # don't match words inside the university's own name

    m = TYPE_RE.search(between)
    if m:
        kind = "Vakıf" if m.group(2).lower() in ("vakıf", "vakif") else "Devlet"
        return name, m.group(1), kind
    return name, "", ""


def parse_page(html: str):
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for table in soup.find_all("table"):
        if "ÜCRET" not in table.get_text(" ", strip=True).upper():
            continue
        uni, city, kind = university_info(table)
        for tr in table.find_all("tr"):
            # " ".join(...split()) removes line breaks / double spaces inside names
            cells = [" ".join(td.get_text(" ", strip=True).split()) for td in tr.find_all("td")]
            if len(cells) < 3:
                continue
            rows.append({
                "university": uni, "city": city, "type": kind,
                "level": cells[0], "program": cells[1], "price": parse_price(cells[2]),
            })
    return soup, rows


def next_pages(soup, current_url):
    links = []
    for a in soup.find_all("a", href=True):
        href = urljoin(current_url, a["href"])
        p = urlparse(href)
        if p.netloc != urlparse(SOURCE_URL).netloc or not p.path.startswith("/ucretler"):
            continue
        if "next" in " ".join(a.get("rel", [])) or re.search(r"(page|sayfa)=\d+", p.query):
            links.append(href)
    return links


# ---------------------------------------------------------------- main
def main():
    session = requests.Session()
    queue, visited, raw = [SOURCE_URL], set(), []
    last_html = ""
    while queue and len(visited) < MAX_PAGES:
        url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)
        print(f"-> {url}")
        html = fetch(url, session)
        last_html = html
        soup, rows = parse_page(html)
        print(f"   {len(rows)} rows")
        raw.extend(rows)
        queue += [u for u in next_pages(soup, url) if u not in visited and u not in queue]
        if queue:
            time.sleep(DELAY_SECONDS)

    all_unis = {r["university"] for r in raw}

    # Keep: private (vakıf) universities in Turkey, rows that actually have a price
    out, seen = [], set()
    for r in raw:
        if r["type"] != "Vakıf" or r["city"] == "Kıbrıs" or r["price"] is None:
            continue
        product_name = f'{r["university"]} - {r["level"]} - {r["program"]}'
        if product_name in seen:
            continue
        seen.add(product_name)
        price = int(r["price"]) if r["price"].is_integer() else round(r["price"], 2)
        out.append({
            "product_name": product_name,
            "price": price,
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
        })

    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"private_university_{date.today().isoformat()}.csv"
    with out_file.open("w", newline="", encoding="utf-8-sig") as f:   # utf-8-sig: Excel shows Turkish letters
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(out)

    print("\n=== SUMMARY ===")
    print(f"Universities on site: {len(all_unis)}  |  kept (Turkey, vakıf): {len({r['product_name'].split(' - ')[0] for r in out})}")
    print(f"Rows written: {len(out)}")
    print(f"Saved to: {out_file}")
    # Show how a few universities were classified (quick sanity check)
    print("\nSample of detected universities (name | city | type):")
    shown = set()
    for r in raw:
        if r["university"] not in shown:
            shown.add(r["university"])
            print(f"  {r['university']} | {r['city'] or '?'} | {r['type'] or '?'}")
        if len(shown) >= 5:
            break

    if not out:
        debug = Path(__file__).resolve().parent / "debug_page.html"
        debug.write_text(last_html, encoding="utf-8")
        print(f"\nERROR: no rows kept. Saved the page to {debug} — send the output above for a fix.")
    if len(all_unis) < EXPECTED_UNIS:
        print(f"WARNING: site says {EXPECTED_UNIS} universities but only {len(all_unis)} were found. "
              "The page layout may have changed — send this output to your team.")


if __name__ == "__main__":
    main()