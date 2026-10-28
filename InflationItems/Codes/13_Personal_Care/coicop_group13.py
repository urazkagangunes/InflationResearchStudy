"""
coicop_group13.py — TÜİK 2026 COICOP Classification for Group 13
(Personal Care, Social Protection and Miscellaneous Goods and Services)

Standards:
  category_number: "13"
  sub_category_number: 7-digit TÜİK basket code (e.g. 1312023 for cosmetics, 1321101 for gold)

Turkish adds suffixes to the product word ("Diş Macunu", "Göz Kremi", "Yüz Maskesi"), so stems
are matched with a trailing \\w*. Short words that are the start of unrelated words ("far" in
"farklı", "kaş" in "kaşe") are matched as whole words only.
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


# Not personal care products although drug and cosmetics stores sell them: food supplements,
# sunglasses (1329111, a personal effect), laundry and room scents
NOT_COSMETICS = re.compile(r"\b(takviye edici|gida takviye\w*|gunes gozlu\w*|camasir (deterjan|yumusatici|parfum)\w*|"
                           r"oda kokusu\w*|oda spreyi)\b")

# Manual razors are often sold as "tıraş makinesi" ("Gillette Mach3 Tıraş Makinesi + 2 Yedek Başlık")
MANUAL_RAZOR = re.compile(r"\b(gill?ett?e|venus|bic|wilkinson|schick|dorco|permatik|mach ?3|fusion ?5?|comfortglide|skinguard|"
                          r"yedek\w*|\d+ bicakli)\b")
ELECTRIC = re.compile(r"\b(elektrikli|sarjli|pilli|islak (ve )?kuru|shaver|series|serisi|philips|braun|remington|ipl|epilasyon)\b")

# Regex rules for cosmetics and personal care products
# Priority order: the first rule that matches wins, so specific items come before generic words
# ("Saç Parfümü" is hair care, "Tonik Ped" skin care, "Makyaj Temizleme Suyu" skin care, "Günlük Ped Deo" a pad)
COSMETICS_RULES = [
    # 1312025: "Saç parfümü" and "kuru şampuan" are hair care, not perfume
    ("1312025", re.compile(r"\b(sac (ve vucut |bakim )?(parfum|mist)\w*|hair (mist|perfume|parfum)\w*|kuru sampuan\w*)\b")),
    # 1312022: Skin care pads, not sanitary pads ("Tonik Ped", "Peeling Pedi", "Göz Çevresi Pedi")
    ("1312022", re.compile(r"\b((tonik|toner|peeling|bakim|temizleme|pamuk|cevresi|goz|yuz|makyaj|kontrol|torpu) ped\w*|pad|pads)\b")),
    # 1311104: Epilatör ve diğer elektrikli kişisel bakım aletleri (before shavers: "Epilasyon Aleti + Tıraş Başlığı")
    ("1311104", re.compile(r"\b(epilator\w*|epilasyon (aleti|cihazi|makinesi)\w*|ipl|agda makine\w*|elektrikli dis firca\w*|"
                           r"sarjli dis firca\w*|agiz dusu\w*)\b")),
    # 1311103: Saç şekillendirme ve kurutma aletleri
    ("1311103", re.compile(r"\b(sac kurutma\w*|fon makine\w*|duzlestirici\w*|duzlestirme\w*|sac masasi|"
                           r"sac sekillendirici (makine|tarak|firca)\w*|bukle makine\w*|airwrap|sac kivirma\w*)\b")),
    # 1311101: Tıraş makineleri (manual razors are taken out first in classify_cosmetics_product)
    ("1311101", re.compile(r"\b(tiras makine\w*|sakal kesme\w*|sakal duzeltme\w*|trimmer\w*|multigroom|erkek bakim seti|"
                           r"burun kil\w*|sac kesme makine\w*)\b")),
    # 1312026: Tuvalet kâğıdı
    ("1312026", re.compile(r"\b(tuvalet kagid\w*)\b")),
    # 1312027: Kâğıt mendil, ıslak mendil
    ("1312027", re.compile(r"\b(islak mendil\w*|islak havlu\w*|kagit mendil\w*|cep mendil\w*|temizleme mendil\w*|kagit havlu\w*|pecete\w*)\b")),
    # 1312016: Diş macunu
    ("1312016", re.compile(r"\b(dis macun\w*|dis tozu|dis beyazlatici\w*|toothpaste)\b")),
    # 1312002: Diş fırçası
    ("1312002", re.compile(r"\b(dis firca\w*|arayuz firca\w*|toothbrush\w*)\b")),
    # 1312030: Hijyenik ped (before deodorant and perfume: "Günlük Ped Deo", "Parfümsüz Ped")
    ("1312030", re.compile(r"\b(hijyenik ped\w*|gunluk ped\w*|kadin ped\w*|ped|pedi|pedler\w*|tampon\w*)\b")),
    # 1312021: Kolonya (before perfume: "Rebul Kolonyası EDC")
    ("1312021", re.compile(r"\b(kolonya\w*|cologne)\b")),
    # 1312020: Deodorant ve roll-on (before perfume: "Deo Parfüm Sprey")
    ("1312020", re.compile(r"\b(deodorant\w*|deo|roll on|rollon|antiperspirant\w*)\b")),
    # 1312019: Parfüm ("parfümlü" and "parfümsüz" describe other products)
    ("1312019", re.compile(r"\b(parfum(?!lu|suz|e\b)\w*|perfume|edp|edt|edc|eau de (parfum|toilette|cologne)|body mist|vucut spreyi|"
                           r"vucut mist\w*)\b")),
    # 1312024: Güneş koruyucular named as such (before makeup: "Güneş Kremi Wonder Tint")
    ("1312024", re.compile(r"\b(gunes (kremi|koruyucu\w*|korumal\w*|losyonu|spreyi|sutu|yagi|stick\w*|jeli)|sunscreen|sun (cream|lotion|spray|stick)|"
                           r"after sun|gunes sonrasi|bronzlastirici\w*)\b")),
    # 1312022: Makeup removers and nail tools (before makeup: "Makyaj Temizleme Suyu")
    ("1312022", re.compile(r"\b(makyaj temizle\w*|makyaj silme\w*|makyaj cikar\w*|oje silici\w*|aseton\w*|tirnak makas\w*|torpu\w*|"
                           r"cimbiz\w*)\b")),
    # 1312025: Saç bakım ürünleri (before makeup: "Glycolic Gloss Şampuan", "Saç Pudrası")
    ("1312025", re.compile(r"\b(sampuan\w*|shampoo\w*|conditioner\w*|sac|saci|sacin|saclar\w*|sacli|hair|tarak\w*|pomad\w*|"
                           r"bigudi\w*|koleston\w*|boya|boyasi|boyalar\w*)\b")),
    # 1312023: Makyaj ve renkli kozmetik
    ("1312023", re.compile(r"\b(ruj|ruju|rujlar\w*|lipstick\w*|lip gloss|lipgloss|gloss|lip tint|tint|lipliner\w*|lip liner|"
                           r"lip plumper|dudak (parlatici\w*|kalem\w*|renklendirici\w*|dolgunlastirici\w*)|dudak balm\w*|"
                           r"maskara\w*|mascara\w*|rimel\w*|fondoten\w*|foundation\w*|bb krem\w*|cc krem\w*|bb cream|cc cream|"
                           r"oje|ojesi|ojeler\w*|tirnak cila\w*|kalici oje\w*|top coat|base coat|takma tirnak\w*|tirnak sticker\w*|"
                           r"allik\w*|blush\w*|far|fari|farlar\w*|far palet\w*|goz far\w*|eyeshadow\w*|eyeliner\w*|goz kalem\w*|"
                           r"kajal|concealer\w*|kapatici\w*|pudra\w*|powder|highlighter\w*|bronzer\w*|kontur\w*|(?<!eye )contour\w*|"
                           r"(likit|stick|toz|krem) aydinlatici\w*|kas (kalem\w*|maskara\w*|jel\w*|far\w*|sabitleyici\w*|pudra\w*|"
                           r"sekillendirici\w*)|brow|brows|makyaj\w*|primer\w*|kirpik\w*|lash\w*|sabitleyici sprey\w*|setting spray)\b")),
    # 1312024: Other products with sun protection (after makeup: "Foundation SPF 15" is makeup)
    ("1312024", re.compile(r"\b(spf ?\d*)\b")),
    # 1312001: Tıraş malzemeleri (before soap: "Tıraş Sabunu")
    ("1312001", re.compile(r"\b(tiras\w*|permatik\w*|jilet\w*|yedek bicak\w*|aftershave|after shave)\b")),
    # 1312017: Sıvı sabun
    ("1312017", re.compile(r"\b(sivi sabun\w*|kopuk sabun\w*|el sabun\w*)\b")),
    # 1312018: Katı sabun ve banyo / duş ürünleri
    ("1312018", re.compile(r"\b(kati sabun\w*|banyo sabun\w*|dus jel\w*|dus krem\w*|dus yag\w*|dus kopug\w*|banyo kopug\w*|"
                           r"banyo tuz\w*|banyo top\w*|sabun|sabunu|sabunlar\w*|body wash|shower gel|bath (gel|oil|foam))\b")),
    # 1312022: Diğer kişisel bakım (cilt bakımı, nemlendirici, krem, ağız bakımı vb.)
    ("1312022", re.compile(r"\b(krem|kremi|kremler\w*|cream|creme|losyon\w*|lotion|nemlendirici\w*|serum\w*|tonik\w*|tonic|"
                           r"toner\w*|essence|peeling\w*|maske|maskesi|maskeler\w*|mask|masks|cilt\w*|temizleme (jel\w*|kopug\w*|"
                           r"su\w*|sut\w*|yag\w*|balm\w*|krem\w*)|temizleyici\w*|cleanser\w*|cleansing|micellar|misel\w*|"
                           r"yuz yikama\w*|pamuk\w*|kulak cubu\w*|vazelin\w*|agda\w*|lip balm|balm|balmi|onarici\w*|kese|kesesi|"
                           r"yuz yag\w*|vucut yag\w*|masaj yag\w*|bakim yag\w*|dis ipi|gargara\w*|agiz (bakim )?suyu|dudak bakim\w*|tuy dokucu\w*|intim\w*|"
                           r"pisik\w*|ampul\w*|scrub\w*|el dezenfektan\w*|epilasyon\w*)\b")),
    # 1312023: A bare "aydınlatıcı" with no skin care word is a highlighter ("Likit Aydınlatıcı 17 Let Me Shine")
    ("1312023", re.compile(r"\baydinlatici\w*")),
]


def classify_cosmetics_product(product_name: str) -> tuple[str, str]:
    """
    Classifies a cosmetics product name into (category_number, sub_category_number).
    Category is '13'. If no subcategory matches, returns ('13', '0').
    """
    normalized = normalize_text(product_name)
    if NOT_COSMETICS.search(normalized):
        return "13", "0"
    if " tiras makine" in normalized and MANUAL_RAZOR.search(normalized) and not ELECTRIC.search(normalized):
        return "13", "1312001"
    for code, pattern in COSMETICS_RULES:
        if pattern.search(normalized):
            return "13", code
    # If the product does not match any subcategory, set to 0
    return "13", "0"
