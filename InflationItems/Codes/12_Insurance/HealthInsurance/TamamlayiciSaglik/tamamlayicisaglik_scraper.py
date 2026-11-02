import csv
import re
import sys
import time
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup


SOURCES = [
    {
        "insurer_label": "Is Bankasi Anadolu Sigorta",
        "url": "https://www.tamamlayicisaglik.com/blog/sigorta/is-bankasi-saglik-sigortasi",
    },
    {
        "insurer_label": "Yapi Kredi Allianz",
        "url": "https://www.tamamlayicisaglik.com/blog/sigorta/yapi-kredi-tamamlayici-saglik-sigortasi",
    },
]

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1212098"
PROVIDER = "TamamlayiciSaglik"

TARGET_AGES = [
    ("25 yaş", "25"),
    ("35 yaş", "35"),
    ("45 yaş", "45"),
]

COVERAGE_COLUMNS = [
    (1, "Sadece Yatarak"),
    (2, "Yatarak ve Ayakta"),
]

EXPECTED_ROW_COUNT = len(SOURCES) * len(TARGET_AGES) * len(COVERAGE_COLUMNS)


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


def extract_update_date(soup):
    """Extract the explicit table date (e.g., 08.09.2026) from the page."""
    text = clean_text(soup.get_text(" ", strip=True))
    match = re.search(r"\b\d{2}\.\d{2}\.\d{4}\b", text)
    return match.group(0) if match else ""


def find_age_table(soup):
    """Find the TSS sample age-premium table on the page."""
    for table in soup.find_all("table"):
        rows = [
            [
                clean_text(cell.get_text(" ", strip=True))
                for cell in tr.find_all(["th", "td"])
            ]
            for tr in table.find_all("tr")
        ]
        if not rows or len(rows[0]) < 3:
            continue
        header_first = rows[0][0].lower()
        if "yaş" in header_first or "yas" in header_first:
            return rows
    raise RuntimeError("TSS age premium table not found on page.")


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()
    results = []

    for idx, source in enumerate(SOURCES):
        if idx > 0:
            time.sleep(1.2)

        url = source["url"]
        insurer_label = source["insurer_label"]

        response = requests.get(
            url,
            headers={"User-Agent": USER_AGENT},
            timeout=30,
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        source_update_date = extract_update_date(soup)
        rows = find_age_table(soup)

        age_map = {r[0].lower(): r for r in rows[1:] if len(r) >= 3}

        for raw_age, age_num in TARGET_AGES:
            row_cells = age_map.get(raw_age.lower())
            if row_cells is None:
                raise RuntimeError(
                    f"Age row {raw_age!r} not found for {insurer_label}."
                )

            for col_idx, cov_label in COVERAGE_COLUMNS:
                fee = parse_tl(row_cells[col_idx])
                if fee is None or fee <= 0:
                    raise RuntimeError(
                        f"Invalid price for {insurer_label} age {age_num} "
                        f"{cov_label}: {row_cells[col_idx]!r}"
                    )

                results.append({
                    "product_name": (
                        f"{insurer_label} TSS {age_num} Yas "
                        f"{cov_label} Yillik Prim"
                    ),
                    "price": f"{fee:.2f}",
                    "category_number": CATEGORY_NUMBER,
                    "sub_category_number": SUB_CATEGORY_NUMBER,
                    "provider": PROVIDER,
                    "insurer": insurer_label,
                    "age": age_num,
                    "coverage_type": cov_label,
                    "source_url": url,
                    "source_update_date": source_update_date,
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
        / "HealthInsurance"
        / "TamamlayiciSaglik"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"tamamlayicisaglik_health_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(
        f"Successfully extracted {len(results)} TamamlayiciSaglik "
        "health insurance profiles."
    )
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in tamamlayicisaglik_scraper: {exc}", file=sys.stderr)
        sys.exit(1)
