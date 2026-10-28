"""Tavuk Dünyası - menu prices from one fixed Yemeksepeti branch (İstanbul, Pendik (Kurtköy)).

Default menu category: Hot meals (full-service restaurants), 1111131. Each item is classified by what it is
(scraper_common/classification.py): drinks, desserts and soups get their own
codes; set menus, sides without a target code and add-ons are left out.
Chicken and köfte plates ("Kendini Beğenmiş Tavuk") are classified as hot meals by
their sections "Beyaz Etler" and "Köfteler". Starters and salads have no target code.

Source: Its ordering site (onlinesiparis.tavukdunyasi.com) loads the menu with JavaScript.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Tavuk Dünyası"
URL = "https://www.yemeksepeti.com/restaurant/t4ng/tavuk-dunyasi-t4ng"
SECTION_CODES = {
    r"beyaz etler|kofteler|ana yemek": "1111131",
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="tavuk dunyasi", section_codes=SECTION_CODES)
