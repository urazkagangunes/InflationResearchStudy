"""Every hotel a booking site offers in one city (see enuygun.py for the site).

Hotels are grouped by booking site, then city: ``Hotels/<site>/<city>/``.
Each city's scraper collects the hotels that site lists for the city, not a
hand-picked set of properties.

Every city is priced on the same basis (``StayConfig``): a private room for 2
adults and no children, 1 night, checking in 30 days after the run date,
total price with taxes included as the site displays it, in TRY.

Enuygun's search answers per city. Its list is read in Enuygun's relevance
order (sales, popularity, reviews), ``results_per_page`` hotels a page, until
a page comes back short (the whole list was read) or ``max_pages`` pages have
been read. Each hotel gives one row: its cheapest acceptable offer, with
room, board and terms in ``product_name``. Hostels, campsites, villas and
bungalows, and shared rooms, are left out.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from datetime import timedelta
from decimal import Decimal
import re
from statistics import median

from .classification import HOTEL_CODE
from .enuygun import choose_offer, search_hotels
from .http import FetchError, SourceBlockedError
from .output import Outcome, ResultRow

# Patterns run on folded text: lowercase, Turkish accents removed.
# Room type and board text of an offer: shared rooms are not hotel rooms.
ROOM_EXCLUDE = [re.compile(r"paylasim|shared|dormitory|\bdorm\b|yatakhane|karma (?:oda|yatak)|ranza|bunk|"
                           r"farkli misafir")]
# Enuygun's property types ("Otel", "Pansiyon", "Apart Otel", ...).
PROPERTY_EXCLUDE = [re.compile(r"hostel|\bkamp|camping|glamping|villa|bungalov|bungalow|cadir|\btent\b|"
                               r"karavan|tiny house")]
# Hotel names.
NAME_EXCLUDE = [re.compile(r"\bhostel")]
RELEVANCE = 2


@dataclass(frozen=True)
class StayConfig:
    checkin_offset_days: int = 30
    nights: int = 1
    adults: int = 2
    results_per_page: int = 100
    max_pages: int = 5          # at most 500 hotels a city, in relevance order
    search_polls: int = 2       # further requests while Enuygun is still collecting offers


STAY = StayConfig()


def collect_city(context, *, city: str, region_id: int, stay: StayConfig = STAY) -> Outcome:
    """``city``: the city as written in product_name; ``region_id``: Enuygun's
    province region (www.enuygun.com/otel/autocomplete?term=ankara)."""
    checkin = context.run_date + timedelta(days=stay.checkin_offset_days)
    checkout = checkin + timedelta(days=stay.nights)
    basis = f"check-in {checkin:%Y-%m-%d}, {stay.nights} night(s), {stay.adults} adults"
    seen: set[str] = set()
    rows: list[ResultRow] = []
    reasons: Counter = Counter()
    complete = False
    for page in range(1, stay.max_pages + 1):
        try:
            hotels = search_hotels(context.client, region_id, checkin, checkout, adults=stay.adults,
                                   limit=stay.results_per_page, sorting=RELEVANCE, polls=stay.search_polls,
                                   page=page)
        except SourceBlockedError as error:
            return Outcome.failed(f"Enuygun refused access on page {page}, not retried: {error}")
        except (FetchError, ValueError, KeyError, TypeError) as error:
            return Outcome.failed(f"Enuygun search failed on page {page}: {type(error).__name__}: {error}")
        for hotel in hotels:
            hotel_id = str((hotel.get("data") or {}).get("id") or hotel.get("id") or "")
            if hotel_id in seen:
                # The ranking can shift between pages; a hotel is priced once.
                reasons["listed_twice"] += 1
                continue
            seen.add(hotel_id)
            offer, reason = choose_offer(hotel, city, checkin, nights=stay.nights, adults=stay.adults,
                                         room_exclude=ROOM_EXCLUDE, property_exclude=PROPERTY_EXCLUDE,
                                         name_exclude=NAME_EXCLUDE)
            reasons[reason] += 1
            context.note(item=(hotel.get("data") or {}).get("name") or hotel_id,
                         price=offer.nightly if offer else "", code=HOTEL_CODE if offer else "", result=reason)
            if offer is not None:
                rows.append(ResultRow(offer.label(observation_date=context.run_date) + " | taxes included", offer.nightly, HOTEL_CODE))
        if len(hotels) < stay.results_per_page:
            complete = True
            break
    kept = reasons.pop("kept", 0)
    left = ", ".join(f"{k} {v}" for k, v in sorted(reasons.items()))
    extent = "whole list" if complete else f"first {stay.max_pages * stay.results_per_page} by relevance"
    context.log(f"[{city}] {kept} hotels priced of {len(seen)} listed ({extent}, {basis})"
                + (f"; left out: {left}" if left else ""))
    middle = (median(row.price for row in rows) if rows else Decimal(0)).quantize(Decimal("0.01"))
    return Outcome.from_rows(rows, f"{len(rows)} hotels ({extent}), median {middle} TL a night, {basis}",
                             f"no hotel with an acceptable offer for {basis}" + (f" ({left})" if left else ""))
