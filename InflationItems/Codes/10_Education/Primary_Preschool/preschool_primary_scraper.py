"""
Kolejo – private preschool (anaokulu) and primary school (ilkokul) fees.

TÜİK items:
    1010101  Preschool fee                 -> preschool_prices.csv
    1010201  Private primary school fee    -> primary_school_prices.csv

How it works:
    1. Reads the province list from /ozel-okullar.
    2. For every province and level, reads the listing pages that only show
       schools with a published fee:  /ozel-okullar/<il>/<level>?ilan=1&sayfa=N
    3. Opens each school page once and reads the "Sınıf bazında yıllık eğitim
       ücreti" table (Ana sınıfı, İlkokul 1..4). If the page has no such table,
       it uses the school's main "eğitim ücreti" figure instead.
    4. Fees from an older academic year are skipped (see CURRENT_YEAR).

Quick test first:  set DEBUG_LIMIT = 5, run, check the output, then set it to None.

    pip install requests beautifulsoup4 lxml pandas
    python preschool_primary_scraper.py
"""

import re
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
CURRENT_YEAR = "2026-2027"      # fees from other years are skipped
REQUEST_DELAY = 1.0             # seconds between requests (be polite)
MAX_LISTING_PAGES = 100         # safety limit per province/level
TOP_REGION_CHARS = 700          # how far below the school name its own fee is searched
DEBUG_LIMIT = None              # e.g. 5 -> only 5 schools per level, for testing

# CSVs go to Datas/10_Education/<folder>/ (the script finds the Datas folder itself)
OUTPUTS = {
    "anaokulu": {
        "folder": "Preschool_Education",
        "filename": "preschool_prices.csv",
        "category_number": 10,
        "sub_category_number": 1010101,
    },
    "ilkokul": {
        "folder": "Primary_Education",
        "filename": "primary_school_prices.csv",
        "category_number": 10,
        "sub_category_number": 1010201,
    },
}


def find_education_dir():
    """Walk up from this script until a folder containing 'Datas' is found."""
    here = Path(__file__).resolve().parent
    for folder in [here, *here.parents]:
        if (folder / "Datas").is_dir():
            return folder / "Datas" / "10_Education"
    print("WARNING: 'Datas' folder not found above this script; saving next to it.")
    return here

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

session = requests.Session()
session.headers.update(HEADERS)


# ============================================================
# HELPERS
# ============================================================

def clean_text(value):
    """Normalize whitespace in extracted text."""
    return re.sub(r"\s+", " ", str(value).replace("\xa0", " ")).strip()


def parse_amount(raw):
    """'425.288' -> 425288 ; '1.770.000' -> 1770000. Returns None if too small."""
    raw = raw.strip().split(",")[0].replace(".", "")
    if not raw.isdigit():
        return None
    amount = int(raw)
    return amount if amount >= 10000 else None


def get_page(url):
    """Download a page and return BeautifulSoup (None on failure)."""
    try:
        response = session.get(url, timeout=30)
        time.sleep(REQUEST_DELAY)
        if response.status_code == 404:
            return None
        response.raise_for_status()
        response.encoding = "utf-8"
        return BeautifulSoup(response.text, "lxml")
    except requests.RequestException as error:
        print(f"Download failed: {url} ({error})")
        return None


def school_link(href, current_url):
    """Return a clean school URL (/okul/<il>/<slug>) or None."""
    url = urldefrag(urljoin(current_url, href))[0]
    parsed = urlparse(url)
    if parsed.netloc.lower() not in {"kolejo.com", "www.kolejo.com"}:
        return None
    parts = parsed.path.strip("/").split("/")
    if len(parts) == 3 and parts[0] == "okul":
        return f"{BASE_URL}/okul/{parts[1]}/{parts[2]}"
    return None


# ============================================================
# STEP 1 – PROVINCES
# ============================================================

def get_provinces():
    """Find province slugs from links like /ozel-okullar/<il>."""
    soup = get_page(f"{BASE_URL}/ozel-okullar")
    provinces = set()
    if soup is None:
        return []
    for anchor in soup.find_all("a", href=True):
        path = urlparse(urljoin(BASE_URL, anchor["href"])).path.strip("/")
        parts = path.split("/")
        if len(parts) == 2 and parts[0] == "ozel-okullar":
            provinces.add(parts[1])
    return sorted(provinces)


# ============================================================
# STEP 2 – SCHOOL LINKS FROM LISTING PAGES (WITH PAGINATION)
# ============================================================

