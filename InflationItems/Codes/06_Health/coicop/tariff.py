"""Basket codes for services in official fee tariffs, by service code.

The TTB minimum fee tariff (Kav_Ttb) and the Health Ministry's public price
tariff (KSHFT) number their services with the same SUT-style codes: the code
says which chapter of the tariff a service belongs to (L1xxxxx = laboratory,
8033xx-8038xx = ultrasound, R103xxx-R104xxx = MRI ...), so the code decides
first and the name only decides inside a chapter that mixes products
(examinations, surgery, dental work). KSHFT writes the same codes with its own
prefixes (BT/MR for R, SP for P, SL for L, SG for G, S before plain numbers);
kshft_to_ttb() turns them back.

The dental chapters S401-S407 are also the sections of the İDO dental tariff,
so dental_code() codes both.

Written by Egemen for Kav_Ttb (kav_ttb_scaper.py) and ido_org, October 2026;
moved here so the three tariffs share one set of rules. Changes since,
following the broad matching principle of mapping_guide.md: CT and
angiography count as X-ray; cardiac devices, stents and catheter closures as
surgery; dentist examinations as doctor consultations in both tariffs; the
dental rules of the two tariffs were merged (mapping_guide.md, Dental services).
"""

import re

DOKTOR_MUAYENE = "0623101"
FIZIK_TEDAVI = "0623103"
AMELIYAT = "0631002"
NORMAL_DOGUM = "0631003"
SEZARYEN = "0631004"
RONTGEN = "0641001"
ULTRASON = "0641002"
MR = "0641005"
LAB = "0641008"
DIS_DOLGU = "0622902"
DIS_IMPLANT = "0622906"
KANAL_TEDAVISI = "0622907"
DIS_KURON_PROTEZ = "0622908"
NO_CODE = "0"

# CT and contrast X-ray studies are X-ray imaging; the basket's imaging subclass
# (06410) has no item of their own, so they go with the X-ray fee.
BT_CODE = RONTGEN
ANJIYO_CODE = RONTGEN
# Echocardiography is cardiac ultrasound.
ECHO_CODE = ULTRASON

# Words in a name that mean "this is a surgical operation" (names are folded:
# lower case, no Turkish letters) ...
SURGERY_WORDS = (r"ektomi|otomi\b|ostomi|plasti|onarim|replasman|by-?pass|anastomoz|"
                 r"greft|eksizyon|rezeksiyon|reduksiyon|ablasyon|operasyon|ameliyati|"
                 r"artrodez|lasik|lasek|smile|dekompresyon|\bgerme\b|liposuction|"
                 r"mastopeksi|kaldirma|kucultulmesi|daraltilmasi|\bekimi|meme implanti|"
                 r"cerrahi girisim|stent (yerlestir|uygulama|implantasyon)|embolizasyon|"
                 r"perkutan .*fistul")
# ... and words that rule it out when only the name says "surgery" (follow-up,
# care, tests, therapy, biopsies)
NOT_SURGERY = (r"anestezi|takip|takib|bakim|kanul degisim|flebotomi|konusma|rehabilitasyon|"
               r"egitim|radyonuklid|sinovektomi|biyopsi|tanisal|diyagnostik|kolposkopi|"
               r"\beswl\b|noroplasti|ameliyathane|hastaligi|rekompresyon|hiperbarik")
# Inside the operations block of the tariff everything is surgery except diagnostic
# endoscopies and small biopsies
BLOCK_EXCL = (r"tanisal|diyagnostik|kolposkopi|\beswl\b|igne biyopsi|kapali kemik biyopsi|"
              r"endometriyal biyopsi|servikal biyopsi|indirekt laringoskopi|punch|"
              r"stereotaktik biyopsi|transkateter biyopsi|trokar|ureterorenoskopi|"
              r"endoskopik tumor biyopsi|testis biyopsi|kapak veya konjonktiva biyopsi|"
              r"ligasyon veya biyopsi|bakim hizmeti|ameliyathane")
# Laboratory tests that sit outside the laboratory chapters of the tariff
LAB_NAMES = (r"^abo|coombs|cross match|antikor tanimlama|alt kan grup|titraj|adsorbsiyon|"
             r"elusyon testi|soguk aglutinin|hemoglobin kuveti|kan sekeri olcumu|"
             r"troponin i olcumu|periferik kan yaymasi|spermiogram|spermogram|"
             r"sperma degerlendirilmesi|ozel sperm|sperm mar|sperm penetrasyon|antisperm|"
             r"kruger|postkoital|mantar aranmasi|karanlik saha|smear|^kultur|cohb")
# Contrast X-ray studies that sit outside the film chapter
# ("posturografi" is a balance test, hence the word boundary)
CONTRAST_XRAY = (r"\b(vezikulografi|kolanjiyografi|kolanjiografi|sistografi|urografi|"
                 r"histerosalpingografi|miyelografi|myelografi|fistulografi|sialografi|siyalografi|"
                 r"mamografi|dakriyosistografi)\b")
