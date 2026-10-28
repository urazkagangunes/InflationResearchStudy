"""Simit Sarayı - menu prices from one fixed Yemeksepeti branch (İstanbul, Fatih (Mesihpaşa)).

Collected as a normal restaurant (owner's decision, 28 October 2026). Canteen
codes stay deferred, with one approved exception: plain simit, and only an
item named exactly "Simit", gets Simit (canteens) 1112113, the README's
default for Simit Sarayı. Filled or sweet simits (Kaşarlı Dopdolu Simit,
Çoko Simit) and packaged simit are not plain simit. Its other items get
their own codes (scraper_common/classification.py): simit sandwiches and
other sandwiches 1111135, cakes and desserts 1111144, tea and coffee
1111152, cold drinks 1111153. Börek, croissants, wraps and breakfast
condiments have no target code and are left out.

Source: www.simitsarayi.com lists its products without prices.
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Simit Sarayı"
URL = "https://www.yemeksepeti.com/restaurant/has6/simit-sarayi-has6"
# The approved exception: these codes are allowed for this provider only.
EXTRA_CODES = {"1112113"}
# Full product name (folded; a size in brackets allowed) -> code.
NAME_CODES = {
    r"simit(?: \(.*\))?": "1112113",
}
SECTION_CODES = {
    r"sandvic": "1111135",
    r"^pastalar$|tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="simit sarayi", section_codes=SECTION_CODES,
                          name_codes=NAME_CODES, extra_codes=EXTRA_CODES)
