import csv
import re
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup


URL = (
    "https://www.turkiyefinans.com.tr/tr-tr/bireysel/sigortacilik-hizmetleri/"
    "Sayfalar/esyam-guvende-sigortasi.aspx"
)

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1213001"
PROVIDER = "TurkiyeFinans"

TARGET_PACKAGES = [
    ("Temel Paket", "Temel Paket"),
    ("Gelişmiş Paket", "Gelismis Paket"),
    ("Premium Paket", "Premium Paket"),
]
EXPECTED_ROW_COUNT = len(TARGET_PACKAGES)


def clean_text(text):
    """Remove zero-width spaces and normalize whitespace."""
    if not text:
        return ""
    text = re.sub(r"[\u200b\u200c\u200d\ufeff\xa0]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_tl(value):
    """Convert Turkish lira text into an accurate Decimal amount."""
    value = clean_text(value)
    match = re.search(r"([0-9][0-9.,]*)\s*(?:TL|₺)", value, re.IGNORECASE)
    if not match:
        return None
    number = match.group(1).replace(".", "").replace(",", ".")
    return Decimal(number)


def find_package_table(soup):
    """Find the Eşyam Güvende package comparison table."""
    for table in soup.find_all("table"):
        rows = [
            [
                clean_text(cell.get_text(" ", strip=True))
                for cell in tr.find_all(["th", "td"])
            ]
            for tr in table.find_all("tr")
        ]
        if not rows:
            continue
        header = rows[0]
        if any("Temel Paket" in c for c in header) and any(
            "Brüt Prim" in r[0] for r in rows if r
        ):
            return rows
    raise RuntimeError("Eşyam Güvende package table not found on Türkiye Finans page.")


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

    response = requests.get(
        URL,
        headers={"User-Agent": USER_AGENT},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = find_package_table(soup)
    header = rows[0]

    fire_row = next(
        (r for r in rows if r and "yangın" in r[0].lower()),
        None,
    )
    premium_row = next(
        (r for r in rows if r and "yıllık brüt prim" in r[0].lower()),
        None,
    )

    if fire_row is None or premium_row is None:
        raise RuntimeError("Required fire coverage or annual premium row not found.")

    results = []
    for tr_pkg, ascii_pkg in TARGET_PACKAGES:
        col_idx = next(
            (i for i, h in enumerate(header) if tr_pkg.lower() in h.lower()),
            None,
        )
        if col_idx is None:
            raise RuntimeError(f"Package column not found: {tr_pkg}")

        fee = parse_tl(premium_row[col_idx])
        fire_limit = parse_tl(fire_row[col_idx])

        if fee is None or fee <= 0 or fire_limit is None:
            raise RuntimeError(
                f"Invalid price or limit for {tr_pkg}: "
                f"price={premium_row[col_idx]!r}, limit={fire_row[col_idx]!r}"
            )

        results.append({
            "product_name": (
                f"Turkiye Finans Esyam Guvende Konut Esya Sigortasi "
                f"{ascii_pkg} Yillik Prim"
            ),
            "price": f"{fee:.2f}",
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
            "provider": PROVIDER,
            "package_name": ascii_pkg,
            "fire_coverage_limit_tl": f"{fire_limit:.2f}",
            "source_url": URL,
            "source_update_date": "",
            "collection_date": collection_date,
        })

    if len(results) != EXPECTED_ROW_COUNT:
        raise RuntimeError(
            f"Expected {EXPECTED_ROW_COUNT} rows, but extracted {len(results)}."
        )

    project_root = next(
        parent for parent in Path(__file__).resolve().parents
        if parent.name == "InflationItems"
    )

    output_dir = (
        project_root
        / "Datas"
        / "12_Insurance"
        / "HomeInsurance"
        / "TurkiyeFinans"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"turkiyefinans_home_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} Türkiye Finans home insurance profiles.")
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in turkiyefinans_scraper (HomeInsurance): {exc}", file=sys.stderr)
        sys.exit(1)
