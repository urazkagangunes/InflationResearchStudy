"""Little Caesars - menu prices from one fixed Yemeksepeti branch (İstanbul, Kağıthane (Sultan Selim)).

Replaces Pizza Hut (28 October 2026), which has no restaurants in Türkiye.
Default menu category: Pizza (limited-service restaurants), 1111231. Each item
is classified by what it is (scraper_common/classification.py): drinks and
desserts get their own codes; set menus and add-ons are left out.

Every item in the pizza sections ("Küçük/Orta/Büyük Boy Pizzalar") is a
pizza, whatever its name: most are named without the word (Piknik,
Sucukbol), and "Yanar Döner" is a pizza, not a kebab. The "Ekstra Lezzetler"
section (breads, fries, chicken bites, a döner snack) is left out; none of
its items fits a target code clearly.

Source: www.littlecaesars.com.tr redirects every page to /maintenance
(checked 28 October 2026). Yemeksepeti is used instead
(scraper_common/yemeksepeti.py). Prices differ between branches, so the same
branch is read on every run; if it closes, choose another branch of the
chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Little Caesars"
URL = "https://www.yemeksepeti.com/restaurant/jcjd/little-caesars-pizza-jcjd"
SECTION_OVERRIDES = {
    r"boy pizzalar": "1111231",
    r"ekstra lezzetler": None,
}
SECTION_CODES = {
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="little caesars", section_codes=SECTION_CODES,
                          section_overrides=SECTION_OVERRIDES)
