"""
coicop_group13.py — TÜİK 2026 COICOP Classification for Group 13
(Personal Care, Social Protection and Miscellaneous Goods and Services)
"""

from __future__ import annotations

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


# Explicit non-cosmetic products sold in pharmacies/supermarkets (household cleaning, room fragrance, candles)
HOUSEHOLD_EXCLUDE = re.compile(
    r"\b(camasir (deterjan|yumusatici)\w*|bulasik (deterjan|tablet)\w*|oda kokusu\w*|oda spreyi|tutsuluk|tutsusu|oda parfumu)\b"
)

# Oral supplements / health items (not Category 13 cosmetics)
ORAL_SUPPLEMENTS = re.compile(
    r"\b(takviye edici|gida takviye\w*|multivitamin\w*|pastil\w*|tablet\w*|kapsul\w*|sase\w*|efervesan\w*|surup\w*)\b"
)

# Topical skincare indicators that override supplement detection (e.g. Vitamin C Serum)
TOPICAL_CARE = re.compile(
    r"\b(serum\w*|krem\w*|cream\w*|losyon\w*|lotion\w*|jel\w*|gel|tonik\w*|tonic|toner\w*|"
    r"maske\w*|mask\w*|peeling\w*|cilt\w*|yuz\w*|nemlendirici\w*|temizleme|cleanser\w*|"
    r"bakim yag\w*|vucut\w*|dudak\w*|sunscreen|gunes\w*)\b"
)

# Manual razors sold as "tıraş makinesi"
MANUAL_RAZOR = re.compile(
    r"\b(gill?ett?e|venus|bic|wilkinson|schick|dorco|permatik|mach ?3|fusion ?5?|comfortglide|skinguard|"
    r"yedek\w*|\d+ bicakli)\b"
)
ELECTRIC = re.compile(
    r"\b(elektrikli|sarjli|pilli|islak (ve )?kuru|shaver|series|serisi|philips|braun|remington|ipl|epilasyon)\b"
)

# ── 1329: Personal Effects Classification Rules ─────────────────────────────
PERSONAL_EFFECTS_RULES = [
    # 1329129: Baby diapers
    ("1329129", re.compile(r"\b(bebek bezi\w*|kulot bez\w*|bebek bez|diaper\w*)\b")),
    # 1329114: Baby stroller & pram
    ("1329114", re.compile(r"\b(bebek arabas\w*|puset\w*|travel sistem\w*|baston bebek arabas\w*)\b")),
    # 1329101: Travel goods (luggage, suitcase)
    ("1329101", re.compile(r"\b(valiz\w*|bavul\w*|kabin boy\w*|orta boy valiz\w*|buyuk boy valiz\w*|seyahat canta\w*|luggage|suitcase)\b")),
    # 1329106: School bag & backpack
    ("1329106", re.compile(r"\b(okul canta\w*|sirt canta\w*|beslenme canta\w*|kalem kutu\w*|backpack\w*)\b")),
    # 1329111: Sunglasses
    ("1329111", re.compile(r"\b(gunes gozlu\w*|sunglass\w*)\b")),
    # 1329104: Women's handbag (excluding small makeup pouches and wallets)
    ("1329104", re.compile(r"\b(omuz canta\w*|el canta\w*|capraz canta\w*|kadin canta\w*|baget canta\w*|kol canta\w*|handbag\w*|tote canta\w*)\b")),
]

PERSONAL_EFFECTS_EXCLUDE = re.compile(r"\b(makyaj canta\w*|cuzdan\w*|kartlik\w*|kemer\w*|bel canta\w*)\b")


def classify_personal_effect(product_name: str, product_type: str = "") -> str | None:
    """Classifies a product into 1329xxx subcategories or returns None."""
    combined = normalize_text(f"{product_name} {product_type}")
    if PERSONAL_EFFECTS_EXCLUDE.search(combined) and not any(k in combined for k in ["valiz", "bavul", "okul canta", "sirt canta", "bebek"]):
        return None
    for code, pattern in PERSONAL_EFFECTS_RULES:
        if pattern.search(combined):
            return code
    return None


