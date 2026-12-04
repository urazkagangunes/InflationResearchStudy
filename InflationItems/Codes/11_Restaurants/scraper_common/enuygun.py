"""Hotel offers from Enuygun (www.enuygun.com/otel), a Turkish travel site.

Enuygun's own search page sends the stay to ``/otel/search-core/search`` and
renders the JSON answer: one entry per hotel with its cheapest offer for the
requested room. The scraper sends the same anonymous request. robots.txt
allows /otel/search-core/; no login, token or cookie is used.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
import json
import re

from .text import fold, tidy

SEARCH_URL = "https://www.enuygun.com/otel/search-core/search"
SEARCH_HEADERS = {"Accept": "application/json, text/plain, */*", "Accept-Language": "tr", "X-App-Market": "TR"}
CENT = Decimal("0.01")


@dataclass(frozen=True)
class HotelOffer:
    hotel_id: str
    hotel: str
    city: str
    slug: str
    room: str
    board: str
    refundable: bool
    total: Decimal          # TRY for the whole stay, taxes included as displayed
    checkin: date
    nights: int
    adults: int

    @property
    def nightly(self) -> Decimal:
        return (self.total / self.nights).quantize(CENT)

    @property
    def ref(self) -> str:
        return f"enuygun.com/otel/detay/{self.slug}/"

    def label(self, *, observation_date: date) -> str:
        nights = f"{self.nights} night" + ("s" if self.nights != 1 else "")
        terms = "refundable" if self.refundable else "non-refundable"
        return (f"{self.hotel} | {self.city} | {self.room} | {self.board}, {terms} | "
                f"check-in +{(self.checkin - observation_date).days} days, {nights}, {self.adults} adults | {self.ref}")


def search_payload(region_id: int, checkin: date, checkout: date, *, adults: int, limit: int, sorting: int,
                   request_id: str | None = None, page: int = 1) -> dict:
    payload = {
        "checkInDate": f"{checkin:%d.%m.%Y}", "checkOutDate": f"{checkout:%d.%m.%Y}",
        "rooms": [{"adults": adults, "children": []}],
        "locale": "tr_TR", "currency": "TRY", "nationality": "tr",
        "pagination": {"page": page, "limit": limit}, "sortingAlgorithm": sorting,
        "filters": {"region": [region_id]},
    }
    if request_id:
        payload["requestId"] = payload["funnelId"] = request_id
    return payload


def search_hotels(client, region_id: int, checkin: date, checkout: date, *, adults: int, limit: int,
                  sorting: int, polls: int, page: int = 1) -> list[dict]:
    """Hotels for one region and stay. Raises ValueError for an unusable answer."""
    request_id = None
    for _ in range(polls + 1):
        payload = search_payload(region_id, checkin, checkout, adults=adults, limit=limit, sorting=sorting,
                                 request_id=request_id, page=page)
        data = json.loads(client.post_json(SEARCH_URL, payload, SEARCH_HEADERS))
        if not isinstance(data, dict) or data.get("status") is False:
            raise ValueError(f"search not accepted: {str(data)[:200]}")
        hotels = data.get("hotels") or []
        if hotels:
            currency = data.get("displayCurrency")
            if currency not in (None, "TRY"):
                raise ValueError(f"prices returned in {currency}, not TRY")
            asked = (data.get("parameters") or {}).get("checkInDate")
            if asked and asked != checkin.isoformat():
                raise ValueError(f"search answered for check-in {asked}, not {checkin.isoformat()}")
            return hotels
        request_id = data.get("requestId")
        if not request_id:
            break
    return []


def _amount(offer: dict) -> Decimal | None:
    total = ((offer.get("tryPrice") or {}).get("total") or {})
    if total.get("currency") != "TRY":
        return None
    try:
        value = Decimal(str(total.get("amount")))
    except (InvalidOperation, ValueError):
        return None
    return value if value.is_finite() and value > 0 else None


def _offer_problem(offer: dict, room_text: str, adults: int, room_exclude: list[re.Pattern]) -> str | None:
    if offer.get("saleable") is False:
        return "not_saleable"
    if offer.get("isMemberOnlyDeal"):
        return "member_only_price"
    if offer.get("accommodationIsIncluded") is False:
        return "no_accommodation"
    if offer.get("adultCount") != adults or offer.get("childrenCount") not in (0, None):
        return "other_occupancy"
    if _amount(offer) is None:
        return "no_try_price"
    if any(pattern.search(room_text) for pattern in room_exclude):
        return "shared_room"
    return None


def choose_offer(hotel: dict, city: str, checkin: date, *, nights: int, adults: int,
                 room_exclude: list[re.Pattern], property_exclude: list[re.Pattern],
                 name_exclude: list[re.Pattern]) -> tuple[HotelOffer | None, str]:
    """The hotel's cheapest acceptable offer, or None with the reason."""
    data = hotel.get("data") or {}
    name = tidy(data.get("name"))
    slug = tidy(data.get("slug"))
    if not name or not slug:
        return None, "incomplete_hotel"
    country = (((data.get("address") or {}).get("country")) or {}).get("code")
    if country != "TR":
        return None, "outside_turkey"
    property_types = fold(" ".join(tidy(t.get("name")) for t in data.get("facility_types") or []))
    if any(pattern.search(property_types) for pattern in property_exclude):
        return None, "property_type"
    if any(pattern.search(fold(name)) for pattern in name_exclude):
        return None, "property_type"
    offers, problems = acceptable_offers(hotel, city, checkin, nights=nights, adults=adults, room_exclude=room_exclude)
    if not offers:
        return None, problems.most_common(1)[0][0] if problems else "no_offer"
    return min(offers, key=lambda offer: offer.total), "kept"


def acceptable_offers(hotel: dict, city: str, checkin: date, *, nights: int, adults: int,
                      room_exclude: list[re.Pattern]) -> tuple[list[HotelOffer], Counter]:
    """Every offer of the hotel that passes the checks, and why the others did not."""
    data = hotel.get("data") or {}
    name = tidy(data.get("name"))
    slug = tidy(data.get("slug"))
    offers, problems = [], Counter()
    for room in hotel.get("rooms") or []:
        room_name = tidy((room.get("type") or {}).get("name")).rstrip(" ,")
        for offer in room.get("offers") or []:
            board = tidy((offer.get("concept") or {}).get("description"))
            problem = _offer_problem(offer, fold(f"{room_name} {board}"), adults, room_exclude)
            if problem:
                problems[problem] += 1
                continue
            offers.append(HotelOffer(str(data.get("id") or hotel.get("id") or ""), name, city, slug,
                                     room_name or "room", board or "board not stated",
                                     bool(offer.get("isRefundable")), _amount(offer), checkin, nights, adults))
    return offers, problems
