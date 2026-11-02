import csv
import re
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup


URL = "https://www.enuygunsigorta.com/zorunlu-trafik-sigortasi/trafik-sigortasi-tavan-fiyatlari/"

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1214101"
PROVIDER = "EnuygunSigorta"

# Fixed representative profile set:
# 3 cities (Istanbul, Ankara, Izmir) x Automobile x 3 steps (4th, 8th, 1st) = 9 profiles
TARGET_CITIES = [
    ("İstanbul", "Istanbul"),
    ("Ankara", "Ankara"),
    ("İzmir", "Izmir"),
]
TARGET_STEPS = [
    ("4. basamak", "4. Basamak"),
    ("8. basamak", "8. Basamak"),
    ("1. basamak", "1. Basamak"),
]
EXPECTED_ROW_COUNT = len(TARGET_CITIES) * len(TARGET_STEPS)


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


MONTH_RE = re.compile(
    r"\b(Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık)\s+20\d\d\b",
    re.IGNORECASE,
)


def extract_update_date(soup, table):
    """Return the tariff month of the table (e.g., Ekim 2026).

    The ceiling changes every month (SEDDK circulars) and the page is updated
    some days after the 1st, so the month is read from the headings above the
    table; the page text is used only when it names a single month.
    """
    for heading in table.find_all_previous(["h1", "h2", "h3", "h4", "caption"], limit=6):
        match = MONTH_RE.search(clean_text(heading.get_text(" ", strip=True)))
        if match:
            return match.group(0)
    months = {m.group(0) for m in MONTH_RE.finditer(clean_text(soup.get_text(" ", strip=True)))}
    return months.pop() if len(months) == 1 else ""


def find_ceiling_table(soup):
    """Find the compulsory traffic insurance ceiling price table by its header."""
    for table in soup.find_all("table"):
        rows = table.find_all("tr")
        if not rows:
            continue
        header_cells = [
            clean_text(cell.get_text(" ", strip=True))
            for cell in rows[0].find_all(["th", "td"])
        ]
        if (
            len(header_cells) >= 4
            and "basama" in header_cells[0].lower()
            and any("stanbul" in col for col in header_cells)
        ):
            return table, header_cells
    raise RuntimeError("Compulsory traffic insurance ceiling price table not found.")


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

    response = requests.get(
        URL,
        headers={"User-Agent": USER_AGENT},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    table, header_cells = find_ceiling_table(soup)
    source_update_date = extract_update_date(soup, table)
    if not source_update_date:
        raise RuntimeError("Tariff month of the ceiling price table not found.")

    # Map city column indices from table header.
    city_col_index = {}
    for tr_city, ascii_city in TARGET_CITIES:
        col_idx = next(
            (
                i for i, col in enumerate(header_cells)
                if tr_city.lower() in col.lower()
            ),
            None,
        )
        if col_idx is None:
            raise RuntimeError(f"City column not found in table header: {tr_city}")
        city_col_index[ascii_city] = col_idx

    # Parse all step rows into a dictionary keyed by normalized step label.
    step_rows = {}
    for row in table.find_all("tr")[1:]:
        cells = [
            clean_text(cell.get_text(" ", strip=True))
            for cell in row.find_all(["th", "td"])
        ]
        if len(cells) < 4:
            continue
        step_rows[cells[0].lower()] = cells

    results = []
    for raw_step, step_label in TARGET_STEPS:
        row_cells = step_rows.get(raw_step.lower())
        if row_cells is None:
            raise RuntimeError(f"Tariff step row not found in table: {raw_step}")

        for _, ascii_city in TARGET_CITIES:
            col_idx = city_col_index[ascii_city]
            fee = parse_tl(row_cells[col_idx])
            if fee is None or fee <= 0:
                raise RuntimeError(
                    f"Invalid price for {ascii_city} {step_label}: {row_cells[col_idx]!r}"
                )

            results.append({
                "product_name": (
                    f"Zorunlu Trafik Sigortasi {ascii_city} Otomobil "
                    f"{step_label} Yillik Azami Prim"
                ),
                "price": f"{fee:.2f}",
                "category_number": CATEGORY_NUMBER,
                "sub_category_number": SUB_CATEGORY_NUMBER,
                "provider": PROVIDER,
                "city": ascii_city,
                "vehicle_type": "Otomobil",
                "tariff_step": step_label,
                "source_url": URL,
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
        / "MotorVehicleInsurance"
        / "EnuygunSigorta"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"enuygunsigorta_motor_vehicle_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} motor vehicle insurance profiles.")
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in enuygunsigorta_scraper: {exc}", file=sys.stderr)
        sys.exit(1)
