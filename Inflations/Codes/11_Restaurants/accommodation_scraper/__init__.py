"""Accommodation price collection (CPI classes under 112).

Hotel prices come from Enuygun's hotel search, dormitory fees from the fee
tables universities publish. Each category's adapter.py says which
(``KIND = "hotel"`` or ``"dormitory"``) and lists its cities or fee pages.
Stay dates, occupancy and request spacing are in config.py; the reasoning is
in Code/COLLECTION_NOTES.md.
"""
from __future__ import annotations

from collections import Counter
from collections.abc import Callable
import csv
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
import re

from scraper_common.adapters import load_adapter
from scraper_common.hierarchy import CODE_ROOT, Category
from scraper_common.http import FetchError, PoliteClient, SourceBlockedError
from scraper_common.output import EMPTY, SUCCESS, CategoryOutcome, ResultRow, capture_run_date

from .config import AccommodationConfig
from .dormitories import DormSource, academic_year, current_academic_start, label as dorm_label, monthly, parse_fees
from .enuygun import choose_offer, search_hotels

AUDIT_FIELDS = ("category_code", "source", "place", "item", "published_price", "price", "result")

# Problems with one search or page; other cities and sources keep going.
_PAGE_ERRORS = (FetchError, ValueError, KeyError, TypeError, AttributeError)


def _patterns(module, name: str) -> list[re.Pattern]:
    return [re.compile(pattern) for pattern in getattr(module, name, [])]


def _unique_labels(rows: list[tuple[str, Decimal]]) -> list[tuple[str, Decimal]]:
    """Drop exact repeats; number labels that repeat with a different price."""
    seen: dict[str, set[Decimal]] = {}
    result = []
    for text, price in rows:
        prices = seen.setdefault(text, set())
        if price in prices:
            continue
        prices.add(price)
        result.append((text if len(prices) == 1 else f"{text} (row {len(prices)})", price))
    return result


