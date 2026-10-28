"""Oses Çiğ Köfte - menu prices from one fixed Yemeksepeti branch (İstanbul, Gaziosmanpaşa (Pazariçi)).

Default menu category: Çiğ köfte (limited-service restaurants), 1111207. Each item is classified by what it is
(scraper_common/classification.py): drinks, desserts and soups get their own
codes; set menus, sides without a target code and add-ons are left out.

Source: www.oses.com.tr lists its products without prices.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Oses Çiğ Köfte"
URL = "https://www.yemeksepeti.com/restaurant/rb37/oses-cig-kofte-rb37"
SECTION_CODES = {
    r"cig kofte|durumler": "1111207",
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="oses", section_codes=SECTION_CODES)
