import os

STORE_ID = "25009521"
REGION_ID = "20309457"
LANGUAGE_ID = "-43"
APP_ID = "1"

BASE_URL = "https://www.pullandbear.com"
CATALOG_V2_URL = f"{BASE_URL}/itxrest/2/catalog/store/{STORE_ID}/{REGION_ID}"
CATALOG_V3_URL = f"{BASE_URL}/itxrest/3/catalog/store/{STORE_ID}/{REGION_ID}"

# Lokalde cookie varsa kullan, GitHub Actions'ta cookie olmadan dene
COOKIE = os.environ.get("PB_COOKIE", "")

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
    "Connection": "keep-alive",
    "Origin": "https://www.pullandbear.com",
    "Referer": "https://www.pullandbear.com/tr/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
}

if COOKIE:
    HEADERS["Cookie"] = COOKIE

# Output goes to the canonical COICOP data folder (CWD-independent) with a
# dated filename so the daily audit can detect it:
#   InflationItems/Datas/03_Clothing/PullandBear/pullandbear_<DATE>.csv
from datetime import date as _date
from pathlib import Path as _Path

def _find_data_dir() -> _Path:
    cur = _Path(__file__).resolve()
    for p in cur.parents:
        cand = p / "InflationItems" / "Datas" / "03_Clothing" / "PullandBear"
        if cand.parent.is_dir() or (p / "InflationItems").is_dir():
            cand.mkdir(parents=True, exist_ok=True)
            return cand
    cand = cur.parents[4] / "InflationItems" / "Datas" / "03_Clothing" / "PullandBear"
    cand.mkdir(parents=True, exist_ok=True)
    return cand

_DATA_DIR = _find_data_dir()
OUTPUT_FILE = str(_DATA_DIR / f"pullandbear_{_date.today().isoformat()}.csv")
BATCH_SIZE = 20
