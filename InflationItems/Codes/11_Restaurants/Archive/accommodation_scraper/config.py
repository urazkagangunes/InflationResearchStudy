"""Accommodation scraper configuration. See Code/COLLECTION_NOTES.md for the reasoning.

Hotels: Enuygun (enuygun.com) hotel search, the same request its search page
makes. Cities are listed in the hotel category's adapter.py. Every run prices
the same kind of stay: a room for ``adults`` adults and no children,
``nights`` nights, checking in ``checkin_offset_days`` days after the run date.
Currency: TRY. Price basis: the cheapest offer per hotel for a private room,
taxes included as displayed, divided by the number of nights.

Dormitories: official fee tables published by universities, listed in each
dormitory category's adapter.py. Price basis: fee per person per month, TRY.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AccommodationConfig:
    # Seconds between consecutive requests (all hosts share one queue).
    request_delay: float = 5.0
    # Hotel searches query many providers and can take tens of seconds.
    request_timeout: float = 90.0

    # The stay priced in every run.
    checkin_offset_days: int = 30
    nights: int = 1
    adults: int = 2

    # Hotels requested per city: one results page, ordered by Enuygun's
    # relevance ranking (sales, popularity, reviews), so runs mostly revisit
    # the same well-known hotels instead of the cheapest pensions.
    hotels_per_city: int = 50
    hotel_sorting: int = 2   # 0 price ascending, 1 price descending, 2 relevance, 3 rating

    # Further requests for a city whose first answer has no hotels yet
    # (Enuygun collects offers from several providers).
    hotel_search_polls: int = 2

    # None = every city in the hotel adapter.
    max_cities: int | None = None

    @classmethod
    def quick(cls) -> "AccommodationConfig":
        """A small sample to check that everything works (about a minute)."""
        return cls(hotels_per_city=20, max_cities=2)
