"""Hot meals (full-service restaurants) - CPI 1111131.

Hot main dishes on full-service menus: stews and casseroles (kuru fasulye,
güveç, sote), grills not named as kebabs (ızgara köfte, pirzola, karışık
ızgara), meat, chicken and fish plates, pasta, mantı and pilav dishes. Items
in main-course sections ("Ana Yemekler", "Izgaralar", "Ev Yemekleri",
"Balıklar") count unless their name identifies another product. Kebabs, pide,
sandwiches, wraps, soups, salads, burgers and içli köfte (an appetizer) are
excluded here; a name that
fits both a hot meal and another category (e.g. "Şiş köfte") is ambiguous.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111131"
SETTING = "full_service"

NAME = [
    r"kuru fasulye", r"\bnohut\b", r"\bguvec", r"\bsote\b", r"\bkavurma\b", r"\bmanti\b",
    r"karniyarik", r"hunkar begendi", r"musakka", r"\bmakarna",
    r"spaget+i|spaghetti|penne|fet+uc+ine|lazanya|lasagna|risot+o|noodle", r"snitzel|schnitzel",
    r"\bbiftek|bonfile|antrikot|\bsteaks?\b|pirzola|kulbasti", r"\bkofte(?:si|ler)?\b", r"\bizgara\b", r"pilav",
]
SECTION = [
    r"ana yemek", r"sicak yemek", r"tencere", r"ev yemek", r"sulu yemek", r"gunun yemek",
    r"\bmain(?:s| course| dish)", r"izgara", r"\bgrill", r"et yemek", r"\betler\b", r"tavuk yemek",
    r"\btavuklar\b", r"\bbalik", r"deniz urun", r"seafood", r"\bmakarna", r"\bsteaks?\b", r"\bkofte",
]
EXCLUDE = [
    r"burger", r"sandvic|sandwich", r"\btost", r"pizz", r"\bpide\b", r"lahmacun", r"durum|\bwrap\b|\blavas|zurna",
    r"ekmek arasi|yarim ekmek|\bekmek$", r"cig ?kofte", r"icli kofte", r"corba", r"salata", r"\bmeze", r"hellim|sebze",
]
