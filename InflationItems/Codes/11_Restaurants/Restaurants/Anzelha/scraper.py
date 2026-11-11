"""Anzelha - menu prices from one fixed Yemeksepeti branch (Ankara, Etimesgut: "Anzelha Sofrası").

Added 11 November 2026. Unlike the other chains this branch is in Ankara:
every Anzelha branch on Yemeksepeti is in Ankara (owner's decision, 11
November 2026). Default menu category: Kebabs (full-service restaurants),
1111132. Each item is classified by what it is
(scraper_common/classification.py): kebabs, döner and İskender 1111132,
pide 1111133, grilled köfte, chops and chicken 1111131, soup, desserts,
ayran and cold drinks their own codes. Skewers named without "kebap" (Kuzu
Şiş, Ciğer Şiş, Çöp Şiş) are kebabs by their section "Izgaralar"; tray
kebabs ("Halep Tepsi") by their section "Tepsi Ürünleri".

Left out: lahmacun and dürüm (no target code), set menus ("Lahmacun
Menüleri"), names that fit two codes ("Pilav Üstü Et Döner", "Et Döner
Burger"), and "Eko Alinazik Kuşbaşı", which the shared raw-meat rule
("kuşbaşı") catches.

Source: the chain's own website was not checked for prices (11 November 2026).
Yemeksepeti is used instead (scraper_common/yemeksepeti.py). Prices differ
between branches, so the same branch is read on every run; if it closes,
choose another branch of the chain and note the change in COLLECTION_NOTES.md.
"""
from scraper_common.yemeksepeti import collect_branch

BRAND = "Anzelha"
URL = "https://www.yemeksepeti.com/restaurant/e7xf/anzelha-sofrasi-e7xf"
SECTION_CODES = {
    r"^kebaplar$|^izgaralar$|^tepsi urunleri$": "1111132",
    r"tatli": "1111144",
    r"icecek": "1111153",
}


def collect(context):
    return collect_branch(context, brand=BRAND, url=URL, expect="anzelha", section_codes=SECTION_CODES)
