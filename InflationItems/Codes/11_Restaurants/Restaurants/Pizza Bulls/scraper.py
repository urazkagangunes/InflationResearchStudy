"""Pizza Bulls - menu prices from one fixed Yemeksepeti branch (İstanbul, Tuzla (Aydınlı)).

Added 11 November 2026. Default menu category: Pizza (limited-service
restaurants), 1111231. Each item is classified by what it is
(scraper_common/classification.py): drinks and desserts get their own
codes; set menus and add-ons are left out. Every pizza is named with the
word ("Pizza Houston (Orta)"), so no section rule is needed for them.

Single pizzas listed under "İndirimli Menüler" are discount offers and are
left out with that section. "Yan Ürünler" (cheese bread, fries, chicken
pieces) is left out, as Little Caesars' extras are.

Source: the chain's own website was not checked for prices (11 November
2026). Yemeksepeti is used, as for the other chains (scraper_common/yemeksepeti.py).
Prices differ between branches, so the same branch is read on every run;
if it closes, choose another branch of the chain and note the change in
COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Pizza Bulls"
URL = "https://www.yemeksepeti.com/restaurant/k328/pizza-bulls"
SECTION_OVERRIDES = {
    r"^yan urunler$": None,
}
SECTION_CODES = {
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="pizza bulls", section_codes=SECTION_CODES,
                          section_overrides=SECTION_OVERRIDES)
