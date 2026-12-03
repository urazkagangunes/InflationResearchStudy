"""TÜİK 2026 CPI basket codes and the daily CSV format for group 01 scrapers.

Every market scraper writes the four columns the other groups use:

    product_name,price,category_number,sub_category_number
    Sütaş Tam Yağlı Süt 1 L,42.50,01,0114111

codes(name, category, store) tries the food rules in rules.py first and falls
back to group 05's coicop package (05_Furnishings/coicop) for the non-food
part of a supermarket: detergents, shampoo, paper, pet food, diapers. The rule
format and matching are the same as there; see its README. A product with no
basket item gets 0 in both code columns.

Typical use at the end of a scraper:

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # .../Codes/01_Food
    import coicop_food

    coicop_food.write_csv("Migros", rows, prefix="migros")
    # rows: iterable of (name, price) or (name, price, site_category)
"""

import csv
import re
import sys
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

_CODES = Path(__file__).resolve().parents[2]          # InflationItems/Codes
DATA_ROOT = _CODES.parent / "Datas" / "01_Food"
sys.path.insert(0, str(_CODES / "05_Furnishings"))
import coicop  # noqa: E402

FIELDS = coicop.FIELDS
NO_MATCH = coicop.NO_MATCH
TIMEZONE = ZoneInfo("Europe/Istanbul")


def _compile(pattern):
    # Same convention as coicop: every alternative starts at a word.
    if not pattern:
        return None
    return re.compile(pattern if pattern.startswith("^") else r"\b(?:" + pattern + ")")


def _load(raw, label):
    rules = []
    for number, (code, name_re, cat_re, unless_re, stores, note) in enumerate(raw, 1):
        if code != "0" and code not in coicop.BASKET:
            raise ValueError(f"{label} rule {number} ({note}): {code} is not in the 2026 basket")
        if not name_re and not cat_re:
            raise ValueError(f"{label} rule {number} ({note}): needs a name or category regex")
        rules.append((
            code,
            _compile(name_re),
            _compile(cat_re),
            _compile(unless_re),
            frozenset(s.strip() for s in stores.split(",") if s.strip()),
            f"{label}:{number}",
        ))
    return rules


from .rules import FOOD, MARKET, NON_FOOD  # noqa: E402

FOOD_RULES = _load(FOOD, "food")
MARKET_RULES = _load(MARKET, "market")
_NON_FOOD = _compile(NON_FOOD)


def _first(rules, n, c, store):
    for code, name_re, cat_re, unless_re, stores, source in rules:
        if stores and store not in stores:
            continue
        if name_re and not name_re.search(n):
            continue
        if cat_re and not cat_re.search(c):
            continue
        if unless_re and unless_re.search(n if name_re else c):
            continue
        return code, source
    return None


@lru_cache(maxsize=None)
def match(name, category="", store=""):
    """Return (code, source); source is 'food:N', 'market:N', 'coicop:N' or '' for no match."""
    n, c = coicop.normalize(name), coicop.normalize(category)
    # Clearly non-food names (detergent, shampoo, pet food...) skip the food
    # rules, so "limon kokulu deterjan" never becomes a lemon.
    hit = None if _NON_FOOD.search(n) else _first(FOOD_RULES, n, c, store)
    hit = hit or _first(MARKET_RULES, n, c, store)
    if hit:
        return hit
    code, lineno = coicop.match(name, category, store)
    return code, (f"coicop:{lineno}" if lineno else "")


def codes(name, category="", store=""):
    code, _ = match(str(name or ""), str(category or ""), str(store or ""))
    return NO_MATCH if code == "0" else (code[:2], code)


def parse_price(value):
    """Price as float from 12.5, "12,50", "1.234,56 TL", "₺49,95"; None if there is none."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value) if value > 0 else None
    s = re.sub(r"[^\d.,]", "", str(value))
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    elif s.count(".") > 1 or re.fullmatch(r"\d{1,3}\.\d{3}", s):
        s = s.replace(".", "")
    try:
        price = float(s)
    except ValueError:
        return None
    return price if price > 0 else None


def row(name, price, category="", store=""):
    """One CSV row in FIELDS order, or None when the name or price is missing."""
    name = " ".join(str(name or "").split())
    price = parse_price(price)
    if not name or price is None:
        return None
    return [name, f"{price:.2f}", *codes(name, category, store)]


def today():
    return datetime.now(TIMEZONE).strftime("%Y-%m-%d")


def daily_path(store, prefix, date=None):
    """InflationItems/Datas/01_Food/<store>/<prefix>_YYYY-MM-DD.csv"""
    return DATA_ROOT / store / f"{prefix}_{date or today()}.csv"


def write_csv(store, rows, prefix, date=None, path=None):
    """Write the day's file for a store and return its path and row count.

    rows holds (name, price) or (name, price, site_category) tuples. Rows
    without a name or a positive price are dropped, and a product name seen
    twice keeps its first price.
    """
    path = Path(path) if path else daily_path(store, prefix, date)
    path.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    count = 0
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(FIELDS)
        for item in rows:
            name, price, category = (list(item) + [""])[:3]
            out = row(name, price, category, store)
            if out is None or out[0] in seen:
                continue
            seen.add(out[0])
            writer.writerow(out)
            count += 1
    return path, count
