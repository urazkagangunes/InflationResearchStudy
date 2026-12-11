"""Scrape Garanti BBVA's publicly listed EFT fees into a dated CSV.

Usage: python3 garanti_bbva_scraper.py [--date YYYY-MM-DD]
Requires: requests, beautifulsoup4
Only fixed TRY fees with identical minimum and maximum amounts are exported.
Variable/range fees are skipped rather than misrepresented as a single price.
"""
from __future__ import annotations

import argparse
import csv
import logging
import re
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://www.garantibbva.com.tr/urun-ve-hizmet-ucretleri"
LOG = logging.getLogger("GarantiBBVAEFT")


def project_root() -> Path:
    # Works for both Git clones and GitHub ZIP downloads (which have no .git).
    for parent in Path(__file__).resolve().parents:
        if parent.name == "InflationItems" and (parent / "Codes").is_dir() and (parent / "Datas").is_dir():
            return parent.parent
    raise RuntimeError("Cannot find project root: expected InflationItems/Codes and InflationItems/Datas")


def parse_try_amount(cell) -> Decimal | None:
    text = cell.get_text(" ", strip=True)
    if not text or not re.search(r"\bTL\b", text, re.I):
        return None
    match = re.fullmatch(r"\s*([\d.,]+)\s*TL\s*", text, re.I)
    if not match:
        return None
    value = match.group(1)
    if "," in value and "." in value:
        value = value.replace(".", "").replace(",", ".")
    elif "," in value:
        value = value.replace(",", ".")
    try:
        return Decimal(value)
    except InvalidOperation:
        return None


def scrape_eft(html: str) -> list[tuple[str, Decimal]]:
    soup = BeautifulSoup(html, "html.parser")
    heading = soup.find("h3", string=lambda s: bool(s and "Elektronik Fon Transferi (EFT) Ücreti" in s))
    if heading is None:
        raise ValueError("EFT heading not found; website layout may have changed")
    panel = heading.find_parent("div", class_="item")
    table = panel.find("table") if panel else None
    if table is None:
        raise ValueError("EFT fee table not found")
    headers = [h.get_text(" ", strip=True) for h in table.select("thead th")]
    expected = ["Masraf", "Asgari Tutar", "Asgari Oran", "Azami Tutar", "Azami Oran", "Açıklama"]
    if headers != expected:
        raise ValueError(f"Unexpected EFT table headers: {headers}")

    items = []
    skipped = 0
    for row in table.select("tbody tr"):
        name_tag = row.find("th", scope="row")
        cells = row.find_all("td", recursive=False)
        if name_tag is None or len(cells) != 5:
            skipped += 1
            continue
        name = name_tag.get_text(" ", strip=True)
        minimum = parse_try_amount(cells[0])
        maximum = parse_try_amount(cells[2])
        # Do not flatten variable tariffs, percentage rates, or other currencies.
        if not name or minimum is None or minimum != maximum or cells[1].get_text(strip=True) or cells[3].get_text(strip=True):
            skipped += 1
            continue
        description = cells[4].get_text(" ", strip=True)
        tax_note = "BSMV hariç" if "BSMV Hariç" in description or "BSMV hariç" in description else "tax status unspecified"
        items.append((f"Garanti BBVA - {name} ({tax_note})", minimum))
    if not items:
        raise ValueError("No fixed TRY EFT fees extracted; refusing to write an empty CSV")
    LOG.info("Extracted %d fixed TRY fees; skipped %d unsupported rows", len(items), skipped)
    return items


def main() -> None:
    parser = argparse.ArgumentParser(description="Garanti BBVA EFT fee scraper")
    parser.add_argument("--date", default=date.today().isoformat(), help="Output date YYYY-MM-DD (not historical prices)")
    args = parser.parse_args()
    try:
        date.fromisoformat(args.date)
    except ValueError as exc:
        parser.error(f"Invalid date: {exc}")

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    response = requests.get(URL, timeout=30)
    response.raise_for_status()
    items = scrape_eft(response.text)
    output_dir = project_root() / "InflationItems" / "Datas" / "12_Insurance" / "MoneyTransferFees" / "GarantiBBVA"
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"garanti_bbva_eft_{args.date}.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])
        writer.writerows((name, f"{price:.2f}", "12", "1229101") for name, price in sorted(items))
    LOG.info("Saved %d fees to %s", len(items), path)
    LOG.info("Prices reflect the website at run time; --date only labels the output file")


if __name__ == "__main__":
    main()
