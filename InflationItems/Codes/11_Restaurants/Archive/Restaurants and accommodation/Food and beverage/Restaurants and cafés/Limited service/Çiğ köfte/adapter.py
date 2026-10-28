"""Çiğ köfte (limited-service restaurants) - CPI 1111207.

Çiğ köfte from limited-service businesses (çiğ köfte shops and other fast-food
venues): names containing "çiğ köfte", items in a çiğ köfte section, and at
a çiğ köfte shop also its unnamed main products ("Normal dürüm", "Küçük
paket", "Aile boyu"). Drinks, sides and desserts of those shops are excluded.
Çiğ köfte served as a meze in a full-service restaurant is not this category.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111207"
SETTING = "limited_service"

NAME = [r"cig ?kofte|cigkofte"]
SECTION = [r"cig ?kofte|cigkofte"]
VENUE = [r"cig ?kofte|cigkofte"]
VENUE_PRODUCT = [r"durum", r"\bpaket\b", r"porsiyon", r"\bkg\b|\bkilo", r"\bgr\b|\bgram", r"\btabak", r"aile boyu", r"\bkase\b"]
EXCLUDE = [
    r"\bayran\b|kola|cola|salgam|gazoz|\bsu\b|soda|fanta|icecek", r"\blavas$", r"marul|limon|nar eksi",
    r"tatli|baklava|sutlac|kunefe",
]
