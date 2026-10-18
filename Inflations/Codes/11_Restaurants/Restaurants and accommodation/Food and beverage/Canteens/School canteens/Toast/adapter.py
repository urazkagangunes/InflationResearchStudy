"""Toast (canteens) - CPI 1112108.

Toast (tost) sold in canteens of universities, schools and kindergartens.
Canteen collection is deferred: no canteen source is configured yet, so this
category is reported as failed. The rules below are ready for that source.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1112108"
SETTING = "canteen"

NAME = [r"\btost"]
SECTION = [r"\btost"]
EXCLUDE = [r"tost ekmeg|tost makine"]
