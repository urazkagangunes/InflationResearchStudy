"""
coicop_group03.py — TÜİK 2026 COICOP Classification for Group 03
(Clothing and Footwear)

Standards:
  category_number: "03"
  sub_category_number: 7-digit TÜİK basket code (e.g. 0312152 for boys' trousers, 0321304 for children's sneakers)

A product is classified in two steps:
  1. segment: who the product is for (baby, girls, boys, kids of unknown gender, women, men)
  2. garment: what the product is (trousers, sweatshirt, socks, ...)
The (segment, garment) pair is then looked up in BASKET_CODES. Products without a basket
item (shorts, girls' dresses, bags, perfume, ...) get "0".
"""

import re
import unicodedata

_FOLD = str.maketrans("çğıöşüâîû", "cgiosuaiu")


def normalize_text(text: str) -> str:
    """Normalizes Turkish text for robust regex classification."""
    if not text:
        return ""
    text = str(text).replace("İ", "i").replace("I", "ı").lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.translate(_FOLD)
    text = re.sub(r"[^a-z0-9%]+", " ", text)
    return " " + text.strip() + " "


# Phrases that look like a segment or garment word but are not one
# ("bebek yaka" is a collar style, "sal yaka" a shawl collar, "uyku tulumu" a sleeping bag, "U.S. Polo Assn." a brand,
#  "gömlek yaka" a shirt collar, "şal detaylı" a detail on another garment)
NOISE = re.compile(r"\b(bebe?k? yaka|(sal|gomlek|ceket|bomber|kolej) yaka\w*|okul kres ve gunluk kullanim|uyku tulum\w*|"
                   r"cocuk bayrami|u ?s polo assn|polo assn|(patik|babet|sneaker)(?= (spor |kisa |uzun )?cora[pb])|"
                   r"(sal|fular|atki|kemer|atlet|aksesuar|gozluk|canta) (detay|desen)\w*)\b")

# Segment rules, checked in order on the product name first, then on the store category
SEGMENT_RULES = [
    ("baby", re.compile(r"\b(bebek|bebe|baby|babyboy|babygirl|newborn|yenidogan|zibin|infant|\d+ \d+ ay|\d+ ay)\b")),
    ("girls", re.compile(r"\b(kiz cocuk|kiz|girls?|genc kiz)\b")),
    # "boy" alone is Turkish for length ("uzun boy", "crop boy"), only the plural is a segment
    ("boys", re.compile(r"\b(erkek cocuk|boys|genc erkek)\b")),
    ("kids", re.compile(r"\b(cocuk|kids?|junior|\d+ \d+ yas|\d+ yas)\b")),
    # Maternity wear ("Hamile Pijama Takımı") is women's wear
    ("women", re.compile(r"\b(kadin|bayan|women|woman|ladies|hamile)\b")),
    ("men", re.compile(r"\b(erkek|men|man)\b")),
]

# 0312401: Okul forması (wins wherever it appears: "Okul Polo Tişört")
SCHOOL = re.compile(r"\bokul (formas|uniforma|pantolon|etek|eteg|gomle|tisort|polo|yele[kg]|sweat|esofman|elbise|jile|hirka|kaza[kg])\w*")
# Gift sets ("Cüzdan Fular Set", "Hediye Kutulu 3'lü Boxer Parfüm Cüzdan Set") have no single basket item
GIFT_SET = re.compile(r"\b(hediye kutu\w*|cuzdan\w*|kartlik|parfum\w*)")
# Sets ("Tişört Pantolon 2'li Takım", "Kot ceket ve pantolon takımı") count only as packs of one garment
# ("5'li Badi Seti", "Zıbın Takımı"); "takım elbise" is a suit
SET = re.compile(r"\b(takim|takimi|takimlari|set|seti|setleri)\b(?! elbise)")