def is_fee_card(anchor):
    """
    True if the link sits inside a small school card that shows a ₺ fee.
    Links inside long text paragraphs (e.g. "... hakkında" sections that
    mention schools WITHOUT a published fee) are ignored.
    """
    element = anchor
    for _ in range(4):
        element = element.parent
        if element is None:
            return False
        text = element.get_text(" ", strip=True)
        if len(text) > 400:          # too big to be one card
            return False
        if "₺" in text:
            return True
    return False


def get_school_urls(province, level):
    """All schools with a published fee for one province and level."""
    found = []
    for page in range(1, MAX_LISTING_PAGES + 1):
        url = f"{BASE_URL}/ozel-okullar/{province}/{level}?ilan=1&sayfa={page}"
        soup = get_page(url)
        if soup is None:
            break

        new_links = []
        for anchor in soup.find_all("a", href=True):
            link = school_link(anchor["href"], url)
            if (link and link not in found and link not in new_links
                    and is_fee_card(anchor)):
                new_links.append(link)

        if not new_links:          # empty page -> no more pages
            break
        found.extend(new_links)
    return found


# ============================================================
# STEP 3 – FEES FROM A SCHOOL PAGE
# ============================================================

# A price range like "₺450.000 – ₺700.000" -> optional second amount
RANGE_END = r"(?:\s*[-–—]\s*₺?\s*(?P<amount2>\d{1,3}(?:\.\d{3})+|\d{5,}))?"

# "Ana sınıfı ₺425.288", "Anasınıfı: ₺425.288", "İlkokul 1 ₺550.000"
GRADE_PATTERN = re.compile(
    r"(?P<grade>[Aa]na\s*[Ss]ınıfı|[Kk]reş|[İi]lkokul\s*[1-4])"
    r"\s*:?\s*₺\s*(?P<amount>\d{1,3}(?:\.\d{3})+|\d{5,})" + RANGE_END
)

# "2026-2027 eğitim ücreti ₺638.000"
MAIN_FEE_PATTERN = re.compile(
    r"(?P<year>20\d\d\s*[-–—]\s*20\d\d)\s*eğitim\s*ücreti\s*:?\s*"
    r"₺\s*(?P<amount>\d{1,3}(?:\.\d{3})+|\d{5,})" + RANGE_END,
    re.IGNORECASE,
)


def match_price(match):
    """Single price -> that price; price range -> the average of the two ends."""
    low = parse_amount(match.group("amount"))
    high = parse_amount(match.group("amount2")) if match.group("amount2") else None
    if low and high:
        return round((low + high) / 2)
    return low

YEAR_PATTERN = re.compile(r"(20\d\d)\s*[-–—]\s*(20\d\d)\s*eğitim\s*ücreti", re.IGNORECASE)


def grade_level(grade):
    """Map a grade label to 'anaokulu' or 'ilkokul'."""
    g = grade.replace("İ", "i").lower()
    if g.startswith("ilkokul"):
        return "ilkokul"
    return "anaokulu"      # Ana sınıfı / Kreş


def nice_grade(grade):
    g = clean_text(grade)
    if re.match(r"[Aa]na\s*[Ss]ınıfı", g):
        return "Ana sınıfı"
    if re.match(r"[Kk]reş", g):
        return "Kreş"
    number = re.search(r"[1-4]", g).group()
    return f"İlkokul {number}"


def parse_school_page(soup):
    """
    Returns (school_name, year, grade_fees, main_fee)
      grade_fees: list of (grade_label, level, amount) from the per-grade table
      main_fee:   amount from '<year> eğitim ücreti ₺X' or None
    """
    for element in soup.select("script, style, nav, footer, header, noscript"):
        element.decompose()

    title = soup.find("h1")
    school_name = clean_text(title.get_text(" ", strip=True)) if title else ""
    text = clean_text(soup.get_text(" ", strip=True))

    # The school's OWN fee is shown right under its name. Lower down the page
    # other schools' fees appear (comparisons), so the main fee and the year
    # are only searched in this top part.
    name_pos = text.find(school_name) if school_name else -1
    top = text[max(name_pos, 0):max(name_pos, 0) + TOP_REGION_CHARS]

    year_match = YEAR_PATTERN.search(top)
    year = f"{year_match.group(1)}-{year_match.group(2)}" if year_match else None

    # Per-grade table: only look inside the "Sınıf bazında" section,
    # so fees of other schools mentioned on the page are not picked up.
    grade_fees = []
    start = text.lower().find("sınıf bazında")
    if start != -1:
        section = text[start:start + 2000]
        for match in GRADE_PATTERN.finditer(section):
            amount = match_price(match)
            if amount:
                grade = nice_grade(match.group("grade"))
                grade_fees.append((grade, grade_level(grade), amount))

    main_fee = None
    main_match = MAIN_FEE_PATTERN.search(top)
    if main_match:
        main_fee = match_price(main_match)
        if year is None:
            year = re.sub(r"\s*[-–—]\s*", "-", main_match.group("year"))

    return school_name, year, grade_fees, main_fee


