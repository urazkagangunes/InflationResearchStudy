"""Köfteci Yusuf - menu prices from one fixed Yemeksepeti branch (İstanbul, Küçükçekmece (Sefaköy)).

Default menu category: Hot meals (full-service restaurants), 1111131. Each item is classified by what it is
(scraper_common/classification.py): drinks, desserts and soups get their own
codes; set menus, sides without a target code and add-ons are left out.
Grilled sucuk portions are classified as hot meals by their section "Sucuk".
Raw meat sold by weight ("Çiğ Ürünler") is left out.

Source: www.kofteciyusuf.com answers with an access check (Cloudflare), which is not bypassed.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Köfteci Yusuf"
URL = "https://www.yemeksepeti.com/restaurant/u1kt/kofteci-yusuf-u1kt"
SECTION_CODES = {
    r"^sucuk$|^kofte": "1111131",
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="kofteci yusuf", section_codes=SECTION_CODES)
