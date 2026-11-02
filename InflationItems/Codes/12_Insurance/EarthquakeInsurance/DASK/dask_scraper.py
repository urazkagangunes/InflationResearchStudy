import csv
import re
import sys
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup


URL = "https://www.dask.gov.tr/tr/tarife-ve-primler"

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1213002"
PROVIDER = "DASK"
AREA_M2 = Decimal("100")

# Fixed profile set: every tariff cell, 7 risk groups x 2 building styles x 100 m2
# = 14 profiles. The risk group of an address is set per neighbourhood and the
# official lookup (police-prim-ve-bedeli-hesaplama) is behind reCAPTCHA, so the
# profiles name the risk group instead of a city or district.
RISK_GROUPS = range(1, 8)

BUILDING_STYLES = [
    {"key": "betonarme", "label": "Betonarme"},
    {"key": "diger", "label": "Diger Yapi"},
]

EXPECTED_ROW_COUNT = len(RISK_GROUPS) * len(BUILDING_STYLES)


def clean_text(text):
    """Remove zero-width spaces and normalize whitespace."""
    if not text:
        return ""
    text = re.sub(r"[\u200b\u200c\u200d\ufeff\xa0]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_turkish_decimal(value):
    """Convert Turkish number formatting (e.g. '12.288' or '2,51') into Decimal."""
    value = clean_text(value)
    match = re.search(r"[0-9][0-9.,]*", value)
    if not match:
        return None
    number = match.group(0).replace(".", "").replace(",", ".")
    return Decimal(number)


def extract_tariff_rates(soup):
    """Extract permille (‰) tariff rates for risk groups 1..7 by building style."""
    rates = {"betonarme": {}, "diger": {}}

    for table in soup.find_all("table"):
        for row in table.find_all("tr"):
            cells = [
                clean_text(cell.get_text(" ", strip=True))
                for cell in row.find_all(["th", "td"])
            ]
            if len(cells) < 8:
                continue

            row_title = cells[0].lower()
            if "birim" in row_title or "100" in row_title:
                continue

            target_key = None
            if "betonarme" in row_title:
                target_key = "betonarme"
            elif "diğer" in row_title or "diger" in row_title:
                target_key = "diger"

            if target_key:
                for group_idx in range(1, 8):
                    rate = parse_turkish_decimal(cells[group_idx])
                    if rate is not None:
                        rates[target_key][group_idx] = rate

    if len(rates["betonarme"]) != 7 or len(rates["diger"]) != 7:
        raise RuntimeError(
            "Failed to extract all 7 risk group tariff rates from DASK page."
        )

    return rates


def extract_latest_unit_costs(soup):
    """Find the most recent monthly PPI-indexed m2 unit costs (TL) on the DASK page."""
    records = []

    for table in soup.find_all("table"):
        rows = [
            [
                clean_text(cell.get_text(" ", strip=True))
                for cell in tr.find_all(["th", "td"])
            ]
            for tr in table.find_all("tr")
        ]
        if len(rows) < 4:
            continue

        date_row = None
        betonarme_row = None
        diger_row = None

        for row in rows:
            if not row:
                continue
            first_cell = row[0].lower()
            if any(re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", c) for c in row):
                date_row = row
            elif "betonarme birim" in first_cell:
                betonarme_row = row
            elif "diğer birim" in first_cell or "diger birim" in first_cell:
                diger_row = row

        if date_row and betonarme_row and diger_row:
            col_count = min(len(date_row), len(betonarme_row), len(diger_row))
            for col_idx in range(1, col_count):
                date_str = date_row[col_idx]
                if not re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", date_str):
                    continue
                dt = datetime.strptime(date_str, "%d.%m.%Y").date()
                b_cost = parse_turkish_decimal(betonarme_row[col_idx])
                d_cost = parse_turkish_decimal(diger_row[col_idx])
                if b_cost and d_cost:
                    records.append((dt, date_str, b_cost, d_cost))

    if not records:
        raise RuntimeError("Failed to extract monthly unit m2 costs from DASK page.")

    records.sort(key=lambda item: item[0])
    _, latest_date_str, betonarme_cost, diger_cost = records[-1]
    return latest_date_str, {"betonarme": betonarme_cost, "diger": diger_cost}


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

    response = requests.get(
        URL,
        headers={"User-Agent": USER_AGENT},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    tariff_rates = extract_tariff_rates(soup)
    source_update_date, unit_costs = extract_latest_unit_costs(soup)

    results = []
    for risk_group in RISK_GROUPS:
        for style in BUILDING_STYLES:
            style_key = style["key"]
            style_label = style["label"]

            unit_cost = unit_costs[style_key]
            rate_permille = tariff_rates[style_key][risk_group]

            # Official DASK formula: Area (m2) * Unit Cost (TL/m2) * Tariff Rate (permille) / 1000
            annual_premium = (
                AREA_M2 * unit_cost * rate_permille / Decimal("1000")
            ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

            if annual_premium <= 0:
                raise RuntimeError(
                    f"Invalid calculated DASK premium for risk group {risk_group} {style_label}"
                )

            results.append({
                "product_name": (
                    f"DASK Risk Grubu {risk_group} "
                    f"{style_label} 100 m2 Yillik Prim"
                ),
                "price": f"{annual_premium:.2f}",
                "category_number": CATEGORY_NUMBER,
                "sub_category_number": SUB_CATEGORY_NUMBER,
                "provider": PROVIDER,
                "risk_group": str(risk_group),
                "building_type": style_label,
                "area_m2": str(AREA_M2),
                "unit_cost_tl": f"{unit_cost:.2f}",
                "tariff_rate_permille": f"{rate_permille:.2f}",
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
        / "EarthquakeInsurance"
        / "DASK"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"dask_earthquake_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully extracted {len(results)} DASK earthquake insurance profiles.")
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in dask_scraper: {exc}", file=sys.stderr)
        sys.exit(1)
