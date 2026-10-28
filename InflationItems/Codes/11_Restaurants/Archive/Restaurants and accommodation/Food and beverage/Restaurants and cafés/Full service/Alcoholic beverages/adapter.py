"""Alcoholic beverages (full-service restaurants) - CPI 1111156.

Alcoholic drinks on full-service menus by glass, bottle or "duble" as listed:
beer (incl. brands such as Efes, Tuborg), rakı, wine, spirits, liqueurs,
cocktails and spirit coffees (Irish coffee), or items in an alcohol section. Non-alcoholic and virgin drinks,
meze platters (rakı/bira tabağı, rakı masası), vinegar and dishes cooked with
wine are excluded. Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111156"
SETTING = "full_service"

NAME = [
    r"\bbira(?:lar|si)?\b|\bbeers?\b", r"\befes\b|tuborg|carlsberg|bomonti|heineken|\bcorona\b|\bmiller\b|\bbecks?\b|guinness|grimbergen",
    r"\braki(?:si)?\b|beylerbeyi", r"\bsarap(?:lar|lari|i)?\b|\bwines?\b|prosecco|sampanya|champagne",
    r"viski|whisk(?:e)?y|jack daniel|chivas|johnnie walker|jameson|ballantine",
    r"\bvodka\b|\bvotka\b|absolut|smirnoff|\bgin\b|tekila|tequila|\brom\b|\brum\b|bacardi",
    r"likor|liqueur|baileys|jager|martini|aperol|campari|konyak|cognac|brendi|brandy",
    r"kokteyl|cocktail|mojito|negroni|cosmopolitan|long island|pina colada|sangria|spritz",
    r"\birish\b",
    # brands listed without the word gin/rakı/beer/tequila
    r"gordon'?s|beefeater|bombay sapphire|tanqueray|hendrick'?s",
    r"\befe (?:gold|klasik|fresh|rakisi)|sari ?zeybek|kulup rakisi|altinbas",
    r"budweiser|\bbud\b|belfast|weihenstephan|\b1664\b|desperados|paulaner|erdinger|hoegaarden|leffe|stella artois",
    r"jose cuervo|don julio|patron (?:silver|anejo|reposado)|olmeca",
]
SECTION = [
    r"\balkol(?!suz)", r"alcoholic", r"\bbira|\bbeers?\b", r"sarap|\bwines?\b", r"\braki", r"viski|whisk",
    r"spirit", r"kokteyl|cocktail", r"\bvotka|vodka", r"\bshots?\b", r"likor|liqueur",
    r"tekila|tequila", r"\bgins?\b", r"\brums?\b|\brom\b", r"konyak|cognac",
]
EXCLUDE = [
    r"alkolsuz|alcohol ?free|non[- ]?alcoholic|\b0[.,]0\b|virgin|mocktail", r"tabag|tabak|\bmasa(?:si)?\b",
    r"\bsirke", r"\bsos(?:lu|u)?\b",
]
SECTION_EXCLUDE = [r"alkolsuz|non[- ]?alcoholic|mocktail"]
