"""Breakfast (full-service restaurants) - CPI 1111148.

Breakfast on full-service menus: breakfast plates and spreads (serpme,
kahvaltı tabağı, brunch), egg dishes (menemen, omlet, sahanda yumurta), and
items in a breakfast section. Breakfast is the one category where set menus
are accepted, since a breakfast is itself a set. Drinks listed in a breakfast
section are classified by their own name (tea stays a hot beverage); toast,
sandwiches and other meals in a breakfast section are excluded.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111148"
SETTING = "full_service"
ALLOW_BUNDLES = True

NAME = [r"kahvalti", r"breakfast", r"brunch", r"\bmenemen\b", r"\bomlet", r"\bomelet", r"sahanda", r"\byumurta\b", r"\bpisi\b"]
SECTION = [r"kahvalt", r"breakfast", r"brunch"]
EXCLUDE = [
    r"\btost", r"sandvic|sandwich", r"burger", r"pizz", r"\bpide\b", r"keba[bp]", r"\bdoner\b",
    r"durum|\bwrap\b", r"salata", r"makarna",
]
