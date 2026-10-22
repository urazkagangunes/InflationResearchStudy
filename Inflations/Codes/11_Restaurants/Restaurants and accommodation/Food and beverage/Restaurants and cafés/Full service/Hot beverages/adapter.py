"""Hot beverages (full-service restaurants) - CPI 1111152.

Hot drinks on full-service menus: tea (including herbal teas), Turkish and
espresso-based coffees, filter coffee, sahlep, hot chocolate, oralet, or
items in a hot-drink section. Iced/cold versions are cold beverages, coffees
with spirits (Irish coffee) are alcoholic; coffee desserts and packaged
coffee sold by weight are excluded.
Patterns run on folded text: lowercase, Turkish accents removed ("çay" -> "cay").
"""
CODE = "1111152"
SETTING = "full_service"

NAME = [
    r"\bcay(?:i|lar|lari)?\b", r"\btea\b", r"\bkahve(?:si|leri|ler)?\b", r"coffee", r"espres+o", r"americano",
    r"\blat+e(?:si)?\b", r"cap+uc+h?ino", r"mac+hiato", r"\bmoc(?:h|c)a\b", r"flat ?white", r"cortado",
    r"ristret+o", r"\blungo\b", r"\bfiltre\b", r"sahlep|\bsalep", r"sicak cikolata|hot chocolate",
    r"\boralet\b", r"ihlamur", r"nescafe", r"\bdibek\b", r"menengic", r"\bchai\b", r"\bkakao\b",
]
SECTION = [
    r"sicak icecek", r"sicak kahve", r"hot (?:drink|beverage|coffee)", r"\bkahveler\b", r"\bcaylar\b",
    r"turk kahve", r"dunya kahve", r"espresso", r"bitki cay", r"kahve cesit", r"\bcoffee",
]
EXCLUDE = [
    r"\bice\b|\biced\b|buzlu|soguk|frap+e|frap+uc+ino|frozen|cold ?brew|\bcool\b|milk ?shake|smoothie|affogato",
    r"\bkek\b|\bpasta\b|tatli|cookie|kurabiye|tiramisu|dondurma|ice ?cream|cheese ?cake|brownie",
    r"\b\d+ ?(?:gr|g|kg)\b",
    r"\birish\b|baileys|likor|liqueur|amaretto|viski|whisk|\brom\b|\brum\b|konyak",
]
SECTION_EXCLUDE = [r"soguk kahve", r"\biced\b|buzlu|frozen|\bcold\b", r"soguk icecek"]
