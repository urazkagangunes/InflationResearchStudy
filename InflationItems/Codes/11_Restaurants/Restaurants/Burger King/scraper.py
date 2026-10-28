"""Burger King - menu prices from one fixed Yemeksepeti branch (İstanbul, Şişli).

Default menu category: Hamburger (limited-service restaurants), 1111237. Each item is classified by what it is
(scraper_common/classification.py): drinks, desserts and soups get their own
codes; set menus, sides without a target code and add-ons are left out.
Burgers named without the word (Whopper, Big King, Chicken Royale) are
classified by their section "Burgerler".

Source: www.burgerking.com.tr lists its products without prices.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Burger King"
URL = "https://www.yemeksepeti.com/restaurant/r1m8/burger-king-r1m8"
SECTION_CODES = {
    r"^burgerler$": "1111237",
    r"tatli|dondurma": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="burger king", section_codes=SECTION_CODES)
