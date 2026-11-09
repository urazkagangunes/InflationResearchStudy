"""Published Trensaat fares. These are informational prices, not live sale quotes."""
from datetime import datetime
from decimal import Decimal
import hashlib
import re
import time
import unicodedata
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
import requests

BASE_URL = "https://www.trensaat.com/"
CITIES = {"ankara": "Ankara", "eskisehir": "Eskişehir", "istanbul": "İstanbul",
          "konya": "Konya", "sivas": "Sivas"}
# Fixed, reviewable sample from the site's /hizli-tren/ index. No city rail fares.
PAIRS = [
    ("ankara", "eskisehir"), ("ankara", "istanbul"), ("ankara", "konya"), ("ankara", "sivas"),
    ("eskisehir", "ankara"), ("eskisehir", "istanbul"), ("istanbul", "ankara"),
    ("istanbul", "eskisehir"), ("istanbul", "konya"), ("sivas", "ankara"),
    ("sivas", "istanbul"), ("konya", "ankara"), ("konya", "eskisehir"), ("konya", "istanbul"),
]
LIMITATION = ("Third-party published full-economy fares; not live TCDD sale quotes. "
              "The source does not provide a fare verification/effective date. "
              "Collection date means page observation date, not official tariff validation.")


def normalize(text):
    text = text.translate(str.maketrans({"ı": "i", "İ": "I"}))
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def parse_price(text):
    if not re.fullmatch(r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?", text):
        raise ValueError("Unrecognized Turkish price")
    value = Decimal(text.replace(".", "").replace(",", "."))
    if value <= 0:
        raise ValueError("Nonpositive fare")
    return format(value, ".2f")


def parse_page(html, origin, destination):
    soup = BeautifulSoup(html, "html.parser")
    article, heading = soup.select_one(".entry-content"), soup.select_one("h1.entry-title")
    if article is None or heading is None or soup.title is None:
        raise ValueError("Expected article structure missing")
    title, heading_text = soup.title.get_text(" ", strip=True), heading.get_text(" ", strip=True)
    route = normalize(origin + " " + destination)
    if not all(normalize(t).startswith(route + " ") for t in (title, heading_text)):
        raise ValueError("Route identity does not match the requested page")
    title_prices = re.findall(r"Bilet\s+([\d.,]+)\s*TL", title)
    heading_prices = re.findall(r"Bilet\s+([\d.,]+)\s*TL", heading_text)
    adult_prices, paragraph_prices = [], []
    for item in article.select("li"):
        match = re.fullmatch(r"Tam Bilet\s*\(Ekonomi\):\s*([\d.,]+)\s*₺", item.get_text(" ", strip=True))
        if match:
            adult_prices.append(match.group(1))
    for paragraph in article.select("p"):
        paragraph_prices.extend(re.findall(r"Ekonomi Sınıfı Tam Bilet Ücreti\s*([\d.,]+)\s*TL",
                                           paragraph.get_text(" ", strip=True)))
    if any(len(values) != 1 for values in (title_prices, heading_prices, adult_prices, paragraph_prices)):
        raise ValueError("Expected one title, heading, adult-economy item and explanatory fare")
    values = [parse_price(items[0]) for items in (title_prices, heading_prices, adult_prices, paragraph_prices)]
    if len(set(values)) != 1:
        raise ValueError("Conflicting source prices (title/heading/item/paragraph): " + ", ".join(values))
    row = dict(product_name=f"Trensaat (yayımlanan fiyat) | {origin} -> {destination} | Tam bilet (ekonomi)",
               price=values[0], category_number="7", sub_category_number="0731102")
    evidence = dict(title=title, heading=heading_text, adult_economy_price=values[0],
                    source_price_verified_at=None, source_effective_date=None)
    return row, evidence


def select_pairs(selected, limit):
    if not selected:
        return PAIRS[:limit]
    lookup = {(normalize(CITIES[a]), normalize(CITIES[b])): (a, b) for a, b in PAIRS}
    result = []
    for selection in selected:
        names = tuple(normalize(part) for part in selection.split("|"))
        if names not in lookup:
            raise ValueError("Unknown Trensaat route; use city names such as --route 'Ankara|Eskişehir'")
        if lookup[names] not in result:
            result.append(lookup[names])
    return result[:limit]


def collect(args, started, tz):
    pairs = select_pairs(args.route, args.max_routes)
    day = started.date()
    report = dict(status="failed", source="Trensaat", source_url=BASE_URL,
                  source_type="third_party_published_fare", limitations=LIMITATION,
                  collected_at=started.isoformat(), collection_date=day.isoformat(),
                  official_fares_verified=False, fare_basis="Published full economy fare in TRY",
                  routes_requested=len(pairs), routes=[], rows=0, output=None)
    rows, rejected, blocked = [], 0, False
    deadline = time.monotonic() + args.budget_seconds
    with requests.Session() as session:
        for index, (origin, destination) in enumerate(pairs):
            url = f"{BASE_URL}{origin}-{destination}-tren-saatleri/"
            entry = dict(origin=CITIES[origin], destination=CITIES[destination], url=url, status="failed")
            report["routes"].append(entry)
            try:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("Train collection time budget exhausted")
                if datetime.now(tz).date() != day:
                    raise ValueError("Collection crossed midnight; refusing to mix observation dates")
                response = session.get(url, timeout=min(20, remaining))
                entry.update(http_status=response.status_code, fetched_at=datetime.now(tz).isoformat())
                if response.status_code in (401, 403, 429):
                    entry.update(status="blocked", message=f"Source rejected access: HTTP {response.status_code}")
                    blocked = True
                    break
                response.raise_for_status()
                if urlsplit(response.url).hostname != "www.trensaat.com":
                    raise ValueError("Unexpected redirect outside the selected source")
                if datetime.now(tz).date() != day:
                    raise ValueError("Response arrived after midnight; observation date changed")
                response.encoding = "utf-8"
                row, evidence = parse_page(response.text, CITIES[origin], CITIES[destination])
                entry.update(status="accepted", final_url=response.url,
                             sha256=hashlib.sha256(response.content).hexdigest(), **evidence)
                rows.append(row)
                print(f"Trensaat: {CITIES[origin]} -> {CITIES[destination]}: {row['price']} TRY", flush=True)
            except (requests.RequestException, ValueError, TimeoutError) as exc:
                rejected += 1
                entry.update(status="rejected", message=str(exc)[:600])
                print(f"Trensaat: skipped {CITIES[origin]} -> {CITIES[destination]}: {exc}", flush=True)
                if time.monotonic() >= deadline or datetime.now(tz).date() != day:
                    break
            if index + 1 < len(pairs):
                time.sleep(0.75)
    complete = len(report["routes"]) == len(pairs) and not rejected and not blocked
    report["status"] = "success" if complete and rows else ("partial" if rows else ("blocked" if blocked else "failed"))
    report["message"] = (f"Collected {len(rows)}/{len(pairs)} published route fares; "
                         f"{rejected} rejected, {int(blocked)} access blocks. " + LIMITATION)
    exit_code = 0 if report["status"] == "success" else (2 if blocked and not rows else 1)
    return rows, report, exit_code