# Ultrasound-guided and endoscopic ultrasound services count as ultrasound when
# they are diagnostic; therapeutic ones are not imaging fees.
GUIDED_US = r"endosonografi|endobronsial ultrasonografi|(ultrasonografi|usg) esliginde"
# Cardiology procedures (P700640-P701022): devices, stents and closures are
# operations; catheterisation and coronary angiography are imaging.
CARDIAC_SURGERY = (r"kalp pili|\bicd\b|stent|kapatilmasi|kapama|okluzyon|"
                   r"filtre|balon yerlestirilmesi|yabanci cisim cikarilmasi|perikart")
CARDIAC_IMAGING = r"anjiyografi|ventrikulografi|aortografi"


def fold(text):
    # "diş" (tooth) and "dış" (outside) would both become "dis", so mark "dış" first
    text = re.sub(r"[dD][ıI][şŞ]", "dxs", text)
    # İ/I must be handled before lower(), otherwise İ becomes "i" + a combining dot
    table = str.maketrans("ÇĞİIÖŞÜçğıöşü", "cgiiosucgiosu")
    return " ".join(text.translate(table).lower().split())


def split_code(code):
    """'530010' -> ('', 530010), 'L100000' -> ('L', 100000), 'SPR102250' -> ('SPR', 102250)"""
    m = re.match(r"^([A-Za-z]*)(\d+)$", str(code or "").strip())
    if not m:
        return "", None
    return m.group(1).upper(), int(m.group(2))


def kshft_to_ttb(code):
    """KSHFT code -> the TTB code of the same service ('BT100000' -> 'R100000')."""
    prefix, num = split_code(code)
    if num is None:
        return code
    dental = 401000 <= num <= 407999
    new = {"BT": "R", "MR": "R", "SL": "L", "SG": "G"}.get(prefix, prefix)
    if prefix == "SP" and not dental:
        new = "P"
    elif prefix == "S" and not dental and not 101900 <= num <= 102040:
        new = ""
    return f"{new}{num}"


# Dental appliances and maxillofacial prostheses are not crowns or dentures
DENTAL_APPLIANCES = (r"gece plag|splint|sine\b|stent|rehber|cad ?-?cam|okluzal|okluzyon|asindirma|"
                     r"gnatoloji|bilgisayar|aparey|apereyi|plak\b|plaklar")
MAXILLOFACIAL = r"yuz protez|goz protez|damak yarig|cene defekt|obturator|opturator|velum"


def dental_code(n, chapter):
    """Basket code of a dental service from its folded name and tariff chapter.

    The TTB dental chapters S401-S407 and the sections of the İDO tariff are
    the same: 1 diagnosis, 2 treatment and endodontics, 3 paedodontics,
    4 prosthetics, 5 oral surgery, 6 periodontics, 7 orthodontics; 0 is a
    clinic's price list, coded by name alone. The basket
    only has filling, root canal, crown/prosthesis and implant, so other dental
    work (extraction, scaling, orthodontics) stays 0.
    """
    # "(Dolgu Hariç)", "(İmplant Ücreti Hariç)": what the fee leaves out says nothing
    n = re.sub(r"\([^()]*haric[^()]*\)", " ", n)
    if re.search(r"muayene|konsultasyon", n):
        return DOKTOR_MUAYENE
    # chapter 0: a clinic's own price list, which has no chapters
    if chapter in (0, 1):
        # chairside tests and treatment planning belong to the examination
        if chapter == 1 and re.search(r"vitalite|tedavi planlamasi", n):
            return DOKTOR_MUAYENE
        if re.search(r"film|radyografi|tomografi|ortopantomograf|sialografi|siyalografi|rontgen|x-?ray", n) \
                and "analiz" not in n:
            return RONTGEN
        if "tukuruk" in n:
            return LAB
        if chapter == 1:
            return NO_CODE
    if "fizik tedavi" in n:
        return FIZIK_TEDAVI
    if re.search(r"sokum|sokme|cikar(il|t)", n):
        return NO_CODE                                   # removing fillings, posts, crowns, implants
    if chapter == 5 and re.search(r"cene kirig|acik eklem cerrahisi|genioplasti|osteotomi|tme protez", n):
        return AMELIYAT
    if re.search(r"kanal tedavisi|retreatment|kanal dolgusu tekrar|periapikal lezyon tedavisi|"
                 r"kanal ici rezorpsiyon|apikal bariyer|\bmta\b|perforasyon", n):
        return KANAL_TEDAVISI
    if "kron kirig" in n:
        return DIS_DOLGU                                 # a broken tooth crown is restored, not crowned
    if re.search(r"laminate|veneer", n):
        return DIS_KURON_PROTEZ
    if re.search(r"\bdolgu|restorasyon|kompomer|\binley\b|\bonley\b|\bpinley\b|dentin pin", n):
        return DIS_DOLGU
    if re.search(DENTAL_APPLIANCES, n) or re.search(MAXILLOFACIAL, n):
        return NO_CODE
    if chapter == 4 or re.search(r"protez|\bk(u)?ron|kopru|endokron|\bpost\b|\bpivo\b", n):
        return DIS_KURON_PROTEZ
    if "implant" in n and not re.search(r"reimplant|peri ?-?implantitis", n):
        return DIS_IMPLANT
    return NO_CODE


