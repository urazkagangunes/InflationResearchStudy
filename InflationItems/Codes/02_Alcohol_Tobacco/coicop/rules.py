# Rules for coicop.codes(). Each rule is
#   (code, name regex, category regex, unless regex, stores, note)
# Regexes run on normalized text: lower case, Turkish letters folded to ASCII
# (ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u), punctuation turned into single spaces.
# The first matching rule wins; code "0" means the basket has no item for that
# product type. Group 02 has six items, so the order is: what the product is
# not (tobacco other than cigarettes, spirits outside the basket), then what
# its name says, then the site category it was listed under.

RAKI = "0211001"
VODKA = "0211002"
WHISKY = "0211006"
WINE = "0212101"
BEER = "0213001"
CIGARETTES = "0230101"

# Spirits and other drinks the basket has no item for (COICOP 02.1.1 has only
# raki, vodka and whisky in the 2026 basket).
OTHER_SPIRITS = (r"likor|liqueur|\bcin\b|\bgin\b|tekila|tequila|mezcal|\brom\b|\brum\b|konyak|cognac|"
                 r"brendi|brandy|vermut|vermouth|aperitif|sambuca|absent|absinth|grappa|calvados|"
                 r"armagnac|\bsake\b|soju|cachaca|duziko|\bouzo\b")
SPARKLING = r"sampanya|champagne|prosecco|prosseco|kopuklu|\bcava\b|\basti\b|spumante|cremant|frizzante|\bbrut\b"

RULES = [
    # --- Store specific -----------------------------------------------------
    # Butikicki sells raki preparation and serving goods (glasses, essences,
    # oak chips); kept as a source by Batu on 2026-10-30, none is a basket item.
    ("0", r"\w", "", "", "Butikicki", "preparation and serving goods"),
    # A package of several bottles is priced as a package, not per bottle.
    ("0", "", r"bundle", "", "IyiSarap", "wine packages"),

    # --- Tobacco ------------------------------------------------------------
    ("0", r"tutun|sarmal|\broll\b|\bpuro|sigarillo|nargile|maras otu", "", "", "", "rolling tobacco, cigars"),
    ("0", "", r"tutun|sarmal", "", "", "rolling tobacco category"),
    # Captain Black's Compact, King Size and Slims are filter cigarillos sold
    # in cigarette lists; decided on 2026-10-30 after the first validation.
    ("0", r"captain black", "", "", "", "Captain Black cigarillos"),
    (CIGARETTES, "", r"sigara", "", "", "cigarette lists"),

    # --- Sparkling wine: wine, decided by Batu on 2026-10-30 ----------------
    (WINE, SPARKLING, "", "", "", "sparkling wine by name"),
    (WINE, "", SPARKLING, "", "", "sparkling wine category"),

    # --- What the name says the product is ----------------------------------
    # Liqueur wines (port and the like) are wines; whisky and coffee liqueurs are liqueurs.
    ("0", OTHER_SPIRITS, "", r"sarab|sarap", "", "spirits and liqueurs outside the basket"),
    (RAKI, r"raki", "", "", "", "raki"),
    (VODKA, r"votka|vodka", "", "", "", "vodka"),
    (WHISKY, r"viski|whisk|bourbon|scotch|single malt", "", "", "", "whisky"),
    (WINE, r"sarap|sarab|wine", "", "", "", "wine"),
    # Not "stout" or "cask": whiskies are named after the casks they were finished in.
    (BEER, r"bira|beer|pilsen|pilsner|lager|radler", "", "", "", "beer"),

    # --- Site category ------------------------------------------------------
    ("0", "", OTHER_SPIRITS, r"sarab|sarap", "", "spirits and liqueur categories"),
    (RAKI, "", r"raki", "", "", "raki category"),
    (VODKA, "", r"votka|vodka", "", "", "vodka category"),
    (WHISKY, "", r"viski|whisk", "", "", "whisky category"),
    # Aydın Havadisleri heads its whisky tables with the brand only.
    (WHISKY, "", r"johnnie walker|chivas|jack daniel|ballantine|jameson", "", "AydinHavadisleri", "whisky brand tables"),
    (WINE, "", r"sarap|sarab|wine|kirmizi|beyaz|roze|rose|natural", "", "", "wine category"),
    (BEER, "", r"bira|beer", "", "", "beer category"),
]