# Garment rules. The garment named last wins, since a Turkish product name ends with its head noun
# ("Triko Bluz" is a blouse, "Kapüşonlu Hırka" a cardigan); on a tie the earlier rule wins.
GARMENT_RULES = [
    # Clothing accessories: hats, beanies, gloves, neckwarmers, ties, bags, belts, scarves
    ("accessory", re.compile(r"\b(sapka|sapkasi|sapkalar\w*|bere|beresi|bereler\w*|kasket\w*|kep|eldiven|eldiveni|boyunluk\w*|"
                             r"kravat\w*|papyon\w*|kol dugmesi|pantolon askisi|toka|tac|sac bandi|salvar|"
                             r"canta|cantasi|cantalar\w*|valiz\w*|cuzdan\w*|kartlik|gozluk\w*|aksesuar\w*)\b")),
    # Not clothing (pets, perfume, home textile, toys, baby gear)
    (None, re.compile(r"\b(kopek (kazag|sweat|mont|yagmurluk|yelek|tasma|elbise|kiyafet|tisort)\w*|evcil hayvan|"
                      r"kolye\w*|kupe\w*|bileklik|yuzuk\w*|parfum\w*|edp|edt|deodorant|"
                      r"nevresim\w*|(banyo|plaj|el|yuz) havlu\w*|havlu (seti|takimi)|bornoz\w*|yastik\w*|battaniye\w*|kundak\w*|"
                      r"oyuncak\w*|sampuan\w*|biberon\w*|emzik\w*|bebek arabasi|anahtarlik|semsiye\w*)\b")),
    # Çorap (before footwear: "babet çorap", "sneaker çorap", "patik çorap")
    ("socks", re.compile(r"\b(cora[pb]\w*|soket\w*|socks?)\b")),
    # Ayakkabı
    ("boots", re.compile(r"\b(bot|botu|botlar\w*|cizme\w*|postal)\b")),
    ("sneakers", re.compile(r"\b(sneaker\w*|spor ayakkabi\w*|kosu ayakkabi\w*|tenis ayakkabi\w*)\b")),
    ("slippers", re.compile(r"\b(terlik\w*|panduf\w*|ev ayakkabi\w*)\b")),
    ("shoes", re.compile(r"\b(loafer|babet|oxford|derby|mokasen|makosen|stiletto|topuklu|sandalet\w*|espadril|patik)\b")),
    # Kemer, şal / eşarp (bare nouns: "kemerli elbise" and "fularlı triko" are not belts or scarves)
    ("belt", re.compile(r"\b(kemer|kemeri|kemerler\w*)\b")),
    ("scarf", re.compile(r"\b(sal|sali|esarp|esarbi|esarplar\w*|fular|fulari|atki|atkisi|kaskol\w*|bandana|gavros)\b")),
    # İç giyim ve pijama (before trousers: "pijama altı")
    ("pyjamas", re.compile(r"\b(pijama (alt|ust|pantolon|sort|takim)\w*|pijama\w*|gecelik\w*|sabahlik\w*)\b")),
    ("baby_underwear", re.compile(r"\b(badi|body|zibin\w*)\b")),
    # Atlet is underwear for men, boys and babies but a tank top for women
    ("atlet", re.compile(r"\batlet\w*")),
    ("underwear", re.compile(r"\b(kulot|kulotu|boxer\w*|slip|ic camasir\w*|ic giyim|sutyen\w*|bustiyer|fanila\w*|bralet|jartiyer|bras?)\b")),
    # Eşofman altı (before trousers), eşofman takımı has no basket item
    ("sweatpants", re.compile(r"\b(esofman alt\w*|jogger esofman|sweatpants?|sweat bottoms?)\b")),
    (None, re.compile(r"\besofman (takim|alt ust)\w*")),
    # Şort, kapri, bermuda, mayo: no basket item
    (None, re.compile(r"\b(sort|sortu|sortlar\w*|shorts?|bermuda|kapri|mayo\w*|bikini)\b")),
    # Yelek: no basket item, also as "Şişme Yelek" or "Triko Yelek" ("yelekli takım" is not a vest;
    # "okul yeleği" is caught by SCHOOL first)
    (None, re.compile(r"\b(yelek|yelegi|yelekler\w*)\b")),
    # Takım elbise (before dress), elbise (before skirt: "etekli elbise")
    ("suit", re.compile(r"\b(?<!esofman )takim elbise\w*")),
    ("dress", re.compile(r"\b(elbise\w*|dress|dresses|jile)\b")),
    ("skirt", re.compile(r"\b(etek|etegi|skirts?)\b")),
    # Tulum / salopet (baby overall; adult jumpsuits have no basket item)
    ("overall", re.compile(r"\b(tulum mont\w*|tulum|tulumu|salopet\w*|slopet)\b")),
    # Dış giyim
    # "Pardösü" folds to "pardosu", "pardesü" to "pardesu"
    ("overcoat", re.compile(r"\b(palto\w*|kaban\w*|manto\w*|pardesu\w*|pardosu\w*|trenckot\w*|trench|kurk|kurku|coats?)\b")),
    # "Bomber ceket" is tried first, so the match ends on "ceket" and wins the tie with blazer
    ("jacket", re.compile(r"\b(deri|kot|denim|jean|suni deri|polar|trucker|kolej|gomlek|bomber|sisme|puffer|kapitone|softshell) ceket\w*"
                          r"|\b(mont|montu|montlar\w*|sisme|puffer|parka\w*|yagmurluk\w*|bomber|anorak|ruzgarlik)\b")),
    ("blazer", re.compile(r"\b(blazer\w*|ceket\w*|jackets?)\b")),
    # Üst giyim
    ("sweatshirt", re.compile(r"\b(sweat\w*|hoodie|esofman ust\w*)\b")),
    ("cardigan", re.compile(r"\b(hirka\w*|cardigans?|bolero)\b")),
    ("sweater", re.compile(r"\b(kaza[kg]\w*|suveter\w*|sueter\w*|sweaters?)\b")),
    ("tshirt", re.compile(r"\b(t shirts?|tshirts?|tisort\w*)\b")),
    ("shirt", re.compile(r"\b(gomle[kg]\w*|bluz\w*|blouses?|(?<!t )shirts?|tunik)\b")),
    # Alt giyim
    ("leggings", re.compile(r"\b(tayt\w*|legging\w*)\b")),
    ("trousers", re.compile(r"\b(pantolon\w*|chino|salvar|palazzo|trousers?)\b")),
]

