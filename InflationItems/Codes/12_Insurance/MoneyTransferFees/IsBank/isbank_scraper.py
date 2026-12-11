#!/usr/bin/env python3
"""Collect fixed TRY EFT fees from Türkiye İş Bankası's public fee page.

Usage:
    python3 isbank_scraper.py
    python3 isbank_scraper.py --html /path/to/saved_page.html
    python3 isbank_scraper.py --date 2026-10-19
"""
import argparse
import csv
import logging
import re
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://www.isbank.com.tr/urun-ve-hizmet-ucretleri"
LOGGER = logging.getLogger("isbank")


def find_project_root(script_path: Path) -> Path:
    for parent in (script_path.parent, *script_path.parents):
        if (parent / "InflationItems" / "Codes").is_dir():
            return parent
    raise RuntimeError("Project root not found. Place this script under InflationItems/Codes/.")


def parse_try(text: str):
    match = re.search(r"([\d.,]+)\s*(?:TL|₺)", text, re.IGNORECASE)
    if not match:
        return None
    raw = match.group(1).replace(".", "").replace(",", ".")
    try:
        return Decimal(raw)
    except InvalidOperation:
        return None


def extract_eft(html: str):
    soup = BeautifulSoup(html, "html.parser")
    records = []
    for section in soup.select(".UHU_item"):
        category = section.select_one(".UHU_item_header")
        if not category or category.get_text(" ", strip=True).strip() != "EFT / FAST":
            continue
        for subgroup in section.select(".UHU_itemSub"):
            channel_tag = subgroup.select_one(".UHU_itemSub_header")
            if not channel_tag:
                continue
            channel = channel_tag.get_text(" ", strip=True)
            if "EFT" not in channel.upper():
                continue
            for fee in subgroup.select(".UHU_item_icerikC"):
                description = fee.select_one(".UHU_item_icerikH")
                minimum = fee.select_one(".UHU_item_icerik1 .UHU_icerik_meta")
                maximum = fee.select_one(".UHU_item_icerik3 .UHU_icerik_meta")
                if not description or not minimum or not maximum:
                    continue
                name = description.get_text(" ", strip=True)
                if "EFT" not in name.upper():
                    continue
                low = parse_try(minimum.get_text(" ", strip=True))
                high = parse_try(maximum.get_text(" ", strip=True))
                # Keep only fixed TRY fees. Variable fees cannot fit one price column.
                if low is None or high is None or low != high:
                    LOGGER.info("Skipping non-fixed fee: %s / %s", channel, name)
                    continue
                records.append({"product_name": f"İş Bankası - {channel} - {name}", "price": f"{low:.2f}", "category_number": "12", "sub_category_number": "1229101"})
    if not records:
        raise ValueError("No fixed EFT fees found; website layout may have changed.")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, help="Parse a locally saved HTML page instead of fetching live")
    parser.add_argument("--date", default=date.today().isoformat(), help="CSV filename date (YYYY-MM-DD)")
    args = parser.parse_args()
    date.fromisoformat(args.date)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    if args.html:
        html = args.html.read_text(encoding="utf-8", errors="replace")
    else:
        response = requests.get(URL, timeout=30, headers={"User-Agent": "Mozilla/5.0 (compatible; AcademicFeeResearch/1.0)"})
        response.raise_for_status()
        response.encoding = response.apparent_encoding or "utf-8"
        html = response.text

    rows = extract_eft(html)
    root = find_project_root(Path(__file__).resolve())
    target = root / "InflationItems" / "Datas" / "12_Insurance" / "MoneyTransferFees" / "IsBank" / f"isbank_eft_{args.date}.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["product_name", "price", "category_number", "sub_category_number"])
        writer.writeheader()
        writer.writerows(rows)
    LOGGER.info("Extracted %d fixed TRY EFT fees", len(rows))
    LOGGER.info("Saved to %s", target)
    LOGGER.info("--date labels the output filename; it does not fetch historical prices")


if __name__ == "__main__":
    main()
