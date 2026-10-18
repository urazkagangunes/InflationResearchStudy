"""Tea (canteens) - CPI 1112120.

Black tea (çay) sold in canteens of universities, schools and kindergartens;
herbal, fruit and iced teas are excluded. Canteen collection is deferred: no
canteen source is configured yet, so this category is reported as failed.
Patterns run on folded text: lowercase, Turkish accents removed ("çay" -> "cay").
"""
CODE = "1112120"
SETTING = "canteen"

NAME = [r"\bcay(?:i)?\b"]
EXCLUDE = [
    r"soguk|\bice\b|buzlu|bitki|yesil|\bada\b|adacayi|ihlamur|kis cayi|elma|papatya|kusburnu|meyve|nane|limon",
    r"\bchai\b|matcha|seftali|rezene|melisa",
]
