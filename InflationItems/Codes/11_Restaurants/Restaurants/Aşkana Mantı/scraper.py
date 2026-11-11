"""Aşkana Mantı - menu prices from one fixed Yemeksepeti branch (İstanbul, Sarıyer (Maslak)).

Added 11 November 2026. Default menu category: Hot meals (full-service
restaurants), 1111131. Each item is classified by what it is
(scraper_common/classification.py): mantı, grilled köfte, schnitzel and
grilled chicken are hot meals; soup, desserts, ayran and cold drinks get
their own codes. Uncooked mantı sold for cooking at home ("Mantı
(Pişirilmemiş)") is left out, as are starters (börek, içli köfte), olive-oil
dishes and salads, which have no target code.

Source: the chain's own website was not checked for prices (11 November 2026).
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Aşkana Mantı"
URL = "https://www.yemeksepeti.com/restaurant/siu3/askana-manti-siu3"
SECTION_CODES = {
    r"^mantilar$": "1111131",
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="askana", section_codes=SECTION_CODES)
