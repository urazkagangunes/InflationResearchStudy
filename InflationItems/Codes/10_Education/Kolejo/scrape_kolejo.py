
import re
import time
from collections import deque
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag

import requests
import pandas as pd
from bs4 import BeautifulSoup


# ============================================================
# CONFIGURATION
# ============================================================

BASE_URL = "https://kolejo.com"

START_URLS = [
    f"{BASE_URL}/ozel-okullar",
    f"{BASE_URL}/ozel-okullar/istanbul/ortaokul",
    f"{BASE_URL}/ozel-okullar/istanbul/lise",
]

MAX_PAGES = 20000
REQUEST_DELAY = 0.5

OUTPUTS = {
    "ortaokul": {
        "filename": "middle_school_prices.csv",
        "category_number": 10,
        "sub_category_number": 1020001,
    },
    "lise": {
        "filename": "high_school_prices.csv",
        "category_number": 10,
        "sub_category_number": 1020002,
    },
}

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
# TEXT AND URL HELPERS
# ============================================================

def clean_text(value):
    """Normalize whitespace in extracted text."""
    return re.sub(
        r"\s+",
        " ",
        str(value).replace("\xa0", " ")
    ).strip()


def normalize_url(url):
    """Keep only Kolejo URLs and remove fragments."""
    url = urldefrag(url)[0]
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return None

    if parsed.netloc.lower() not in {
        "kolejo.com",
        "www.kolejo.com",
    }:
        return None

    path = parsed.path.rstrip("/") or "/"

    # Ignore query parameters to avoid crawling duplicate URLs.
    return f"https://kolejo.com{path}"


def page_type(url):
    """
    Recognize directory pages and individual school pages.
    Actual URL patterns may need adjustment if Kolejo changes.
    """
    path = urlparse(url).path.lower().strip("/")
    parts = path.split("/")

    if parts[0] == "ozel-okullar":
        return "listing"

    # Only accept individual school pages under /okul/.
    if parts[0] == "okul" and len(parts) >= 2:
        return "school"

    return None


# ============================================================
# DOWNLOAD PAGES
# ============================================================

def get_page(url):
    """Download a page and return BeautifulSoup."""
    try:
        response = session.get(url, timeout=30)

        if response.status_code == 404:
            print(f"Page not found: {url}")
            return None

        response.raise_for_status()
        response.encoding = response.apparent_encoding

        time.sleep(REQUEST_DELAY)

        return BeautifulSoup(response.text, "lxml")

    except requests.RequestException as error:
        print(f"Download failed: {url}")
        print(f"Reason: {error}")
        return None


# ============================================================
# DISCOVER DIRECTORY AND SCHOOL LINKS
# ============================================================

def discover_links(soup, current_url):
    """Find directory links and individual school links."""
    listing_links = set()
    school_links = set()

    for anchor in soup.find_all("a", href=True):
        link = normalize_url(
            urljoin(current_url, anchor["href"])
        )

        if not link:
            continue

        kind = page_type(link)

        if kind == "listing":
            listing_links.add(link)

        elif kind == "school":
            school_links.add(link)

    return listing_links, school_links


# ============================================================
# IDENTIFY SCHOOL LEVEL
# ============================================================

def classify_level(text, url):
    """Identify middle-school or high-school pages."""
    path = urlparse(url).path.lower()
    text = text.lower()

    # Explicit URL segments take priority.
    segments = path.strip("/").split("/")

    if "ortaokul" in segments:
        return "ortaokul"

    if "lise" in segments:
        return "lise"

    if re.search(r"\bortaokul\b", text):
        return "ortaokul"

    if re.search(r"\blise\b", text):
        return "lise"

    return None


# ============================================================
# EXTRACT PRICES
# ============================================================

AMOUNT_PATTERN = re.compile(
    r"(?:₺\s*)?"
    r"(\d{1,3}(?:\.\d{3})+(?:,\d{1,2})?"
    r"|\d+(?:,\d{1,2})?)"
    r"\s*(?:TL|₺)?",
    re.IGNORECASE,
)


def parse_amount(raw):
    """Convert Turkish-formatted amounts to whole lira."""
    raw = raw.strip()

    if "," in raw:
        integer_part, decimal_part = raw.rsplit(",", 1)

        # Keep whole-lira prices only.
        if int(decimal_part) != 0:
            return None

        raw = integer_part

    raw = raw.replace(".", "")

    if not raw.isdigit():
        return None

    amount = int(raw)

    # Ignore small numbers such as grade numbers.
    if amount < 10000:
        return None

    return amount


def extract_tuition(text):
    """
    Look for prices near explicit tuition labels.
    Returns (single_price, price_range).
    """
    labels = [
        r"2026\s*[-–—]\s*2027\s*eğitim\s*ücreti",
        r"2026\s*[-–—]\s*2027\s*eğitim\s*ücretleri",
        r"yıllık\s*eğitim\s*ücreti",
        r"eğitim\s*ücreti",
        r"öğrenim\s*ücreti",
    ]

    for label_pattern in labels:
        match = re.search(
            label_pattern,
            text,
            re.IGNORECASE,
        )

        if not match:
            continue

        section = text[
            match.end():match.end() + 250
        ]

        # Avoid collecting unrelated charges after the tuition text.
        section = re.split(
            r"yemek|servis|kıyafet|kırtasiye|konaklama",
            section,
            maxsplit=1,
            flags=re.IGNORECASE,
        )[0]

        amounts = []

        for raw in AMOUNT_PATTERN.findall(section):
            amount = parse_amount(raw)

            if amount is not None:
                amounts.append(amount)

        amounts = sorted(set(amounts))

        if len(amounts) == 1:
            return amounts[0], None

        if len(amounts) >= 2:
            return None, (amounts[0], amounts[-1])

    return None, None


