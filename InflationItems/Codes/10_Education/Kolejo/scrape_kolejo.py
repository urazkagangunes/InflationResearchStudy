#!/usr/bin/env python3
"""
Kolejo Secondary Education Scraper (Middle & High School Fees).
TÜİK Items:
    1020001: Private lower secondary school fee (Özel ortaokul ücreti)
    1020002: Private upper secondary school fee (Özel lise ücreti)
Category: 10 (Education services)

Target source:
    https://kolejo.com/ozel-okullar/<province>/ortaokul?ilan=1
    https://kolejo.com/ozel-okullar/<province>/lise?ilan=1

Outputs:
    InflationItems/Datas/10_Education/Kolejo/kolejo_ortaokul_YYYY-MM-DD.csv
    InflationItems/Datas/10_Education/Kolejo/kolejo_lise_YYYY-MM-DD.csv
Columns: product_name, price, category_number, sub_category_number
"""

import re
import sys
import time
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag

import pandas as pd
import requests
from bs4 import BeautifulSoup

# ============================================================
# CONFIGURATION
# ============================================================

BASE_URL = "https://kolejo.com"
CURRENT_YEAR = "2026-2027"
REQUEST_DELAY = 0.5            # Polite crawl delay
MAX_LISTING_PAGES = 30         # Maximum pagination per province/level
TOP_REGION_CHARS = 800