_RULE = dict(GARMENT_RULES)

# Words that usually describe another garment ("Polar Mont", "Triko Elbise", "Polo Yaka Kazak", "Denim Top");
# they count only when the name has no other garment word
WEAK_GARMENT_RULES = [
    # "Sneaker Ayakkabı", "Topuklu Ayakkabı": the type word decides, a bare "ayakkabı" is a shoe
    ("shoes", re.compile(r"\bayakkabi\w*")),
    ("sweatshirt", re.compile(r"\b(kapusonlu|kapsonlu|polar)\b")),
    ("sweater", re.compile(r"\b(triko\w*|balikci)\b")),
    ("tshirt", re.compile(r"\b(polo|crop|top)\b")),
    ("dress", re.compile(r"\babiye\b")),
    ("trousers", re.compile(r"\b(jean|jeans|kot|denim|jogger|kargo)\b")),
]

# A bare "üst" is a top ("Basic halter üst"), but only when neither the name nor the store category
# names a garment: "Kapüşonlu Üst" is a sweatshirt, "Askılı Dantel Üst" under lingerie is underwear,
# "Alt Üst Takım" is a set
TOP = re.compile(r"\b(?<!alt )(ust|ustu)\b")

# Basket items of group 03 by (segment, garment)
BASKET_CODES = {
    # 03121 Garments for men or boys
    ("men", "overcoat"): "0312104", ("men", "jacket"): "0312105", ("men", "suit"): "0312108",
    ("men", "blazer"): "0312109", ("men", "trousers"): "0312110", ("men", "sweater"): "0312112",
    ("men", "cardigan"): "0312112", ("men", "shirt"): "0312115", ("men", "sweatshirt"): "0312116",
    ("men", "tshirt"): "0312117", ("men", "sweatpants"): "0312120", ("men", "pyjamas"): "0312122",
    ("men", "underwear"): "0312126", ("men", "socks"): "0312131",
    ("boys", "overcoat"): "0312143", ("boys", "jacket"): "0312143", ("boys", "blazer"): "0312143",
    ("boys", "trousers"): "0312152", ("boys", "sweatshirt"): "0312158", ("boys", "tshirt"): "0312159",
    ("boys", "sweatpants"): "0312164", ("boys", "pyjamas"): "0312165", ("boys", "underwear"): "0312168",
    ("boys", "socks"): "0312172",
    # 03122 Garments for women or girls
    ("women", "overcoat"): "0312204", ("women", "jacket"): "0312205", ("women", "dress"): "0312213",
    ("women", "blazer"): "0312214", ("women", "skirt"): "0312215", ("women", "trousers"): "0312216",
    ("women", "cardigan"): "0312217", ("women", "sweater"): "0312219", ("women", "shirt"): "0312222",
    ("women", "sweatshirt"): "0312223", ("women", "tshirt"): "0312224", ("women", "sweatpants"): "0312230",
    ("women", "pyjamas"): "0312235", ("women", "underwear"): "0312238", ("women", "socks"): "0312243",
    ("girls", "overcoat"): "0312252", ("girls", "jacket"): "0312252", ("girls", "blazer"): "0312252",
    ("girls", "trousers"): "0312262", ("girls", "sweatshirt"): "0312269", ("girls", "tshirt"): "0312270",
    ("girls", "leggings"): "0312273", ("girls", "sweatpants"): "0312275", ("girls", "pyjamas"): "0312276",
    ("girls", "socks"): "0312284",
    # 03123 Garments for infants (under 2 years of age)
    ("baby", "overall"): "0312304", ("baby", "pyjamas"): "0312309", ("baby", "baby_underwear"): "0312310",
    ("baby", "underwear"): "0312310", ("baby", "dress"): "0312316",
    # 03124 School uniforms
    ("boys", "school"): "0312401", ("girls", "school"): "0312401", ("kids", "school"): "0312401",
    # 0313 Other articles of clothing and clothing accessories
    ("men", "belt"): "0313108", ("women", "scarf"): "0313110",
    # 0321 Shoes and other footwear
    ("men", "shoes"): "0321101", ("men", "boots"): "0321102", ("men", "sneakers"): "0321104",
    ("women", "shoes"): "0321201", ("women", "boots"): "0321202", ("women", "sneakers"): "0321204",
    ("women", "slippers"): "0321206",
}
for _seg in ("baby", "girls", "boys", "kids"):
    BASKET_CODES[(_seg, "boots")] = "0321302"
    BASKET_CODES[(_seg, "sneakers")] = "0321304"
