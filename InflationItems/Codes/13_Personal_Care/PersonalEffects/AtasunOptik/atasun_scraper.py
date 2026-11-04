"""
atasun_scraper.py — Atasun Optik Sunglasses Scraper
Covers:
  - 1329111: Sunglasses (Güneş gözlüğü)
"""

from __future__ import annotations

import argparse
import html
import logging
import re
import sys
import time
from datetime import date
from pathlib import Path
try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None

# Common imports
_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))
from personal_effects_common import (
    REPO_ROOT,
    logger,
    make_session,
    parse_price,
    write_standard_csv,
)

BASE_URL = "https://www.atasunoptik.com.tr"
PAGES = [
    "/gunes-gozlugu",
    "/kadin-gunes-gozlugu-modelleri",
    "/erkek-gunes-gozlugu-modelleri",
    "/cocuk-gunes-gozlugu-modelleri",
]

OUT_DIR = REPO_ROOT / "InflationItems" / "Datas" / "13_Personal_Care" / "PersonalEffects" / "AtasunOptik"


def scrape_atasun(target_date: str, overwrite: bool = False) -> None:
    csv_path = OUT_DIR / f"atasun_{target_date}.csv"
    if csv_path.exists() and not overwrite:
        logger.info("File '%s' already exists. Skipping (pass --overwrite to force).", csv_path)
        return

    session = make_session()
    all_rows = []
    seen = set()

    for path in PAGES:
        url = f"{BASE_URL}{path}"
        try:
            r = session.get(url, timeout=20)
            if r.status_code != 200:
                logger.warning("Failed to fetch %s (HTTP %d)", url, r.status_code)
                continue

            if BeautifulSoup is not None:
                soup = BeautifulSoup(r.text, "lxml" if "lxml" in sys.modules else "html.parser")
                # 1. Direct HTML .p-item extraction
                pitems = soup.select(".p-item")
                for pitem in pitems:
                    raw_name = (pitem.get("data-name") or "").strip()
                    raw_price = pitem.get("data-price")
                    if raw_name and raw_price:
                        price = parse_price(raw_price)
                        if price and raw_name not in seen:
                            seen.add(raw_name)
                            all_rows.append({
                                "product_name": raw_name,
                                "price": price,
                                "category_number": "13",
                                "sub_category_number": "1329111",
                            })

                scripts = [sc.string or "" for sc in soup.find_all("script", type="application/ld+json")]
            else:
                scripts = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', r.text, flags=re.DOTALL | re.IGNORECASE)

            for txt in scripts:
                if "ItemList" in txt and "ListItem" in txt:
                    blocks = re.split(r'\{\s*"@type":\s*"ListItem"', txt)
                    for b in blocks[1:]:
                        m_name = re.search(r'"name":\s*"([^"]+)"', b)
                        m_price = re.search(r'"price":\s*"([\d.]+)"', b)
                        if m_name and m_price:
                            raw_name = html.unescape(m_name.group(1)).strip()
                            price = parse_price(m_price.group(1))
                            if raw_name and price and raw_name not in seen:
                                seen.add(raw_name)
                                all_rows.append({
                                    "product_name": raw_name,
                                    "price": price,
                                    "category_number": "13",
                                    "sub_category_number": "1329111",
                                })
            time.sleep(1.0)
        except Exception as e:
            logger.warning("Error scraping %s: %s", url, e)

    write_standard_csv(csv_path, all_rows)


def main():
    parser = argparse.ArgumentParser(description="Atasun Optik Sunglasses Scraper")
    parser.add_argument("--date", default=str(date.today()), help="Target date YYYY-MM-DD")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing CSV")
    args = parser.parse_args()

    scrape_atasun(args.date, args.overwrite)


if __name__ == "__main__":
    main()
