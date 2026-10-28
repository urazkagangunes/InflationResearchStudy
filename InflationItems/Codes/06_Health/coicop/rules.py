# Rules for coicop.codes(). Each rule is
#   (code, name regex, category regex, unless regex, stores, note)
# Regexes run on normalized text: lower case, Turkish letters folded to ASCII
# (ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u), punctuation turned into single spaces, one
# space at both ends (so "^ x" means "starts with x"). The first matching rule
# wins; code "0" means the basket has no item for that product type. Services
# of the TTB, KSHFT and İDO tariffs do not come here, tariff.py codes them.

MEDICINES = "0611101"
GLASSES = "0613101"
CONTACT_LENSES = "0613102"
ASSISTIVE = "0613318"
SUNGLASSES = "1329111"
CONSULTATION = "0623101"
PHYSIOTHERAPY = "0623103"
FILLING = "0622902"
IMPLANT = "0622906"
ROOT_CANAL = "0622907"
CROWN = "0622908"
SURGERY = "0631002"
DELIVERY = "0631003"
CAESAREAN = "0631004"
XRAY = "0641001"
ULTRASOUND = "0641002"
MRI = "0641005"
LAB = "0641008"

LENS_STORES = "Lensci,LensMarket,LensOptik,LensOptikal"
# Medical supply shops whose whole catalogue is mobility and daily living aids
ASSISTIVE_STORES = "Baymedikal,Medikalcim,Poylin"

RULES = [
    # --- Single-item stores -------------------------------------------------
    (MEDICINES, r"\w", "", "", "Selcukecza", "Selçuk Ecza's medicine price list"),
    (CONSULTATION, r"\w", "", "", "AduHastanesi", "ADU hospital: private examination fee per branch"),
    (PHYSIOTHERAPY, r"\w", "", "", "Fizyoterapistimiz,Armut", "physiotherapy clinic and Armut's physiotherapy quotes"),
    (ULTRASOUND, r"\w", "", "", "IstanbulLaboratuvarlari", "the lab's ultrasound and Doppler list"),
    (MRI, r"\w", r"\bmr\b", "", "KasTipMerkezi", "MRI price page"),
    (XRAY, r"\w", r"tomografi", "", "KasTipMerkezi", "CT price page; CT counts as X-ray"),

    # --- Optical products ---------------------------------------------------
    (SUNGLASSES, r"gunes gozlu|sunglass", "", r"klips|numarali", "", "sunglasses are group 13"),
    (SUNGLASSES, r"\w", r"gunes gozlu", r"numarali|cerceve|optik", "", "sunglasses category"),
    (CONTACT_LENSES, r"\w", r"lens|solusyon", r"gozluk", LENS_STORES, "lens shops: lenses and lens care"),
    (CONTACT_LENSES, r"kontakt lens|contact lens|renkli lens|lens solusyon|lens sivisi|lens damla"
                     r"|lens kabi|lens kutusu", "", "", "", "contact lenses and lens care"),
    (GLASSES, r"okuma gozlu|numarali gozlu|optik cerceve|gozluk cerceve|gozluk cami|numarali cam"
              r"|progresif cam|blue ?cut|mavi isik", "", "", "", "frames, prescription lenses, reading glasses"),
    (GLASSES, r"\w", r"optik|numarali|cerceve|okuma gozlu|gozluk cami", r"gunes|kilif|kordon|zincir|temizle", "",
              "optical frames category"),

    # --- Assistive products for mobility and daily living --------------------
    (ASSISTIVE, r"\w", "", r"yedek parca|\baku\b|hasta bezi|tansiyon|termometre|nebulizator|seker olcum",
                ASSISTIVE_STORES, "wheelchairs, walkers, canes, patient beds, bath aids, special needs strollers"),
    (ASSISTIVE, r"tekerlekli sandalye|akulu sandalye|rolator|walker|yurutec|baston|koltuk degne|kanedyen"
                r"|banyo sandalye|dus sandalye|klozet yukseltic|tuvalet yukseltic|komod|hasta lifti"
                r"|transfer tahta|tutunma bar|tutunma kol|uzanma aparat|tutucu aparat|hasta yatagi"
                r"|ortopedik destek|dizlik|bel korse|boyunluk|bileklik|ateli|omuz askisi|isitme cihaz",
              "", r"yedek|tamir|kiralama", "", "mobility and daily living aids, hearing aids"),
]