BASKET_CODES[("men", "atlet")] = "0312126"
BASKET_CODES[("boys", "atlet")] = "0312168"
BASKET_CODES[("baby", "atlet")] = "0312310"
BASKET_CODES[("women", "atlet")] = "0312224"
# Kids of unknown gender: only items that exist for girls alone
BASKET_CODES[("kids", "leggings")] = "0312273"

# Stores that sell to a single segment
STORE_SEGMENT = {
    "Stradivarius": "women",
    "adL": "women",
    "addax": "women",
    "Avva": "men",
    "Altınyıldız": "men",
}


def _first(rules, text):
    for key, pattern in rules:
        if pattern.search(text):
            return key, True
    return None, False


def _last(rules, text):
    """Returns the rule whose match ends last in the text; earlier rules win ties."""
    best, best_end = None, -1
    for key, pattern in rules:
        for m in pattern.finditer(text):
            if m.end() > best_end:
                best, best_end = key, m.end()
    return best, best_end >= 0


# Garments that share a basket item inside a set ("Boxer Atlet Takımı" is underwear)
_FAMILY = {"atlet": "underwear", "baby_underwear": "underwear"}


def _kinds(rules, text):
    return {_FAMILY.get(key, key) for key, pattern in rules if pattern.search(text)}


def _garment(text):
    if SCHOOL.search(text):
        return "school", True
    if GIFT_SET.search(text):
        return None, True
    # "Pijama Takımı Kısa Kollu Üst Beli Lastikli Şort" is still pyjamas
    if _RULE["pyjamas"].search(text):
        return "pyjamas", True
    garment, matched = _last(GARMENT_RULES, text)
    if garment == "blazer" and _RULE["jacket"].search(text):
        # "Bomber Deri Görünümlü Ceket", "Mont Ceket"
        garment = "jacket"
    if not matched:
        garment, matched = _last(WEAK_GARMENT_RULES, text)
    set_word = SET.search(text)
    if matched and set_word:
        strong, weak = _kinds(GARMENT_RULES, text), _kinds(WEAK_GARMENT_RULES, text)
        if set_word.group(1).startswith("set"):
            # "3'lü Set Soket Çorap", "Patik Çorap Seti": a pack of one garment
            if len(strong or weak) > 1:
                return None, True
        else:
            # "Zıbın Takımı", "Boxer Atlet Takımı": one garment, named right before "takım"
            ends = {m.end() for _, pattern in GARMENT_RULES for m in pattern.finditer(text)}
            before = text[:set_word.start()].split()[-1:]
            if (len(strong | weak) > 1 or set_word.start() - 1 not in ends
                    or before[0].endswith(("li", "lu"))):
                return None, True
    if garment == "trousers" and _RULE["sweatpants"].search(text):
        # "Eşofman Altı Bağcıklı Baggy Pantolon"
        garment = "sweatpants"
    return garment, matched


