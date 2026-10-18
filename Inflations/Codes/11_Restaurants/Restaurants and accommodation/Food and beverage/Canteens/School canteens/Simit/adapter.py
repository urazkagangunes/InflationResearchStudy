"""Simit (canteens) - CPI 1112113.

Simit sold in canteens of universities, schools and kindergartens.
Canteen collection is deferred: no canteen source is configured yet, so this
category is reported as failed. The rules below are ready for that source.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1112113"
SETTING = "canteen"

NAME = [r"\bsimit\b"]
EXCLUDE = [r"simit tatlisi"]
