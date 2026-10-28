"""McDonald's - menu prices from one fixed Yemeksepeti branch (İstanbul, Acıbadem).

Default menu category: Hamburger (limited-service restaurants), 1111237. Each item is classified by what it is
(scraper_common/classification.py): drinks, desserts and soups get their own
codes; set menus, sides without a target code and add-ons are left out.
Burgers named without the word (Big Mac, McChicken, Quarter Pounder) are
classified by their section "Tek Ürünler" (single items), which lists only burgers.

Source: www.mcdonalds.com.tr shows no prices, and its ordering site (siparis.mcdonalds.com.tr)
forbids all crawling in robots.txt.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "McDonald's"
URL = "https://www.yemeksepeti.com/restaurant/q65k/mcdonalds-q65k"
SECTION_CODES = {
    r"^tek urunler$": "1111237",
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="mcdonald", section_codes=SECTION_CODES)