# ── 1312: Cosmetics & Personal Care Classification Rules ────────────────────
COSMETICS_RULES = [
    # 1312025: Saç parfümü and kuru şampuan
    ("1312025", re.compile(r"\b(sac (ve vucut |bakim )?(parfum|mist)\w*|hair (mist|perfume|parfum)\w*|kuru sampuan\w*)\b")),
    # 1312022: Skin care pads
    ("1312022", re.compile(r"\b((tonik|toner|peeling|bakim|temizleme|pamuk|cevresi|goz|yuz|makyaj|kontrol|torpu) ped\w*|pad|pads)\b")),
    # 1311104: Epilatör ve diğer elektrikli kişisel bakım aletleri
    ("1311104", re.compile(r"\b(epilator\w*|epilasyon (aleti|cihazi|makinesi)\w*|ipl|agda makine\w*|elektrikli dis firca\w*|sarjli dis firca\w*|agiz dusu\w*)\b")),
    # 1311103: Saç şekillendirme ve kurutma aletleri
    ("1311103", re.compile(r"\b(sac kurutma\w*|fon makine\w*|duzlestirici\w*|duzlestirme\w*|sac masasi\w*|sac sekillendirici (makine|tarak|firca)\w*|bukle makine\w*|airwrap|sac kivirma\w*)\b")),
    # 1311101: Tıraş makineleri
    ("1311101", re.compile(r"\b(tiras makine\w*|sakal kesme\w*|sakal duzeltme\w*|trimmer\w*|multigroom|erkek bakim seti|burun kil\w*|sac kesme makine\w*)\b")),
    # 1312026: Tuvalet kâğıdı
    ("1312026", re.compile(r"\b(tuvalet kagid\w*)\b")),
    # 1312027: Kâğıt mendil, ıslak mendil, peçete
    ("1312027", re.compile(r"\b(islak mendil\w*|islak havlu\w*|kagit mendil\w*|cep mendil\w*|temizleme mendil\w*|kagit havlu\w*|pecete\w*)\b")),
    # 1312016: Diş macunu
    ("1312016", re.compile(r"\b(dis macun\w*|dis tozu|dis beyazlatici\w*|toothpaste)\b")),
    # 1312002: Diş fırçası
    ("1312002", re.compile(r"\b(dis firca\w*|arayuz firca\w*|toothbrush\w*)\b")),
    # 1312030: Hijyenik ped
    ("1312030", re.compile(r"\b(hijyenik ped\w*|gunluk ped\w*|kadin ped\w*|ped|pedi|pedler\w*|tampon\w*)\b")),
    # 1312021: Kolonya
    ("1312021", re.compile(r"\b(kolonya\w*|cologne)\b")),
    # 1312020: Deodorant ve roll-on
    ("1312020", re.compile(r"\b(deodorant\w*|deo|roll on|rollon|antiperspirant\w*)\b")),
    # 1312019: Parfüm (including high-end brands without explicit 'parfüm' in title)
    ("1312019", re.compile(
        r"\b(parfum(?!lu|suz|e\b)\w*|perfume|edp|edt|edc|eau de (parfum|toilette|cologne)|body mist|vucut spreyi|"
        r"vucut mist\w*|extrait de parfum|creed|kilian|aventus|angels share|sauvage|bleu de|la vie est belle)\b"
    )),
    # 1312024: Güneş koruyucular
    ("1312024", re.compile(r"\b(gunes (kremi|koruyucu\w*|korumal\w*|losyonu|spreyi|sutu|yagi|stick\w*|jeli)|sunscreen|sun (cream|lotion|spray|stick)|after sun|gunes sonrasi|bronzlastirici\w*)\b")),
    # 1312022: Makeup removers, nail tools, pads
    ("1312022", re.compile(r"\b(makyaj temizle\w*|makyaj silme\w*|makyaj cikar\w*|oje silici\w*|aseton\w*|tirnak makas\w*|torpu\w*|cimbiz\w*)\b")),
    # 1312025: Saç bakım ürünleri
    ("1312025", re.compile(
        r"\b(sampuan\w*|shampoo\w*|conditioner\w*|sac|saci|sacin|saclar\w*|sacli|hair|tarak\w*|pomad\w*|"
        r"bigudi\w*|koleston\w*|boya|boyasi|boyalar\w*|fabulous curls|isiya karsi)\b"
    )),
    # 1312023: Makyaj ve renkli kozmetik
    ("1312023", re.compile(
        r"\b(ruj|ruju|rujlar\w*|lipstick\w*|lip gloss|lipgloss|gloss|lip tint|tint|lipliner\w*|lip liner|"
        r"lip plumper|dudak (parlatici\w*|kalem\w*|renklendirici\w*|dolgunlastirici\w*)|dudak balm\w*|"
        r"maskara\w*|mascara\w*|rimel\w*|fondoten\w*|foundation\w*|bb krem\w*|cc krem\w*|bb cream|cc cream|"
        r"oje|ojesi|ojeler\w*|tirnak cila\w*|kalici oje\w*|top coat|base coat|takma tirnak\w*|tirnak sticker\w*|"
        r"allik\w*|blush\w*|far|fari|farlar\w*|far palet\w*|goz far\w*|eyeshadow\w*|eyeliner\w*|goz kalem\w*|eyepencil\w*|"
        r"kajal|concealer\w*|kapatici\w*|pudra\w*|powder|highlighter\w*|bronzer\w*|kontur\w*|contour\w*|crayon|"
        r"(likit|stick|toz|krem) aydinlatici\w*|kas (kalem\w*|maskara\w*|jel\w*|far\w*|sabitleyici\w*|pudra\w*|sekillendirici\w*)|"
        r"brow|brows|makyaj\w*|primer\w*|kirpik\w*|lash\w*|sabitleyici sprey\w*|setting spray)\b"
    )),
    # 1312024: SPF products
    ("1312024", re.compile(r"\b(spf ?\d*)\b")),
    # 1312001: Tıraş malzemeleri
    ("1312001", re.compile(r"\b(tiras\w*|permatik\w*|jilet\w*|yedek bicak\w*|aftershave|after shave)\b")),
    # 1312017: Sıvı sabun
    ("1312017", re.compile(r"\b(sivi sabun\w*|kopuk sabun\w*|el sabun\w*)\b")),
    # 1312018: Katı sabun ve banyo / duş ürünleri
    ("1312018", re.compile(
        r"\b(kati sabun\w*|banyo sabun\w*|dus jel\w*|dus krem\w*|dus yag\w*|dus kopug\w*|banyo kopug\w*|"
        r"banyo tuz\w*|banyo top\w*|sabun|sabunu|sabunlar\w*|body wash|shower gel|bath (gel|oil|foam))\b"
    )),
    # 1312022: Diğer kişisel bakım (cilt bakımı, nemlendirici, krem, vücut sütü, ağız bakımı, bakım aletleri)
    ("1312022", re.compile(
        r"\b(krem|kremi|kremler\w*|cream|creme|losyon\w*|lotion|nemlendirici\w*|serum\w*|tonik\w*|tonic|"
        r"toner\w*|essence|peeling\w*|maske|maskesi|maskeler\w*|mask|masks|cilt\w*|temizleme (jel\w*|kopug\w*|"
        r"su\w*|sut\w*|yag\w*|balm\w*|krem\w*)|temizleyici\w*|cleanser\w*|cleansing|micellar|misel\w*|"
        r"yuz yikama\w*|pamuk\w*|kulak cubu\w*|vazelin\w*|agda\w*|lip balm|balm|balmi|balsam\w*|baume\w*|onarici\w*|kese|kesesi|"
        r"yuz yag\w*|vucut yag\w*|vucut sutu\w*|masaj yag\w*|bakim yag\w*|dis ipi|gargara\w*|agiz (bakim )?suyu|"
        r"dudak bakim\w*|tuy dokucu\w*|intim\w*|pisik\w*|ampul\w*|scrub\w*|el dezenfektan\w*|firca\w*|sunger\w*|lif\w*)\b"
    )),
    # 1312023: Bare highlighter
    ("1312023", re.compile(r"\baydinlatici\w*")),
]


