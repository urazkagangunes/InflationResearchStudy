"""Pide (full-service restaurants) - CPI 1111133.

Turkish pide on full-service menus: names containing "pide", or items in a
pide section ("Kıymalı" under "PİDE ÇEŞİTLERİ"). Lahmacun, etli ekmek,
Ramazan pidesi (bread) and sandwiches in pide bread ("pide arası") are not pide.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111133"
SETTING = "full_service"

NAME = [r"\bpide\b"]
SECTION = [r"\bpide"]
EXCLUDE = [r"lahmacun", r"pide arasi", r"ramazan pide", r"pide ekmeg", r"\bekmek\b", r"pideli"]