OUTPUTS = {
    "ortaokul": {
        "filename": "kolejo_ortaokul",
        "category_number": 10,
        "sub_category_number": 1020001,
    },
    "lise": {
        "filename": "kolejo_lise",
        "category_number": 10,
        "sub_category_number": 1020002,
    },
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

session = requests.Session()
session.headers.update(HEADERS)


# ============================================================
# HELPERS
# ============================================================

def find_output_dir() -> Path:
    here = Path(__file__).resolve().parent
    for folder in [here, *here.parents]:
        if (folder / "InflationItems" / "Datas").is_dir():
            return folder / "InflationItems" / "Datas" / "10_Education" / "Kolejo"
        elif (folder / "Datas").is_dir():
            return folder / "Datas" / "10_Education" / "Kolejo"
    return here


def clean_text(value):
    return re.sub(r"\s+", " ", str(value or "").replace("\xa0", " ")).strip()


def parse_amount(raw):
    """'540.000' -> 540000 ; '1.250.000,00' -> 1250000"""
    if not raw:
        return None
    raw = str(raw).strip().split(",")[0].replace(".", "")
    if not raw.isdigit():
        return None
    amount = int(raw)
    return amount if amount >= 15000 else None


def get_page(url):
    for attempt in range(1, 4):
        try:
            time.sleep(REQUEST_DELAY)
            r = session.get(url, timeout=25)
            if r.status_code == 404:
                return None
            if r.status_code == 200:
                r.encoding = "utf-8"
                return BeautifulSoup(r.text, "html.parser")
        except requests.RequestException:
            pass
        time.sleep(1.5 * attempt)
    return None


def school_link(href, current_url):
    url = urldefrag(urljoin(current_url, href))[0]
    parsed = urlparse(url)
    if parsed.netloc.lower() not in {"kolejo.com", "www.kolejo.com"}:
        return None
    parts = parsed.path.strip("/").split("/")
    if len(parts) == 3 and parts[0] == "okul":
        return f"{BASE_URL}/okul/{parts[1]}/{parts[2]}"
    return None


def is_fee_card(anchor):
    element = anchor
    for _ in range(4):
        element = element.parent
        if element is None:
            return False
        text = element.get_text(" ", strip=True)
        if len(text) > 450:
            return False
        if "₺" in text:
            return True
    return False


def get_provinces():
    soup = get_page(f"{BASE_URL}/ozel-okullar")
    provinces = set()
    if soup is None:
        return ["istanbul", "ankara", "izmir", "bursa", "antalya", "adana", "kocaeli", "gaziantep", "konya"]
    for anchor in soup.find_all("a", href=True):
        parts = urlparse(urljoin(BASE_URL, anchor["href"])).path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "ozel-okullar":
            provinces.add(parts[1])
    return sorted(provinces) if provinces else ["istanbul", "ankara", "izmir", "bursa", "antalya", "adana"]


def get_school_urls_for_level(province, level):
    found = []
    for page in range(1, MAX_LISTING_PAGES + 1):
        url = f"{BASE_URL}/ozel-okullar/{province}/{level}?ilan=1&sayfa={page}"
        soup = get_page(url)
        if soup is None:
            break

        new_links = []
        for anchor in soup.find_all("a", href=True):
            link = school_link(anchor["href"], url)
            if link and link not in found and link not in new_links and is_fee_card(anchor):
                new_links.append(link)

        if not new_links:
            break
        found.extend(new_links)
    return found


RANGE_END = r"(?:\s*[-–—]\s*₺?\s*(?P<amount2>\d{1,3}(?:\.\d{3})+|\d{5,}))?"
GRADE_PATTERN = re.compile(
    r"(?P<grade>[5-8]\s*\.?\s*[Ss]ınıf|[Hh]azırlık|[9]|1[0-2]\s*\.?\s*[Ss]ınıf|[Oo]rtaokul|[Ll]ise|[Ff]en\s*[Ll]isesi|[Aa]nadolu\s*[Ll]isesi)"
    r"\s*:?\s*₺\s*(?P<amount>\d{1,3}(?:\.\d{3})+|\d{5,})" + RANGE_END,
    re.IGNORECASE,
)

MAIN_FEE_PATTERN = re.compile(
    r"(?P<year>20\d\d\s*[-–—]\s*20\d\d)\s*eğitim\s*ücreti\s*:?\s*"
    r"₺\s*(?P<amount>\d{1,3}(?:\.\d{3})+|\d{5,})" + RANGE_END,
    re.IGNORECASE,
)

YEAR_PATTERN = re.compile(r"(20\d\d)\s*[-–—]\s*(20\d\d)\s*eğitim\s*ücreti", re.IGNORECASE)


def match_price(m):
    low = parse_amount(m.group("amount"))
    high = parse_amount(m.group("amount2")) if m.group("amount2") else None
    if low and high:
        return round((low + high) / 2)
    return low


def parse_school_page(soup):
    for element in soup.select("script, style, nav, footer, header, noscript"):
        element.decompose()

    title = soup.find("h1")
    school_name = clean_text(title.get_text(" ", strip=True)) if title else ""
    text = clean_text(soup.get_text(" ", strip=True))

    name_pos = text.find(school_name) if school_name else -1
    top = text[max(name_pos, 0):max(name_pos, 0) + TOP_REGION_CHARS]

    year_m = YEAR_PATTERN.search(top)
    year = f"{year_m.group(1)}-{year_m.group(2)}" if year_m else None

    grade_fees = []
    start = text.lower().find("sınıf bazında")
    if start != -1:
        section = text[start:start + 2500]
        for m in GRADE_PATTERN.finditer(section):
            amount = match_price(m)
            if amount:
                grade_fees.append((clean_text(m.group("grade")), amount))

    main_fee = None
    main_m = MAIN_FEE_PATTERN.search(top)
    if main_m:
        main_fee = match_price(main_m)
        if year is None:
            year = re.sub(r"\s*[-–—]\s*", "-", main_m.group("year"))

    return school_name, year, grade_fees, main_fee


def save_csv(level: str, records: list[dict]):
    settings = OUTPUTS[level]
    df = pd.DataFrame(records, columns=["product_name", "price"])
    if not df.empty:
        df = df.drop_duplicates(subset=["product_name", "price"])
        df["price"] = pd.to_numeric(df["price"], errors="coerce").astype("Int64")

    df["category_number"] = settings["category_number"]
    df["sub_category_number"] = settings["sub_category_number"]
    df = df[["product_name", "price", "category_number", "sub_category_number"]]

    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().strftime("%Y-%m-%d")
    out_file = out_dir / f"{settings['filename']}_{today}.csv"

    df.to_csv(out_file, index=False, encoding="utf-8-sig")
    print(f"Saved {len(df)} rows to {out_file}")


def main():
    provinces = get_provinces()
    print(f"Provinces to inspect: {len(provinces)}")

    records = {"ortaokul": [], "lise": []}
    page_cache = {}

    for level in ["ortaokul", "lise"]:
        print(f"\n--- Gathering {level.upper()} listings ---")
        school_urls = []
        for prov in provinces:
            urls = get_school_urls_for_level(prov, level)
            for u in urls:
                if u not in school_urls:
                    school_urls.append(u)

        print(f"Total {level} schools with published fees: {len(school_urls)}")

        for index, url in enumerate(school_urls, start=1):
            if url not in page_cache:
                soup = get_page(url)
                page_cache[url] = parse_school_page(soup) if soup else None

            parsed = page_cache[url]
            if not parsed or not parsed[0]:
                continue

            school_name, yr, grade_fees, main_fee = parsed
            if yr and yr != CURRENT_YEAR:
                continue

            if grade_fees:
                for grade_desc, amt in grade_fees:
                    records[level].append({
                        "product_name": f"{school_name} - {grade_desc}",
                        "price": amt,
                    })
            elif main_fee:
                records[level].append({
                    "product_name": school_name,
                    "price": main_fee,
                })

            if index % 50 == 0:
                print(f"  Processed {index}/{len(school_urls)}")

    for level in ["ortaokul", "lise"]:
        save_csv(level, records[level])

    print("\nKolejo secondary scraping complete.")


if __name__ == "__main__":
    main()
