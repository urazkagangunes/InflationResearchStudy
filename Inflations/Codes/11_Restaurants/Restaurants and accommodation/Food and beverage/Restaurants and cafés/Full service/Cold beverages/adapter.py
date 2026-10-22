"""Cold beverages (full-service restaurants) - CPI 1111153.

Non-alcoholic cold drinks on full-service menus: soft drinks, soda and
mineral water, water, juices, lemonade, şalgam, iced teas and coffees,
frappés, milkshakes and smoothies, or items in a cold-drink section. Ayran
has its own category. Alcohol, desserts and food with "soğuk"/"su" in the
name (soğuk baklava, su böreği, et suyu çorbası) are excluded.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111153"
SETTING = "full_service"

NAME = [
    r"\bkola\b|\bcola\b|coca|pepsi", r"fanta|sprite|\b7 ?up\b|gazoz|schweppes|\btonik\b|\btonic\b",
    r"\bsoda(?:si)?\b|maden suyu", r"\bsu\b|\bwater\b|\bsuyu\b|\bsulari\b|\bjuice\b|nektar",
    r"limonata|lemonade|salgam|\bsira\b|\bboza\b",
    r"ice ?tea|\bice\b|\biced\b|buzlu|\bsoguk\b|frap+e|frap+uc+ino|frozen|cold ?brew|\bcool\b",
    r"milk ?shake|smoothie|churchill|red ?bull|enerji icecegi|energy drink",
]
SECTION = [
    r"soguk icecek", r"mesrubat", r"soft drink|\bsofts?\b", r"cold (?:drink|beverage)", r"soguk kahve",
    r"frozen", r"milk ?shake", r"smoothie", r"limonata", r"meyve suy", r"gazli icecek", r"kutu icecek",
    r"litrelik", r"alkolsuz", r"frap+e",
]
EXCLUDE = [
    r"\bayran\b",
    r"baklava|kunefe|sutlac|tatli|\bpasta\b|\bkek\b|cheese ?cake|dondurma|ice ?cream|gelato",
    r"\bmeze|sandvic|sandwich|salata|corba|bore[gk]", r"\bet suyu|kemik suyu|tavuk suyu",
    r"\bbira|\bbeers?\b|\bsarap|\bwines?\b|\braki\b|vodka|votka|viski|whisk|\bgin\b|tekila|tequila|\brom\b|\brum\b"
    r"|likor|kokteyl|cocktail|mojito|aperol|martini|sangria|spritz",
    r"\b\d+ ?(?:gr|g|kg)\b",
]
SECTION_EXCLUDE = [r"sicak icecek|sicak kahve|hot (?:drink|beverage|coffee)", r"\balkollu\b"]