class AccommodationScraper:
    def __init__(self, config: AccommodationConfig | None = None, *, client=None, code_root: Path = CODE_ROOT,
                 run_date: date | None = None, log: Callable[[str], None] = print, audit_path: Path | None = None):
        """``run_date``: the run's Istanbul date; check-in dates and the current
        academic year are counted from it. ``audit_path``: optional CSV of
        every hotel and fee read, with what happened to it."""
        self.config = config or AccommodationConfig()
        self.client = client
        self.code_root = code_root
        self.run_date = run_date or capture_run_date()
        self.log = log
        self.audit_path = audit_path
        self._audit: list[dict] = []

    def run(self, targets: list[Category]) -> dict[str, CategoryOutcome]:
        outcomes: dict[str, CategoryOutcome] = {}
        jobs = []
        for category in targets:
            try:
                module = load_adapter(category, self.code_root)
            except Exception as error:  # a broken adapter fails its own category only
                outcomes[category.code] = CategoryOutcome.failed(f"adapter error: {type(error).__name__}: {error}")
                continue
            kind = getattr(module, "KIND", None) if module else None
            if module is None:
                outcomes[category.code] = CategoryOutcome.failed("no adapter.py in its Code folder")
            elif kind not in ("hotel", "dormitory"):
                outcomes[category.code] = CategoryOutcome.failed(f"adapter KIND must be 'hotel' or 'dormitory', not {kind!r}")
            else:
                jobs.append((category, module))
        if not jobs:
            return outcomes

        client = self.client or PoliteClient(self.config.request_delay, self.config.request_timeout)
        self._audit = []
        for category, module in jobs:
            collect = self._hotels if module.KIND == "hotel" else self._dormitories
            try:
                outcomes[category.code] = collect(category, module, client)
            except Exception as error:  # e.g. an invalid source in the adapter
                outcomes[category.code] = CategoryOutcome.failed(f"{type(error).__name__}: {error}")
                self.log(f"[{category.code}] failed: {type(error).__name__}: {error}")
        if self.audit_path is not None:
            self._write_audit()
        return outcomes

    # Hotels ------------------------------------------------------------------

    def _hotels(self, category: Category, module, client) -> CategoryOutcome:
        cfg = self.config
        checkin = self.run_date + timedelta(days=cfg.checkin_offset_days)
        checkout = checkin + timedelta(days=cfg.nights)
        exclusions = {"room_exclude": _patterns(module, "ROOM_EXCLUDE"),
                      "property_exclude": _patterns(module, "PROPERTY_EXCLUDE"),
                      "name_exclude": _patterns(module, "NAME_EXCLUDE")}
        cities = list(module.CITIES)[: cfg.max_cities]
        if not cities:
            return CategoryOutcome.failed("no cities configured in adapter.py")
        stay = f"check-in {checkin:%Y-%m-%d}, {cfg.nights} night(s), {cfg.adults} adults"
        self.log(f"[Enuygun] {len(cities)} cities, {stay}")

        rows: list[tuple[str, Decimal]] = []
        reasons: Counter = Counter()
        problems: list[str] = []
        stopped = ""
        searched = priced_cities = consecutive_network = 0
        seen_hotels: set[str] = set()
        for index, (city, region_id) in enumerate(cities, 1):
            prefix = f"[Enuygun {index}/{len(cities)}] {city}"
            try:
                hotels = search_hotels(client, int(region_id), checkin, checkout, adults=cfg.adults,
                                       limit=cfg.hotels_per_city, sorting=cfg.hotel_sorting,
                                       polls=cfg.hotel_search_polls)
            except SourceBlockedError as error:
                stopped = str(error)
                self.log(f"{prefix}: access refused, Enuygun stopped: {error}")
                break
            except _PAGE_ERRORS as error:
                problems.append(f"{city}: {type(error).__name__}: {error}")
                self.log(f"{prefix}: search failed ({type(error).__name__}: {error})")
                consecutive_network = consecutive_network + 1 if getattr(error, "network", False) else 0
                if consecutive_network >= 3:
                    stopped = "3 consecutive network failures"
                    break
                continue
            consecutive_network = 0
            searched += 1
            priced = 0
            for hotel in hotels:
                offer, reason = choose_offer(hotel, city, checkin, nights=cfg.nights, adults=cfg.adults, **exclusions)
                if offer is not None and offer.slug in seen_hotels:
                    offer, reason = None, "listed_twice"
                reasons[reason] += 1
                name = ((hotel.get("data") or {}).get("name")) or "?"
                if offer is None:
                    self._audit.append({"category_code": category.code, "source": "enuygun", "place": city,
                                        "item": name, "result": reason})
                    continue
                seen_hotels.add(offer.slug)
                rows.append((offer.label(), offer.nightly))
                priced += 1
                self._audit.append({"category_code": category.code, "source": "enuygun", "place": city,
                                    "item": f"{offer.hotel} | {offer.room} | {offer.board}",
                                    "published_price": offer.total, "price": offer.nightly, "result": reason})
            priced_cities += bool(priced)
            self.log(f"{prefix}: {len(hotels)} hotels, {priced} priced")

        excluded = ", ".join(f"{k} {v}" for k, v in sorted(reasons.items()) if k != "kept")
        self.log(f"[summary] Enuygun: {searched}/{len(cities)} cities searched, {reasons['kept']} hotels priced"
                 + (f", left out: {excluded}" if excluded else "") + (f", STOPPED: {stopped}" if stopped else ""))
        incomplete = ([f"stopped: {stopped}"] if stopped else []) + problems
        result = [ResultRow.for_category(category, text, price) for text, price in _unique_labels(rows)]
        # Missing cities would change the mix of the sample, so a partial
        # result is not saved and an existing file is kept.
        if incomplete:
            return CategoryOutcome.failed(f"incomplete ({'; '.join(incomplete)}); "
                                          f"{len(result)} hotel prices collected, not saved")
        if result:
            return CategoryOutcome(SUCCESS, result, f"{len(result)} hotel prices in {priced_cities} cities, {stay}")
        return CategoryOutcome(EMPTY, [], f"no acceptable offers in {searched} cities ({stay})")

    # Dormitories -------------------------------------------------------------

    def _dormitories(self, category: Category, module, client) -> CategoryOutcome:
        sources = [DormSource.from_adapter(raw) for raw in getattr(module, "SOURCES", [])]
        if not sources:
            return CategoryOutcome.failed("no sources configured in adapter.py")
        current = current_academic_start(self.run_date)
        rows: list[tuple[str, Decimal]] = []
        problems: list[str] = []   # pages that could not be read: the result is incomplete
        outdated: list[str] = []   # pages read but not used: a standing rule, not a failure
        used = 0
        for source in sources:
            prefix = f"[{category.code}] {source.university}"
            try:
                page = client.get(source.url)
                fees = parse_fees(source, page)
            except SourceBlockedError as error:
                problems.append(f"{source.university}: access refused")
                self.log(f"{prefix}: access refused, not retried: {error}")
                continue
            except _PAGE_ERRORS as error:
                problems.append(f"{source.university}: {type(error).__name__}: {error}")
                self.log(f"{prefix}: failed ({type(error).__name__}: {error})")
                continue
            year = academic_year(page)
            if not fees:
                problems.append(f"{source.university}: no fee table found")
                self.log(f"{prefix}: no fee table found on {source.ref}")
                continue
            # A table for an earlier year means the page has not been updated;
            # its fees would understate the current price.
            if year is None or int(year[:4]) not in (current, current + 1):
                outdated.append(f"{source.university}: fee table for {year or 'an unstated year'}")
                self.log(f"{prefix}: fee table is for {year or 'an unstated year'}, not "
                         f"{current}-{current + 1}; not used")
                result = "outdated_table"
            else:
                result = "kept"
                used += 1
                self.log(f"{prefix}: {len(fees)} fees ({year})")
            for fee in fees:
                price = monthly(fee.fee, source)
                if result == "kept":
                    rows.append((dorm_label(source, fee, year), price))
                self._audit.append({"category_code": category.code, "source": source.university,
                                    "place": fee.dorm, "item": fee.room, "published_price": fee.fee_text,
                                    "price": price, "result": result})
        note = f"; not used ({'; '.join(outdated)})" if outdated else ""
        result = [ResultRow.for_category(category, text, price) for text, price in _unique_labels(rows)]
        # A missing university would change the mix of the sample, so a
        # partial result is not saved and an existing file is kept.
        if problems:
            return CategoryOutcome.failed(f"incomplete ({'; '.join(problems)}); "
                                          f"{len(result)} fees collected, not saved{note}")
        if result:
            return CategoryOutcome(SUCCESS, result, f"{len(result)} fees from {used} universities{note}")
        return CategoryOutcome.failed("no dormitory fees collected" + note)

    def _write_audit(self) -> None:
        """Every hotel and fee read and what happened to it. UTF-8 with a BOM
        so spreadsheet programs show Turkish letters; not a result file."""
        self.audit_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.audit_path, "w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, AUDIT_FIELDS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(self._audit)
        self.log(f"[audit] {len(self._audit)} accommodation items written to {self.audit_path}")
