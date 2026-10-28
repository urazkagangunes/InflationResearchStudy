"""Ayran (full-service restaurants) - CPI 1111155.

Ayran in any size (bottled, açık, yayık) on full-service menus. Ayran aşı
soup is a soup. Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111155"
SETTING = "full_service"

NAME = [r"\bayran\b"]
EXCLUDE = [r"ayran ?asi", r"corba"]
