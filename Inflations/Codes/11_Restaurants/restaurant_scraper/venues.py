"""Service setting of a venue, decided from its published name and menu address.

A CPI subcategory fixes both the product and the setting it is bought in:
"Pizza (limited-service restaurants)" is pizza from a fast-food style
business, not pizza from a full-service restaurant. Menus carry no explicit
service-model field, so the setting is inferred from what the business calls
itself:

* canteen  - kantin, yemekhane, kafeterya, cafeteria, social facilities. Only
  educational canteens are a CPI target (11121) and no canteen source is
  configured yet, so these venues contribute to no category.
* limited_service - çiğ köfte, burger, pizza, döner, büfe, fast food,
  kokoreç, tantuni, tost/simit shops, take-away/express businesses.
* retail - butchers, delicatessens, markets, greengrocers and nut shops that
  publish a price list (raw meat per kg, fruit), unless the name also says
  restaurant/café/burger/... They contribute to no category.
* full_service - every other restaurant, lokanta, café, bistro, pastane.
"""
from __future__ import annotations

import re

from scraper_common.text import fold

FULL_SERVICE = "full_service"
LIMITED_SERVICE = "limited_service"
CANTEEN = "canteen"
RETAIL = "retail"
SETTINGS = (FULL_SERVICE, LIMITED_SERVICE, CANTEEN)   # settings a CPI target can have

# Patterns run on folded text where "-" and "_" are spaces; slugs such as
# "Osescigkofte" have no separators, so the key words are not word-bounded.
_CANTEEN = re.compile(r"kantin|canteen|yemekhane|kafeterya|cafeteria|sosyal tesis|orduevi|ogretmenevi|\blokal\b")
# The limited-service businesses that sell this project's three targets.
LIMITED_TARGET_SPECIALTY = re.compile(r"cig ?kofte|burger|pizz")
_LIMITED_OTHER = re.compile(r"fast ?food|doner|bufe|kokorec|tantuni|tostcu|tost ?evi|\btost\b|simit|"
                            r"kumpir|gel ?al|take ?away|express|ekspres|durum")
_RETAIL = re.compile(r"sarkuteri|kasap|\bkasabi|\bmarket|\bmanav|bakkal|kuruyemis")
_FOOD_SERVICE = re.compile(r"restoran|restaurant|restorant|lokanta|cafe|kafe|bistro|burger|pizz|kebap|kebab|"
                           r"izgara|grill|ocakbasi|steak|doner|kofte|mutfak|kitchen|yemek")
_FULL_SERVICE_RESTAURANT = re.compile(
    r"lokanta|restoran|restaurant|restorant|kebap|kebab|ocakbasi|pide|corba|iskender|kofte|balik|"
    r"mangal|sofra|mutfak|kitchen|bistro|meyhane|yemek|kahvalti|brasserie|grill|izgara|etli ?ekmek"
)


def _text(*parts: str) -> str:
    return fold(" ".join(part.replace("-", " ").replace("_", " ") for part in parts if part))


def venue_setting(name: str, slug: str = "") -> str:
    text = _text(name, slug)
    if _CANTEEN.search(text):
        return CANTEEN
    if _RETAIL.search(text) and not _FOOD_SERVICE.search(text):
        return RETAIL
    if LIMITED_TARGET_SPECIALTY.search(text) or _LIMITED_OTHER.search(text):
        return LIMITED_SERVICE
    return FULL_SERVICE


def is_limited_target_specialty(name: str, slug: str = "") -> bool:
    return bool(LIMITED_TARGET_SPECIALTY.search(_text(name, slug)))


def looks_like_restaurant(name: str, slug: str = "") -> bool:
    """Name suggests a meal restaurant rather than a café (for menu sampling)."""
    return bool(_FULL_SERVICE_RESTAURANT.search(_text(name, slug)))
