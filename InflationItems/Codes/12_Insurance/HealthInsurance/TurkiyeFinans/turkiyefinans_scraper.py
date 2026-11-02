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
    "Sayfalar/tamamlayici-saglik-sigorta.aspx"
)

USER_AGENT = (
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) "
    "Gecko/20100101 Firefox/131.0"
)

CATEGORY_NUMBER = "12"
SUB_CATEGORY_NUMBER = "1212098"
PROVIDER = "TurkiyeFinans"
EXPECTED_ROW_COUNT = 2


def clean_text(text):
    """Remove zero-width spaces and normalize whitespace."""
    if not text:
        return ""
    text = re.sub(r"[\u200b\u200c\u200d\ufeff\xa0]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_tl(value):
    """Convert Turkish lira text into an accurate Decimal amount.

    Note: Türkiye Finans displays '5.5350 TL' (an extra trailing zero after a
    3-digit thousand separator) in its TSS table for 5.535 TL. When a dot is
    followed by 4 digits ending in '0' and no comma is present, normalize the
    thousand group to 3 digits.
    """
    value = clean_text(value)
    match = re.search(r"([0-9][0-9.,]*)\s*(?:TL|₺)", value, re.IGNORECASE)
    if not match:
        return None
    raw = match.group(1)
    if "," not in raw and re.fullmatch(r"\d+\.\d{3}0", raw):
        raw = raw[:-1]
    number = raw.replace(".", "").replace(",", ".")
    return Decimal(number)


def find_tss_table(soup):
    """Find the Tamamlayıcı Sağlık Sigortası comparison table."""
    for table in soup.find_all("table"):
        rows = [
            [
                clean_text(cell.get_text(" ", strip=True))
                for cell in tr.find_all(["th", "td"])
            ]
            for tr in table.find_all("tr")
        ]
        if not rows or len(rows[0]) < 4:
            continue
        if "paket adı" in rows[0][0].lower():
            return rows
    raise RuntimeError("TSS comparison table not found on Türkiye Finans page.")


def scrape():
    collection_date = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

    response = requests.get(
        URL,
        headers={"User-Agent": USER_AGENT},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = find_tss_table(soup)

    age_row = next(
        (r for r in rows if r and "kabul yaşı" in r[0].lower()),
        None,
    )
    prim_row = next(
        (r for r in rows if r and r[0].lower() == "prim"),
        None,
    )

    if age_row is None or prim_row is None or len(prim_row) < 4:
        raise RuntimeError("Required age or premium row not found in TSS table.")

    # Column 2 and Column 3 contain fixed/base annual prices in the table.
    packages = [
        {
            "col_idx": 2,
            "product_name": "Turkiye Finans TSS Yatarak ve Ayakta 10 Adet 0-64 Yas Yillik Prim",
            "package_name": "TSS Yatarak + Ayakta (10 Adet)",
        },
        {
            "col_idx": 3,
            "product_name": "Turkiye Finans TSS Yatarak ve Ayakta 4 Adet 0-64 Yas Yillik Prim",
            "package_name": "TSS Yatarak + Ayakta (4 Adet)",
        },
    ]

    results = []
    for pkg in packages:
        col_idx = pkg["col_idx"]
        fee = parse_tl(prim_row[col_idx])
        if fee is None or fee <= 0:
            raise RuntimeError(
                f"Invalid price in column {col_idx}: {prim_row[col_idx]!r}"
            )

        age_band = age_row[col_idx] if col_idx < len(age_row) else "0-64"

        results.append({
            "product_name": pkg["product_name"],
            "price": f"{fee:.2f}",
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
            "provider": PROVIDER,
            "package_name": pkg["package_name"],
            "age_band": age_band,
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
        / "HealthInsurance"
        / "TurkiyeFinans"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / (
        f"turkiyefinans_health_insurance_{collection_date}.csv"
    )

    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print(
        f"Successfully extracted {len(results)} Türkiye Finans "
        "health insurance profiles."
    )
    print(f"CSV saved to: {output_file}")


if __name__ == "__main__":
    try:
        scrape()
    except Exception as exc:
        print(f"ERROR in turkiyefinans_scraper (HealthInsurance): {exc}", file=sys.stderr)
        sys.exit(1)