def classify_cosmetics_product(product_name: str) -> tuple[str, str]:
    """
    Classifies a cosmetics/drugstore product name into (category_number, sub_category_number).
    Category is always '13'.
    1. Checks if it's a personal effect (sunglasses, diapers, etc.) -> returns specific 1329xxx code.
    2. Checks if it's an out-of-scope non-cosmetic (food supplement, cleaning chemical) -> returns ('13', '0').
    3. Runs cosmetics specific rules (1312001..1312030, 1311101..1311104).
    4. If product is in a cosmetics store but unmatched, falls back to '1312022' (Other personal care products).
    """
    normalized = normalize_text(product_name)

    # 1. Personal effects check (e.g. sunglasses or baby diapers sold in Gratis/Rossmann/Watsons)
    pe_code = classify_personal_effect(product_name)
    if pe_code:
        return "13", pe_code

    # 2. Household cleaning / room scents check (always out of scope)
    if HOUSEHOLD_EXCLUDE.search(normalized):
        return "13", "0"

    # 3. Oral supplements check (unless it has clear topical skincare formulation like Vitamin C Serum/Cream)
    if ORAL_SUPPLEMENTS.search(normalized) and not TOPICAL_CARE.search(normalized):
        return "13", "0"

    # 4. Manual razors vs electric shavers
    if " tiras makine" in normalized and MANUAL_RAZOR.search(normalized) and not ELECTRIC.search(normalized):
        return "13", "1312001"

    # 5. Specific cosmetic rules
    for code, pattern in COSMETICS_RULES:
        if pattern.search(normalized):
            return "13", code

    # 6. Default for unclassified valid personal care goods -> 1312022 (Other personal care products)
    return "13", "1312022"