def rows_for_level(school_name, grade_fees, main_fee, level):
    """Build CSV rows for one level from a parsed school page."""
    rows = []
    for grade, grade_lvl, amount in grade_fees:
        if grade_lvl == level:
            rows.append({"product_name": f"{school_name} - {grade}", "price": amount})
    if not rows and main_fee:
        # No per-grade table: the school's main fee belongs to the level
        # of the listing where we found it.
        rows.append({"product_name": school_name, "price": main_fee})
    return rows


# ============================================================
# STEP 4 – SAVE
# ============================================================

def make_names_unique(records):
    """Different schools with the same name get their province (then URL slug) added."""
    urls_by_name = {}
    for r in records:
        urls_by_name.setdefault(r["product_name"], set()).add(r["url"])
    for r in records:
        if len(urls_by_name[r["product_name"]]) > 1:
            province = urlparse(r["url"]).path.strip("/").split("/")[1]
            r["product_name"] = f"{r['product_name']} [{province}]"
    urls_by_name = {}
    for r in records:
        urls_by_name.setdefault(r["product_name"], set()).add(r["url"])
    for r in records:
        if len(urls_by_name[r["product_name"]]) > 1:
            slug = urlparse(r["url"]).path.strip("/").split("/")[2]
            r["product_name"] = f"{r['product_name']} ({slug})"
    return records


def save_csv(level, records):
    settings = OUTPUTS[level]
    records = make_names_unique(records)
    df = pd.DataFrame(records, columns=["product_name", "price"])
    if not df.empty:
        df = df.drop_duplicates(subset=["product_name", "price"])
        df["price"] = pd.to_numeric(df["price"], errors="coerce").astype("Int64")
    df["category_number"] = settings["category_number"]
    df["sub_category_number"] = settings["sub_category_number"]
    df = df[["product_name", "price", "category_number", "sub_category_number"]]

    out_dir = find_education_dir() / settings["folder"]
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = settings["filename"].removesuffix(".csv")
    path = out_dir / f"{stem}_{date.today():%d-%m-%Y}.csv"     # e.g. preschool_prices_19-10-2026.csv
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"Saved {len(df)} rows to {path}")


# ============================================================
# MAIN
# ============================================================

def main():
    provinces = get_provinces()
    print(f"Provinces found: {len(provinces)}")
    if not provinces:
        print("No provinces found - the /ozel-okullar page layout may have changed.")
        return

    page_cache = {}                       # school URL -> parsed page
    records = {level: [] for level in OUTPUTS}
    skipped_old_year = {level: 0 for level in OUTPUTS}
    no_fee = {level: 0 for level in OUTPUTS}

    for level in OUTPUTS:
        print(f"\n=== {level} ===")
        school_urls = []
        for province in provinces:
            urls = get_school_urls(province, level)
            if urls:
                print(f"  {province}: {len(urls)} schools with fees")
            school_urls.extend(u for u in urls if u not in school_urls)
            if DEBUG_LIMIT and len(school_urls) >= DEBUG_LIMIT:
                school_urls = school_urls[:DEBUG_LIMIT]
                break

        print(f"Schools to open: {len(school_urls)}")
        for index, url in enumerate(school_urls, start=1):
            if url not in page_cache:
                soup = get_page(url)
                page_cache[url] = parse_school_page(soup) if soup else None
            parsed = page_cache[url]
            if not parsed or not parsed[0]:
                no_fee[level] += 1
                continue

            school_name, year, grade_fees, main_fee = parsed
            if year and year != CURRENT_YEAR:
                skipped_old_year[level] += 1
                continue

            rows = rows_for_level(school_name, grade_fees, main_fee, level)
            if not rows:
                no_fee[level] += 1
            for row in rows:
                row["url"] = url
            records[level].extend(rows)

            if DEBUG_LIMIT:
                print(f"  {school_name} | {year} | {rows}")
            elif index % 50 == 0:
                print(f"  processed {index}/{len(school_urls)}")

    print()
    for level in OUTPUTS:
        save_csv(level, records[level])
        print(f"  {level}: skipped {skipped_old_year[level]} schools with an older-year fee, "
              f"{no_fee[level]} with no readable fee")


if __name__ == "__main__":
    main()
