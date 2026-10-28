"""Sandwiches (full-service restaurants) - CPI 1111135.

Sandwiches on full-service menus: sandviç/sandwich, kumru, panini, ciabatta
and "ekmek arası" items, or items in a sandwich section. Toast is its own
(canteen) category, and wraps, burgers and filled pastries are not
sandwiches. Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111135"
SETTING = "full_service"

NAME = [r"sandvic", r"sandwich", r"\bkumru\b", r"\bpanini\b", r"ekmek arasi", r"\bciabatta\b"]
SECTION = [r"sandvic", r"sandwich", r"ekmek arasi"]
EXCLUDE = [r"\btost", r"durum|\bwrap\b|\blavas|zurna", r"burger", r"\bpide\b", r"simit", r"\bacma\b", r"pogaca", r"\bbore[gk]"]
