"""Assign menu items to CPI subcategories using the per-category adapters.

Each adapter (Code/<category folders>/adapter.py) lists regular expressions
over *folded* text (lowercase, Turkish accents removed: "çorba" -> "corba"):

  NAME             the product name identifies the category ("Mercimek Çorbası")
  SECTION          the menu section does ("Kıymalı" listed under "PİDE")
  VENUE + VENUE_PRODUCT  the venue's specialty does ("Normal dürüm" at a
                   çiğ köfte shop)
  EXCLUDE          product names that must never match
  SECTION_EXCLUDE  menu sections that must never match
  ALLOW_BUNDLES    accept set menus/combos (only breakfast does)

Tiers are tried in order name -> venue -> section, only among categories for
the venue's service setting. Within a tier exactly one category must match;
two or more make the item ambiguous and it is left out. A product whose name
identifies a category of another setting (a hamburger on a full-service menu)
is not passed on to the section tier: its type is known and it is not a
target in this setting.
"""
from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from decimal import Decimal
import re
from types import ModuleType

from scraper_common.text import fold, tidy

from .venues import SETTINGS

# Set menus and combos price several items together; their price is not a
# price of the category's product. "&"/"+" join two products in one name.
BUNDLE = re.compile(r"\bmenu(?:su|leri|ler)?\b|\bkombo\b|\bcombo\b|\bkampanya|\bset(?:i)?\b|\+|&|\bikili\b")
# Add-ons and condiments sold on their own.
ADDON = re.compile(r"\bekstra\b|\bextra\b|\bilave\b|\bsos(?:u|lar)?\b|\bsauce\b|\bgarnitur|\btopping")
# Side dishes that menu sections often list among main products; they never
# enter a category through the section tier.
SIDE = re.compile(r"salata|\bmeze|patates|kizartma|\bcips\b|^ekmek$|^lavas$|bazlama|tursu|cacik|haydari|"
                  r"\bezme\b|\bsogan|tereyag|recel|^bal$|kaymak")
# "AYRAN 15₺" -> "AYRAN": some menus repeat the price inside the name.
_PRICE_SUFFIX = re.compile(r"\s*[-–:]?\s*\d{1,6}(?:[.,]\d{1,2})?\s*(?:₺|tl|try)\.?\s*$", re.I)

NAME_TIER, VENUE_TIER, SECTION_TIER = "name", "venue", "section"


def clean_product_name(name: str) -> str:
    cleaned = _PRICE_SUFFIX.sub("", tidy(name)).strip(" -–:")
    return cleaned or tidy(name)


@dataclass(frozen=True)
class MenuItem:
    venue_key: str
    venue_name: str
    venue_slug: str
    setting: str
    section: str
    product: str
    price: Decimal


@dataclass(frozen=True)
class Match:
    code: str | None
    tier: str = ""
    reason: str = ""   # matched, ambiguous, other_setting, addon, unmatched


def _compile(module: ModuleType, attribute: str) -> tuple[re.Pattern, ...]:
    patterns = getattr(module, attribute, ())
    if isinstance(patterns, str) or not isinstance(patterns, Iterable):
        raise TypeError(f"{attribute} must be a list of regular expressions")
    return tuple(re.compile(pattern) for pattern in patterns)


def _any(patterns: tuple[re.Pattern, ...], text: str) -> bool:
    return any(pattern.search(text) for pattern in patterns)


@dataclass(frozen=True)
class CategoryRule:
    code: str
    setting: str
    name: tuple[re.Pattern, ...]
    section: tuple[re.Pattern, ...] = ()
    exclude: tuple[re.Pattern, ...] = ()
    section_exclude: tuple[re.Pattern, ...] = ()
    venue: tuple[re.Pattern, ...] = ()
    venue_product: tuple[re.Pattern, ...] = ()
    allow_bundles: bool = False

    @classmethod
    def from_adapter(cls, module: ModuleType) -> "CategoryRule":
        setting = getattr(module, "SETTING", None)
        if setting not in SETTINGS:
            raise ValueError(f"adapter {module.CODE}: SETTING must be one of {SETTINGS}, got {setting!r}")
        rule = cls(code=module.CODE, setting=setting, name=_compile(module, "NAME"),
                   section=_compile(module, "SECTION"), exclude=_compile(module, "EXCLUDE"),
                   section_exclude=_compile(module, "SECTION_EXCLUDE"), venue=_compile(module, "VENUE"),
                   venue_product=_compile(module, "VENUE_PRODUCT"),
                   allow_bundles=bool(getattr(module, "ALLOW_BUNDLES", False)))
        if not rule.name:
            raise ValueError(f"adapter {module.CODE}: NAME needs at least one pattern")
        if bool(rule.venue) != bool(rule.venue_product):
            raise ValueError(f"adapter {module.CODE}: VENUE and VENUE_PRODUCT go together")
        return rule

    def excludes(self, name: str, section: str) -> bool:
        return (_any(self.exclude, name) or _any(self.section_exclude, section)
                or (not self.allow_bundles and bool(BUNDLE.search(name))))


def classify(item: MenuItem, rules: Iterable[CategoryRule]) -> Match:
    name, section = fold(item.product), fold(item.section)
    if ADDON.search(name):
        return Match(None, reason="addon")
    eligible = [rule for rule in rules if not rule.excludes(name, section)]

    named = [rule for rule in eligible if _any(rule.name, name)]
    same_setting = [rule for rule in named if rule.setting == item.setting]
    if same_setting:
        if len(same_setting) == 1:
            return Match(same_setting[0].code, NAME_TIER, "matched")
        return Match(None, NAME_TIER, "ambiguous")
    if named:
        return Match(None, NAME_TIER, "other_setting")

    local = [rule for rule in eligible if rule.setting == item.setting]
    venue_text = fold(" ".join((item.venue_name, item.venue_slug.replace("-", " ").replace("_", " "))))
    by_venue = [rule for rule in local if rule.venue and _any(rule.venue, venue_text)
                and _any(rule.venue_product, name)]
    if by_venue:
        if len(by_venue) == 1:
            return Match(by_venue[0].code, VENUE_TIER, "matched")
        return Match(None, VENUE_TIER, "ambiguous")

    if section and not SIDE.search(name):
        by_section = [rule for rule in local if _any(rule.section, section)]
        if len(by_section) == 1:
            return Match(by_section[0].code, SECTION_TIER, "matched")
        if by_section:
            return Match(None, SECTION_TIER, "ambiguous")
    return Match(None, reason="unmatched")
