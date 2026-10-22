"""Desserts (full-service restaurants) - CPI 1111144.

Desserts on full-service menus: Turkish desserts (künefe, baklava, sütlaç,
kazandibi, kadayıf, ...), cakes, puddings, ice cream, waffles, or items in a
dessert section ("Tatlılar", "Pastalar"). "Pasta" alone is only trusted in a
dessert section because it also means Italian pasta. Sweet-and-sour dishes
and "Tatlı Sıcaklar" (sweet hot drinks) sections are excluded.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111144"
SETTING = "full_service"

NAME = [
    r"kunefe", r"baklava", r"sutlac", r"kazandibi", r"tavuk gogsu", r"kemalpasa", r"revani", r"tiramisu",
    r"cheese ?cake", r"\bsuf+le\b|souffle", r"profiterol", r"magnolia", r"brownie", r"waffle", r"dondurma",
    r"ice ?cream", r"gelato", r"trilece", r"kadayif", r"\bkatmer", r"\btatli(?:si|lar|lari)?\b", r"\bekler\b",
    r"\blokma\b", r"tulumba", r"\bhelva", r"sekerpare", r"muhallebi", r"pud+ing", r"san sebastian",
    r"lava ?cake", r"\bcookie", r"\bmozaik", r"\bkek\b", r"pasta(?:si)? dilim|dilim pasta", r"\bdesserts?\b",
]
SECTION = [
    r"\btatli", r"dessert", r"\bpastalar\b", r"pasta cesit", r"dilim pasta", r"dondurma", r"waffle",
    r"\bkekler\b", r"serbetli",
]
EXCLUDE = [r"tatli eksi|eksi tatli|tatli patates|tatli biber|tatli sos", r"\bsurup\b"]
SECTION_EXCLUDE = [r"tatli sicak"]
