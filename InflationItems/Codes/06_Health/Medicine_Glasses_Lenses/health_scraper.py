from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

# SGK optical prices published by the Turkish Opticians' Journal (official SGK rates)
SGK_OPTICAL_URL = (
    "https://www.optikgazete.com/2026-yili-optik-cam-cerceve-banka-ve-kurum-odemeleri"
)
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr,tr-TR;q=0.9,en-US;q=0.8",
}

_SCRIPT_DIR = Path(__file__).resolve().parent
_INFLATION_ITEMS = _SCRIPT_DIR.parents[2]   # InflationItems/Codes/06_Health/MGL/ → [0]=06_Health [1]=Codes [2]=InflationItems
OUTPUT_DIR = _INFLATION_ITEMS / "Datas" / "06_Health" / "Medicine_Glasses_Lenses"
OUTPUT_PATH = OUTPUT_DIR / "health_prices_3months.csv"


def _parse_price(text: str) -> float | None:
    if not text:
        return None
    cleaned = str(text).replace("TL", "").replace("₺", "").replace("\xa0", "").replace(" ", "").strip()
    cleaned = re.sub(r"\([^)]*\)", "", cleaned).strip()  # strip (KDV DÂHİL) etc.
    if "," in cleaned and "." in cleaned:
        # Turkish format: 1.234,56 → 1234.56
        cleaned = cleaned.replace(".", "").replace(",", ".")
    elif "," in cleaned:
        # Turkish decimal only: 45,50 → 45.50
        cleaned = cleaned.replace(",", ".")
    elif "." in cleaned:
        # Dot-only: treat as Turkish thousands separator when exactly 3 digits follow
        # e.g. 1.400 → 1400, but 14.50 → 14.50 (2 digits after dot → decimal)
        idx = cleaned.rfind(".")
        after_dot = cleaned[idx + 1:]
        if len(after_dot) == 3 and after_dot.isdigit() and cleaned[:idx].isdigit():
            cleaned = cleaned.replace(".", "")
    try:
        val = float(cleaned)
        return val if val > 0 else None
    except ValueError:
        return None


def _classify_optical(name: str) -> str:
    upper = name.upper()
    if any(k in upper for k in ["ÇERÇEVE", "CERCEVE", "FRAME"]):
        return "Gözlük Çerçevesi"
    return "Gözlük Camı"


def fetch_sgk_optical_prices() -> pd.DataFrame:
    """Fetch SGK official optical reimbursement prices from Optik Gazete (static source)."""
    try:
        resp = requests.get(SGK_OPTICAL_URL, headers=HEADERS, timeout=20)
        resp.raise_for_status()
    except requests.RequestException as exc:
        print(f"⚠ Optik Gazete page unreachable: {exc}")
        return pd.DataFrame()

    soup = BeautifulSoup(resp.text, "html.parser")
    today = date.today().strftime("%Y-%m-%d")
    rows = []
    _HEADER_KEYWORDS = {"KURUM", "KURULUŞ", "ÇERÇEVE", "CAM", "INSTITUTION"}

    # Use only the first table (institution/bank price list); later tables contain
    # diopter-indexed sub-lists that share the same 3-column structure.
    first_table = soup.find("table")
    tables = [first_table] if first_table else []

    for table in tables:
        for tr in table.find_all("tr"):
            cells = [td.get_text(" ", strip=True) for td in tr.find_all(["td", "th"])]
            if len(cells) < 3:
                continue
            institution = cells[0].strip()
            # Skip header rows and non-institution rows (diopter ranges like "0-4", "6")
            if not institution or institution.upper() in _HEADER_KEYWORDS:
                continue
            if not any(c.isalpha() for c in institution):
                continue

            frame_price = _parse_price(cells[1])
            lens_price = _parse_price(cells[2])

            if frame_price is not None:
                rows.append({
                    "date": today,
                    "product_name": f"{institution} — Çerçeve",
                    "price": frame_price,
                    "category": "Gözlük Çerçevesi",
                    "source": "SGK",
                })
            if lens_price is not None:
                rows.append({
                    "date": today,
                    "product_name": f"{institution} — Cam",
                    "price": lens_price,
                    "category": "Gözlük Camı",
                    "source": "SGK",
                })

    if not rows:
        print("⚠ No optical rows parsed from Optik Gazete page.")
    else:
        print(f"  ✓ {len(rows)} optical products from SGK (via Optik Gazete)")

    return pd.DataFrame(rows)


def save_consolidated(
    medicines_df: pd.DataFrame,
    optical_df: pd.DataFrame,
    output_path: Path | None = None,
) -> None:
    if output_path is None:
        output_path = OUTPUT_PATH

    frames = [df for df in (medicines_df, optical_df) if not df.empty]
    if not frames:
        print("❌ No data collected — output file not written.")
        return

    combined = pd.concat(frames, ignore_index=True)
    combined = combined[["product_name", "price"]]
    combined = combined.dropna(subset=["price"])

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    combined.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"\n✅ {len(combined):,} rows saved → {output_path}")


def _month_start(months_back: int) -> date:
    """Return the first day of the month `months_back` months before today."""
    today = date.today()
    m = today.month - months_back
    y = today.year
    while m <= 0:
        m += 12
        y -= 1
    return date(y, m, 1)


def main() -> None:
    print("=" * 55)
    print("HEALTH PRICES SCRAPER")
    print("=" * 55)

    # Medicine prices come from the daily Selcukecza scraper (Datas/06_Health/Selcukecza);
    # TİTCK no longer publishes a TL retail drug price list.
    print("\n👓 Fetching optical prices from SGK...")
    optical_df = fetch_sgk_optical_prices()
    if optical_df.empty:
        print("❌ No optical prices — monthly file not written.")
        sys.exit(1)

    month_str = _month_start(0).strftime("%Y-%m")
    output_path = OUTPUT_DIR / f"health_prices_{month_str}.csv"
    print(f"\n📅 {month_str}")
    save_consolidated(pd.DataFrame(), optical_df, output_path)


if __name__ == "__main__":
    main()
