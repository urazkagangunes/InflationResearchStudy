"""Kebabs (full-service restaurants) - CPI 1111132.

Kebab portions on full-service menus: names with kebap/kebab, İskender,
Beyti, Adana, Urfa, şiş, döner, cağ, Ali Nazik, or items in a kebab or
ocakbaşı section. Wraps (dürüm, lavaş, zurna) are excluded because they are neither
a kebab portion nor a sandwich; "Döner ekmek arası" also fits sandwiches and
is therefore ambiguous. Çiğ köfte and lahmacun are not kebabs.
Patterns run on folded text: lowercase, Turkish accents removed ("şiş" -> "sis").
"""
CODE = "1111132"
SETTING = "full_service"

NAME = [
    r"keba[bp]", r"iskender", r"\bbeyti\b", r"\badana\b", r"\burfa\b", r"\bsis\b", r"\bdoner\b",
    r"\bcag\b", r"ali nazik",
]
SECTION = [r"keba[bp]", r"ocakbasi", r"\bdoner"]
EXCLUDE = [
    r"durum|\bwrap\b|\blavas|zurna", r"cig ?kofte", r"salgam", r"\bpide\b", r"lahmacun",
    r"urfa biber|\bisot\b", r"tantuni", r"salata",
]
