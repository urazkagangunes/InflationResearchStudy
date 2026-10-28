"""Detect abandoned menus that still show prices from years ago.

QR-menu pages stay online after a business stops updating them, and neither
platform publishes when a price was last changed. Prices of such menus would
bias an inflation measure downwards, so each venue is checked against the
other venues of the same run using standard items that many menus sell under
the same plain name: drinks (tea, Turkish coffee, ayran, cola, water, ...)
and common dishes (menemen, lahmacun, kıymalı pide, karışık tost, Adana
kebap, cheeseburger, margarita pizza, sütlaç, ...).

For every standard item with enough venues, the run median is computed. A
venue's ratio is the median of (its price / run median) over its standard
items. A venue below ``stale_price_ratio`` (default 0.35) is excluded whole:
a 2021 menu with tea at 2.50 TL against a 30 TL median has a ratio of 0.08,
while a modest tea house charging 15 TL is at 0.5. Venues with too few
standard items cannot be assessed and are kept.
"""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass, field
from decimal import Decimal
import re
from statistics import median

# Items sold under the same plain name by many kinds of venue, so that cafés,
# lokantas, breakfast places and fast-food shops can each be compared. The
# whole folded name must match, so "Kaşarlı Sucuklu Tost" is not "kasarli tost".
STANDARD_ITEMS: dict[str, re.Pattern] = {key: re.compile(pattern) for key, pattern in {
    # drinks
    "cay": r"^(?:bardak |kucuk |ince belli |tavsan kani )?cay$",
    "turk kahvesi": r"^(?:sade |orta |sekerli )?turk kahvesi$",
    "ayran": r"^(?:kucuk |buyuk |sise |acik |yayik |kutu )?ayran$",
    "su": r"^(?:pet |sise |kucuk )?su(?: \(?(?:0[.,]5 ?lt?|50 ?cl|500 ?ml|33 ?cl|330 ?ml)\)?)?$",
    "soda": r"^(?:sade |maden )?soda$|^maden suyu$",
    "kola": r"^(?:kutu |sise )?(?:coca[ -]?cola|kola|cola|pepsi)(?: (?:zero|light|sekersiz|max))?"
            r"(?: \(?(?:33 ?cl|330 ?ml|kutu)\)?)?$",
    "fanta": r"^(?:kutu |sise )?fanta$",
    "sprite": r"^(?:kutu |sise )?sprite$",
    "americano": r"^americano$",
    "espresso": r"^(?:tek |single )?espresso$",
    "latte": r"^(?:caffe |cafe )?latte$",
    "cappuccino": r"^cap+uc+h?ino$",
    "limonata": r"^(?:ev yapimi )?limonata$",
    "salgam": r"^salgam(?: suyu)?$",
    # food
    "mercimek corbasi": r"^mercimek(?: corbasi)?$",
    "menemen": r"^(?:sade )?menemen$",
    "sahanda yumurta": r"^sahanda yumurta$",
    "sucuklu yumurta": r"^sucuklu yumurta$",
    "kahvalti tabagi": r"^kahvalti tabagi$",
    "patates kizartmasi": r"^(?:porsiyon |sade )?patates(?: kizartmasi)?$",
    "sigara boregi": r"^sigara boregi$",
    "coban salata": r"^coban salata(?:si)?$",
    "lahmacun": r"^lahmacun$",
    "kiymali pide": r"^kiymali(?: pide)?$",
    "kasarli pide": r"^kasarli(?: pide)?$",
    "karisik tost": r"^karisik tost$",
    "kasarli tost": r"^kasarli tost$",
    "adana kebap": r"^adana(?: kebap| kebab)?$",
    "izgara kofte": r"^izgara kofte$",
    "hamburger": r"^(?:klasik )?(?:ham)?burger$",
    "cheeseburger": r"^cheese ?burger$",
    "margarita pizza": r"^margh?erit+a(?: pizza)?$",
    "sutlac": r"^(?:firin )?sutlac$",
    "kunefe": r"^kunefe$",
}.items()}


def standard_item(folded_name: str) -> str | None:
    for key, pattern in STANDARD_ITEMS.items():
        if pattern.match(folded_name):
            return key
    return None


@dataclass
class StalenessResult:
    stale: dict[str, float] = field(default_factory=dict)   # venue key -> ratio
    assessed: int = 0
    unassessed: int = 0
    item_medians: dict[str, Decimal] = field(default_factory=dict)


def find_stale_venues(venue_items: dict[str, Iterable[tuple[str, Decimal]]], *, ratio_threshold: float,
                      min_venues_per_item: int, min_items_per_venue: int) -> StalenessResult:
    """``venue_items`` maps venue key -> (folded product name, price) pairs."""
    per_venue: dict[str, dict[str, Decimal]] = {}
    for venue, items in venue_items.items():
        prices: dict[str, list[Decimal]] = defaultdict(list)
        for name, price in items:
            key = standard_item(name)
            if key:
                prices[key].append(price)
        per_venue[venue] = {key: Decimal(median(values)) for key, values in prices.items()}

    by_item: dict[str, list[Decimal]] = defaultdict(list)
    for prices in per_venue.values():
        for key, price in prices.items():
            by_item[key].append(price)
    result = StalenessResult(item_medians={key: Decimal(median(values)) for key, values in by_item.items()
                                           if len(values) >= min_venues_per_item})

    for venue, prices in per_venue.items():
        ratios = [float(price / result.item_medians[key]) for key, price in prices.items()
                  if key in result.item_medians]
        if len(ratios) < min_items_per_venue:
            result.unassessed += 1
            continue
        result.assessed += 1
        venue_ratio = median(ratios)
        if venue_ratio < ratio_threshold:
            result.stale[venue] = round(venue_ratio, 3)
    return result
