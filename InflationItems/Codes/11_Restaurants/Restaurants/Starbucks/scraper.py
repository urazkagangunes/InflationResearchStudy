"""Starbucks - menu prices from one fixed Yemeksepeti branch (İstanbul, Şişli (Esentepe)).

Default menu category: Hot beverages (full-service restaurants), 1111152. Each item is classified by what it is
(scraper_common/classification.py): drinks, desserts and soups get their own
codes; set menus, sides without a target code and add-ons are left out.
Iced and blended drinks are cold beverages (1111153). Coffee beans, capsules
and mugs sold for home use are left out.

Source: www.starbucks.com.tr lists its menu without prices.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Starbucks"
URL = "https://www.yemeksepeti.com/restaurant/e9hs/starbucks-coffee-e9hs"
# None: drinks, sandwiches and cakes are named as such; the snack sections
# also hold nuts, gum and protein bars, which have no target code.
SECTION_CODES = {}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="starbucks", section_codes=SECTION_CODES)
