"""
Migros Scraper Configuration Module
==================================

This module serves as the centralized configuration repository for the Migros
product scraping system, providing all constants, settings, and path management
functionality.

Configuration Sections
----------------------
Base URLs and Endpoints
    Root domain and API endpoint definitions for all scraper operations

HTTP Request Configuration
    Headers, authentication parameters, and request settings required
    for successful API communication

Scraping Parameters
    Performance tuning parameters including delays, retries, concurrency,
    and rate limiting settings

Path Management
    Computed path of the daily CSV relative to the configuration file location

API Configuration
-----------------
BASE_URL: str
    Root domain for Migros e-commerce platform

SEARCH_ENDPOINT: str
    REST API endpoint for product search functionality

Required Headers
---------------
Custom headers are mandatory for Migros API access:
- X-Device-PWA: Required for API authentication
- X-FORWARDED-REST: Required for REST endpoint access
- Standard browser headers for compatibility

Performance Parameters
---------------------
REQUEST_DELAY: float (default: 1.5 seconds)
    Base delay between paginated API requests with random jitter applied

MAX_RETRIES: int (default: 5)
    Maximum attempts for one HTTP request before the category counts as failed

RETRY_BACKOFF: float (default: 5 seconds)
    First retry wait; doubles each attempt up to RETRY_BACKOFF_MAX (60 s).
    A Retry-After header on 429/5xx responses takes precedence.

DEFAULT_SORT: str (default: "onerilenler")
    Product sorting parameter for API requests

DEFAULT_WORKERS: int (default: 1)
    Thread pool size for parallel category processing

JITTER_RANGE: tuple (default: (0.5, 1.5))
    Random multiplier range applied to base delay for request distribution

Path Resolution
--------------
All paths are computed relative to this configuration file to ensure
consistent operation regardless of execution directory:

OUTPUT_DIR: str
    Target directory for the daily CSV (the only file the scraper writes)

Daily File Naming
----------------
The file uses the YYYY-MM-DD date in Istanbul (Europe/Istanbul):
- CSV Export: migros_YYYY-MM-DD.csv

Import Usage
-------------
Import with 'import config' from any sibling script. All constants are
available as config.CONSTANT_NAME for easy reference throughout the scraper.
"""

# ── Base URLs ────────────────────────────────────────────────────────────────
BASE_URL = "https://www.migros.com.tr"

# REST product search API endpoint
PRODUCT_SEARCH_URL = f"{BASE_URL}/rest/products/search"

# Category sitemap (lists all category URLs)
CATEGORY_SITEMAP_URL = f"{BASE_URL}/hermes/api/sitemaps/sitemap-categories-1.xml"

# ── Request Headers ──────────────────────────────────────────────────────────
# These headers are required to avoid 403 Forbidden responses from the API.
DEFAULT_HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9",
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    ),
    "X-Device-PWA": "true",
    "X-FORWARDED-REST": "true",
    "X-PWA": "true",
    "Referer": BASE_URL + "/",
    "Origin": BASE_URL,
}

# ── Scraping Parameters ──────────────────────────────────────────────────────
# Seconds to wait between paginated requests to avoid rate limiting
REQUEST_DELAY = 1.5

# Maximum attempts for one request before the category counts as failed
MAX_RETRIES = 5

# Retry backoff in seconds (doubles each retry, capped at RETRY_BACKOFF_MAX).
# A Retry-After header on a 429/5xx response takes precedence.
RETRY_BACKOFF = 5
RETRY_BACKOFF_MAX = 60

# Seconds to wait before the second pass over categories that failed
FAILED_RETRY_PAUSE = 60

# Warn when the day's file has fewer rows than this share of the previous file
MIN_ROW_RATIO = 0.8

# Default sort order (onerilenler = recommended)
DEFAULT_SORT = "onerilenler"

# Number of parallel category workers (Migros answers 429 to parallel scraping)
DEFAULT_WORKERS = 1

# Jitter multiplier range applied to REQUEST_DELAY (uniform random between these)
JITTER_MIN = 0.5
JITTER_MAX = 1.5

# ── Output Settings ──────────────────────────────────────────────────────────
import datetime as _dt
from pathlib import Path as _Path
from zoneinfo import ZoneInfo as _ZoneInfo

# Resolve paths relative to this config file so the scraper works regardless
# of the working directory from which main.py is invoked.
_SCRIPTS_DIR    = _Path(__file__).resolve().parent          # …/InflationItems/Codes/01_Food/Migros/scripts
_MIGROS_DIR     = _SCRIPTS_DIR.parent                       # …/InflationItems/Codes/01_Food/Migros
_PROJECT_ROOT   = _MIGROS_DIR.parent.parent.parent.parent   # …/InflationResearchStudy

# Base output directory
BASE_OUTPUT_DIR = str(_PROJECT_ROOT / "InflationItems" / "Datas" / "01_Food" / "Migros")

# CSV output  →  InflationItems/Datas/01_Food/Migros/
OUTPUT_DIR      = str(_Path(BASE_OUTPUT_DIR))

# Files are named with the date in Istanbul (as coicop_food.today() does), so a
# server running on UTC still writes the Turkish day. The date is fixed when the
# run starts, so a run that passes midnight still writes the day it started.
TIMEZONE = _ZoneInfo("Europe/Istanbul")
_TODAY = _dt.datetime.now(TIMEZONE).strftime("%Y-%m-%d")

CSV_OUTPUT_FILE  = str(_Path(OUTPUT_DIR) / f"migros_{_TODAY}.csv")

