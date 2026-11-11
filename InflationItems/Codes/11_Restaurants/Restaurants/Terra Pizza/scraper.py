"""Terra Pizza - menu prices from one fixed Yemeksepeti branch (İstanbul, Sancaktepe).

Added 11 November 2026. Default menu category: Pizza (limited-service
restaurants), 1111231. Each item is classified by what it is
(scraper_common/classification.py): drinks and desserts get their own
codes; set menus and add-ons are left out.

Every item in the pizza sections ("Küçük/Orta/Büyük Pizzalar") is a pizza,
whatever its name: they are named without the word ("Margarita (Orta)"),
and "Kumru" is a pizza, not a sandwich. "Efsane 5'li" is a five-topping
pizza, not a set of five, so it is named in NAME_CODES. "Gel Beraber Olsun"
(two pizzas at one price) and "Çıtır Lezzetler" (fries, chicken bites,
garlic bread, a pizza slice) are left out, as Little Caesars' extras are.

Source: the chain's own website was not checked for prices (11 November
2026). Yemeksepeti is used, as for the other chains
(scraper_common/yemeksepeti.py). Prices differ between branches, so the same branch is read on every run; if it closes, choose another branch
of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Terra Pizza"
URL = "https://www.yemeksepeti.com/restaurant/xdjm/terra-pizza-xdjm"
NAME_CODES = {
    r"efsane 5'li \((?:kucuk|orta|buyuk)\)": "1111231",
}
SECTION_OVERRIDES = {
    r"^(?:kucuk|orta|buyuk) pizzalar": "1111231",
    r"gel beraber olsun|citir lezzetler": None,
}
SECTION_CODES = {
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="terra pizza", section_codes=SECTION_CODES,
                          name_codes=NAME_CODES, section_overrides=SECTION_OVERRIDES)