def classify_clothing_product(product_name: str, category: str = "", store: str = "") -> tuple[str, str]:
    """
    Classifies a clothing product into (category_number, sub_category_number).
    `category` is any store-side context (site category, product type, vendor).
    Category is '03'. If no basket item matches, returns ('03', '0').
    """
    name = NOISE.sub(" ", normalize_text(product_name))
    context = NOISE.sub(" ", normalize_text(category))

    # "Çocuk & Bebek" only says the product is for children
    context_segment, _ = _first(SEGMENT_RULES, context.replace(" cocuk bebek ", " cocuk "))
    segment, _ = _first(SEGMENT_RULES, name)
    if segment is None or (segment == "kids" and context_segment in ("baby", "girls", "boys")):
        # "10-12 Yaş Pantolon" listed under "Erkek Çocuk Pantolon"
        segment = context_segment
    if segment is None or (segment == "men" and STORE_SEGMENT.get(store) == "women"):
        # adL sells only women's wear, so its "Erkek Yaka Bluz" is a collar style
        segment = STORE_SEGMENT.get(store)

    # Civil-style names put fabric and collar after a "|": "Ceket | Kot Uzun Kol Gömlek Yaka - Polo"
    garment, matched = _garment(NOISE.sub(" ", normalize_text(str(product_name or "").split("|")[0])))
    if not matched:
        garment, matched = _garment(name)
    if not matched:
        garment, matched = _garment(context)
    if not matched and TOP.search(name) and not SET.search(name):
        garment, matched = "tshirt", True

    if garment == "belt":
        return "03", "0313108"
    if garment == "scarf":
        return "03", "0313110"
    if garment == "accessory":
        return "03", "0313100"

    # Inherent gender inference for gender-specific garments when segment is omitted
    if segment is None:
        if garment in ("dress", "skirt"):
            segment = "women"
        elif garment == "suit":
            segment = "men"
        elif garment == "leggings":
            segment = "girls"
        elif garment == "baby_underwear":
            segment = "baby"

    if garment == "school" and segment not in ("women", "men"):
        # "Okul pantolonu" is children's wear even when the name does not say so
        return "03", "0312401"

    code = BASKET_CODES.get((segment, garment)) if segment and garment else None
    if code and code != "0":
        return "03", code

    # Fallback: Instead of writing "0", map to "Other articles of clothing and clothing accessories"
    return "03", "0313100"
