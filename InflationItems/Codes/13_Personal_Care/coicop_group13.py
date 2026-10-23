"""
coicop_group13.py — TÜİK 2026 COICOP Classification for Group 13
(Personal Care, Social Protection and Miscellaneous Goods and Services)

Standards:
  category_number: "13"
  sub_category_number: 7-digit TÜİK basket code (e.g. 1312023 for cosmetics, 1321101 for gold)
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


# Regex rules for cosmetics and personal care products
# Priority order: specific items first, fallback to 0 when no match
COSMETICS_RULES = [
    # 1311103: Saç şekillendirme ve kurutma aletleri
    ("1311103", re.compile(r"\b(sac kurutma|fon makinesi|duzlestirici|duzlestirme|sac masasi|sekillendirici|bigudi|airwrap)\b")),
    # 1311101: Tıraş makineleri
    ("1311101", re.compile(r"\b(tiras makine|sakal kesme|sakal duzeltme|trimmer|multigroom|erkek bakim seti)\b")),
    # 1311104: Epilatör ve diğer elektrikli kişisel bakım aletleri
    ("1311104", re.compile(r"\b(epilator|epilasyon|agda makinesi|elektrikli dis fircasi|sarjli dis fircasi|agiz dusu)\b")),
    # 1312026: Tuvalet kâğıdı
    ("1312026", re.compile(r"\b(tuvalet kagidi)\b")),
    # 1312027: Kâğıt mendil, ıslak mendil
    ("1312027", re.compile(r"\b(islak mendil|islak havlu|kagit mendil|cep mendil|temizleme mendili)\b")),
    # 1312016: Diş macunu
    ("1312016", re.compile(r"\b(dis macun|dis tozu|dis beyazlatici)\b")),
    # 1312002: Diş fırçası
    ("1312002", re.compile(r"\b(dis firca|arayuz firca)\b")),
    # 1312021: Kolonya
    ("1312021", re.compile(r"\b(kolonya|cologne)\b")),
    # 1312020: Deodorant ve roll-on
    ("1312020", re.compile(r"\b(deodorant|roll on|rollon|antiperspirant)\b")),
    # 1312019: Parfüm
    ("1312019", re.compile(r"\b(parfum|perfume|\bedp\b|\bedt\b|\bedc\b|eau de parfum|eau de toilette|body mist|vucut spreyi)\b")),
    # 1312024: Güneş koruyucular
    ("1312024", re.compile(r"\b(gunes|sunscreen|sun lotion|sun spray|\bspf\b|after sun|bronzlastirici)\b")),
    # 1312025: Saç bakım ürünleri
    ("1312025", re.compile(r"\b(sampuan|shampoo|sac|tarak|sac fircasi|hair)\b")),
    # 1312017: Sıvı sabun
    ("1312017", re.compile(r"\b(sivi sabun|kopuk sabun|el sabunu)\b")),
    # 1312018: Katı sabun ve banyo / duş ürünleri
    ("1312018", re.compile(r"\b(kati sabun|banyo sabunu|dus jeli|dus kremi|banyo kopugu|banyo tuzu|\bsabun\b|body wash)\b")),
    # 1312001: Tıraş malzemeleri
    ("1312001", re.compile(r"\b(tiras|permatik|jilet|aftershave)\b")),
    # 1312030: Hijyenik ped
    ("1312030", re.compile(r"\b(hijyenik ped|gunluk ped|kadin pedi|tampon)\b")),
    # 1312023: Makyaj ve renkli kozmetik
    ("1312023", re.compile(r"\b(ruj|lip gloss|dudak parlaticisi|dudak balmi|maskara|rimel|fondoten|\boje\b|allik|far paleti|eyeliner|goz kalemi|concealer|kapatici|pudra|highlighter|aydinlatici|bronzer|kas kalemi|makyaj|kirpik|eyeshadow|blush|lipstick)\b")),
    # 1312022: Diğer kişisel bakım (Cilt bakımı, nemlendirici, krem vb.)
    ("1312022", re.compile(r"\b(krem|cream|losyon|lotion|nemlendirici|serum|tonik|tonic|peeling|maske|mask|cilt|temizleme jeli|yuz yikama|el kremi|vucut kremi|goz kremi|yuz kremi|pamuk|kulak cubugu|aseton|vazelin|agda|lip balm|balm|onarici|cilt bakim)\b")),
]


def classify_cosmetics_product(product_name: str) -> tuple[str, str]:
    """
    Classifies a cosmetics product name into (category_number, sub_category_number).
    Category is '13'. If no subcategory matches, returns ('13', '0').
    """
    normalized = normalize_text(product_name)
    for code, pattern in COSMETICS_RULES:
        if pattern.search(normalized):
            return "13", code
    # If the product does not match any subcategory, set to 0
    return "13", "0"
