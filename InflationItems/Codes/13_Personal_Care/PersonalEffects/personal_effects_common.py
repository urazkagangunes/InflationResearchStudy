"""
personal_effects_common.py — Shared utilities for Category 13 Personal Effects Scrapers
"""

from __future__ import annotations

import csv
import logging
import os
import re
import sys
import time
from datetime import date
from pathlib import Path

# Setup paths
_THIS_DIR = Path(__file__).resolve().parent
REPO_ROOT = next((p for p in _THIS_DIR.parents if (p / "InflationItems").is_dir() and (p / "Inflations").is_dir()), _THIS_DIR.parents[3])
sys.path.insert(0, str(_THIS_DIR.parent))
from coicop_group13 import classify_personal_effect

# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("PersonalEffects")

try:
    from curl_cffi import requests as http_requests
    USE_CURL = True
except ImportError:
    try:
        import requests as http_requests
        USE_CURL = False
    except ImportError:
        http_requests = None
        USE_CURL = False


def make_session():
    """Create session with browser impersonation or headers."""
    if USE_CURL:
        session = http_requests.Session(impersonate="chrome120")
    elif http_requests:
        session = http_requests.Session()
    else:
        return None

    session.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/html, */*",
        "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
    })
    return session


def fetch_json(session, url: str, retries: int = 3, delay: float = 1.0) -> dict | list | None:
    """Fetch JSON endpoint with retries and backoff."""
    import json
    import urllib.request

    for attempt in range(1, retries + 1):
        try:
            if session:
                r = session.get(url, timeout=20)
                if r.status_code == 200:
                    try:
                        return r.json()
                    except Exception:
                        pass
                elif r.status_code in (429, 500, 502, 503, 504):
                    time.sleep(attempt * 2.0)
            else:
                req = urllib.request.Request(url, headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    "Accept": "application/json, text/plain, */*",
                    "Accept-Language": "tr-TR,tr;q=0.9",
                })
                with urllib.request.urlopen(req, timeout=20) as resp:
                    return json.loads(resp.read().decode("utf-8", errors="ignore"))
            time.sleep(delay)
        except Exception:
            time.sleep(attempt * 2.0)
    return None


def parse_price(val: any) -> float | None:
    """Safely parse float price from text or numbers."""
    if val is None:
        return None
    s = str(val).strip().replace("₺", "").replace("TL", "").replace("TRY", "").strip()
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        p = float(s)
        return p if p > 0 else None
    except ValueError:
        return None


def write_standard_csv(output_path: Path, rows: list[dict]) -> None:
    """
    Writes rows to CSV in standard 4-column schema:
      product_name,price,category_number,sub_category_number
    Ensures values with commas are quoted per Rule 2.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["product_name", "price", "category_number", "sub_category_number"]

    # Deduplicate by product_name
    dedup = {}
    for r in rows:
        name = r["product_name"].strip()
        if name and name not in dedup:
            dedup[name] = r

    unique_rows = sorted(dedup.values(), key=lambda x: x["product_name"])

    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(unique_rows)

    logger.info("✓ Saved %d valid products -> '%s'", len(unique_rows), output_path)