# ============================================================
# EXTRACT A SCHOOL RECORD
# ============================================================

def extract_school_record(url):
    """Extract school name, level, and tuition from a school page."""
    soup = get_page(url)

    if soup is None:
        return None

    for element in soup.select(
        "script, style, nav, footer, header, noscript"
    ):
        element.decompose()

    title = soup.find("h1")

    if title is None:
        print(f"No school title found: {url}")
        return None

    school_name = clean_text(
        title.get_text(" ", strip=True)
    )

    if not school_name:
        return None

    page_text = clean_text(
        soup.get_text(" ", strip=True)
    )

    level = classify_level(page_text, url)

    if level not in OUTPUTS:
        return None

    single_price, price_range = extract_tuition(page_text)

    if single_price is not None:
        product_name = school_name
        price = single_price

    elif price_range is not None:
        low, high = price_range

        product_name = (
            f"{school_name} ({low}-{high} TL)"
        )

        # Do not assign a single price to a range.
        price = None

    else:
        # Exclude undisclosed or unrecognized tuition fees.
        return None

    return {
        "product_name": product_name,
        "price": price,
        "level": level,
    }


# ============================================================
# CRAWL ALL DISCOVERABLE DIRECTORY PAGES
# ============================================================

def crawl_directories():
    """Discover listing pages and school links."""
    queue = deque()
    visited = set()
    school_urls = set()

    for url in START_URLS:
        normalized = normalize_url(url)

        if normalized:
            queue.append(normalized)

    print("Starting directory crawl...")

    while queue and len(visited) < MAX_PAGES:
        url = queue.popleft()

        if url in visited:
            continue

        visited.add(url)

        if page_type(url) != "listing":
            continue

        soup = get_page(url)

        if soup is None:
            continue

        listing_links, found_school_links = discover_links(
            soup,
            url,
        )

        school_urls.update(found_school_links)

        for link in listing_links:
            if link not in visited:
                queue.append(link)

        if len(visited) % 100 == 0:
            print(
                f"Directories visited: {len(visited)} | "
                f"School pages found: {len(school_urls)}"
            )

    print(f"Directory pages visited: {len(visited)}")
    print(f"Unique school URLs found: {len(school_urls)}")

    if queue:
        print(
            "WARNING: MAX_PAGES reached or crawl incomplete. "
            f"Unvisited directory links remaining: {len(queue)}"
        )

    return sorted(school_urls)


# ============================================================
# SAVE THE TWO CSV FILES
# ============================================================

def find_output_dir() -> Path:
    here = Path(__file__).resolve().parent
    for folder in [here, *here.parents]:
        if (folder / "InflationItems" / "Datas").is_dir():
            return folder / "InflationItems" / "Datas" / "10_Education" / "Kolejo"
        elif (folder / "Datas").is_dir():
            return folder / "Datas" / "10_Education" / "Kolejo"
    return here


def save_csv(level, records):
    """Save a CSV with exactly four columns into the standard repository directory."""
    settings = OUTPUTS[level]

    df = pd.DataFrame(
        records,
        columns=["product_name", "price"],
    )

    if not df.empty:
        df = df.drop_duplicates(
            subset=["product_name", "price"]
        )

    # Add the requested category identifiers.
    df["category_number"] = settings["category_number"]
    df["sub_category_number"] = settings[
        "sub_category_number"
    ]

    # Preserve exact column order.
    df = df[
        [
            "product_name",
            "price",
            "category_number",
            "sub_category_number",
        ]
    ]

    if not df.empty:
        df["price"] = pd.to_numeric(
            df["price"],
            errors="coerce",
        ).astype("Int64")

    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().strftime("%Y-%m-%d")
    out_file = out_dir / f"kolejo_{level}_{today}.csv"

    df.to_csv(
        out_file,
        index=False,
        encoding="utf-8-sig",
    )

    print(
        f"Saved {len(df)} rows to {out_file}"
    )


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    school_urls = crawl_directories()

    records = {
        "ortaokul": [],
        "lise": [],
    }

    print("\nExtracting school prices...")

    for index, url in enumerate(school_urls, start=1):
        record = extract_school_record(url)

        if record:
            level = record.pop("level")
            records[level].append(record)

        if index % 50 == 0:
            print(
                f"School pages processed: "
                f"{index}/{len(school_urls)}"
            )

    for level in OUTPUTS:
        save_csv(level, records[level])

    print("\nScraping finished.")
    print("Output files:")
    print(" - middle_school_prices.csv")
    print(" - high_school_prices.csv")


if __name__ == "__main__":
    main()