def classify(service_name, service_code=""):
    """Basket code of a TTB-coded service; NO_CODE when the basket has no item."""
    n = fold(service_name)
    prefix, num = split_code(service_code)
    if num is None:
        num = -1

    # fees for reading images are not an examination or a scan
    if "degerlendirme ucreti" in n:
        return NO_CODE

    # dental chapter
    if prefix in ("S", "SP") and 401000 <= num <= 407999:
        return dental_code(n, num // 1000 - 400)

    # laboratory: L, G (genetics), SL, SG codes and the 90xxxx-912xxx chapter
    # (serology, microbiology, PCR, pathology, toxicology); 911110-911147 is
    # autopsy and forensic reports
    if prefix in ("L", "G", "SL", "SG") or (
            prefix in ("", "S") and 901980 <= num <= 912890 and not 911110 <= num <= 911147):
        return LAB
    if prefix in ("", "SA") and re.search(LAB_NAMES, n):
        return LAB

    # imaging
    if prefix == "R":
        if 103000 <= num <= 104870:
            return MR
        if 100000 <= num <= 102290:
            return BT_CODE
    if prefix == "" and 801560 <= num <= 802340:
        return RONTGEN                                   # plain films and contrast studies
    if prefix == "" and num in (802900, 802910):
        return RONTGEN                                   # bone densitometry (DEXA) is X-ray
    if prefix in ("", "S") and (803310 <= num <= 803861 or num == 803410):
        return ULTRASON
    if prefix == "" and 703900 <= num <= 703910 and "ultrason" in n:
        return ULTRASON                                  # eye ultrasound
    if prefix == "" and 700590 <= num <= 700630:
        return ECHO_CODE
    if prefix in ("", "P") and 802350 <= num <= 802720 and re.search(
            r"anjiyografi|arteriyografi|venografi|aortografi|flebografi|kavagrafi|splenoportografi", n):
        return ANJIYO_CODE
    if prefix == "P" and 700640 <= num <= 701022:
        if re.search(CARDIAC_SURGERY, n):
            return AMELIYAT
        if re.search(CARDIAC_IMAGING, n):
            return ANJIYO_CODE
    if re.search(CONTRAST_XRAY, n):
        return RONTGEN
    if re.search(GUIDED_US, n) and not re.search(r"terapotik|tedavi", n):
        return ULTRASON

    # physical therapy and rehabilitation (S101900-S102040: kinesitherapy,
    # osteopathy, manipulation, mobilization)
    # KSHFT's SP915040-SP915045 arrive as P (kshft_to_ttb), hence P or SP
    if (prefix == "" and 701580 <= num <= 702510) or (prefix in ("P", "SP") and 915030 <= num <= 915045) \
            or (prefix == "S" and (num in (101900, 101910) or 102000 <= num <= 102040)) \
            or re.search(r"fizik tedavi|rehabilitasyon|ortoptik|konusma tedavisi", n) \
            and not re.search(r"psikiyatri|ruh sagligi", n):
        return FIZIK_TEDAVI

    # childbirth (not "doğumsal" = congenital, not "yenidoğan" = newborn)
    if re.search(r"sezaryen|sezeryan", n):
        return SEZARYEN
    if re.search(r"dogum\b", n):
        return NORMAL_DOGUM

    # doctor examination
    if re.search(r"muayene|konsultasyon", n) and not re.search(
            r"anestezi alt|muayene anestezisi|fundoskop|isigi|otoakustik|"
            r"kemik muayenesi|kil muayenesi|olu muayenesi|adli|rapor|yas tayini|bilimsel gorus", n):
        return DOKTOR_MUAYENE

    # surgery: the operations block of the tariff (P6xxxxx, 6042xx-6061xx = heart
    # and vessel operations) and the SPR codes are operations; elsewhere the name
    # has to say so
    if "laparotomi" in n or "torakotomi" in n:
        return AMELIYAT
    in_block = (prefix == "P" and 600000 <= num <= 621999) or prefix == "SPR" \
        or (prefix == "" and 604230 <= num <= 606154)
    if in_block:
        return NO_CODE if re.search(BLOCK_EXCL, n) else AMELIYAT
    if re.search(SURGERY_WORDS, n) and not re.search(NOT_SURGERY, n):
        return AMELIYAT

    return NO_CODE
