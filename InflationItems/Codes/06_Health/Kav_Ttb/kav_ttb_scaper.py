"""TTB Hekimlik Uygulamaları Fiyat Tarifesi from kav.gen.tr.

The page has one table with three columns: Hizmet Adı | Hizmet Kodu | Hizmet Fiyatı.

Output: kav_ttb_YYYY-MM-DD.csv with product_name, price, category_number,
sub_category_number (COICOP). Services that match no COICOP product get 0, so
the column is never empty. Every run writes a new file named after the day it
ran, into the project's "veriler" folder (see out_dir).

How a service is matched: the TTB service code says which chapter of the tariff
it belongs to (L1xxxxx = laboratory, 8033xx-8038xx = ultrasound, R103xxx-R104xxx
= MRI ...), so the code decides first and the name only decides inside a chapter
that mixes products (examinations, surgery, dental work).
"""

import csv
import os
import re
import sys
from collections import Counter
from datetime import datetime

import requests
from bs4 import BeautifulSoup

URL = "https://www.kav.gen.tr/ttb.php"
FIELDS = ["product_name", "price", "category_number", "sub_category_number"]

CATEGORY_NUMBER = "06"  # Sağlık
NO_CODE = "0"           # written when no COICOP product fits

# Put the TTB service code (Hizmet Kodu) in the product name. The same service
# name appears under different codes, so this keeps every row unique.
CODE_IN_NAME = True

# COICOP codes of category 06 (sheet 2 of the Excel)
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

# BT (computed tomography) has no COICOP code in the Excel. Put a code here
# (e.g. RONTGEN) if you decide it belongs under one.
BT_CODE = NO_CODE

# Echocardiography (cardiac ultrasound) is counted as ultrasound; angiography and
# venography (contrast X-ray) stay 0 until you decide.
ECHO_CODE = ULTRASON
ANJIYO_CODE = NO_CODE

# Words in a name that mean "this is a surgical operation" (names are folded:
# lower case, no Turkish letters) ...
SURGERY_WORDS = (r"ektomi|otomi\b|ostomi|plasti|onarim|replasman|by-?pass|anastomoz|"
                 r"greft|eksizyon|rezeksiyon|reduksiyon|ablasyon|operasyon|ameliyati|"
                 r"artrodez|lasik|lasek|smile|dekompresyon|\bgerme\b|liposuction|"
                 r"mastopeksi|kaldirma|kucultulmesi|daraltilmasi|\bekimi|meme implanti|"
                 r"cerrahi girisim")
# ... and words that rule it out when only the name says "surgery" (follow-up,
# care, tests, therapy, biopsies)
NOT_SURGERY = (r"anestezi|takip|takib|bakim|kanul degisim|flebotomi|konusma|rehabilitasyon|"
               r"egitim|radyonuklid|sinovektomi|biyopsi|tanisal|diyagnostik|kolposkopi|"
               r"\beswl\b|noroplasti|ameliyathane")
# Inside the operations block of the tariff everything is surgery except diagnostic
# endoscopies and small biopsies
BLOCK_EXCL = (r"tanisal|diyagnostik|kolposkopi|\beswl\b|igne biyopsi|kapali kemik biyopsi|"
              r"endometriyal biyopsi|servikal biyopsi|indirekt laringoskopi|punch|"
              r"stereotaktik biyopsi|transkateter biyopsi|trokar|ureterorenoskopi|"
              r"endoskopik tumor biyopsi|testis biyopsi|kapak veya konjonktiva biyopsi|"
              r"tumorden biyopsi|ligasyon veya biyopsi|bakim hizmeti|ameliyathane")
# Laboratory tests that sit outside the laboratory chapters of the tariff
LAB_NAMES = (r"^abo|coombs|cross match|antikor tanimlama|alt kan grup|titraj|adsorbsiyon|"
             r"elusyon testi|soguk aglutinin|hemoglobin kuveti|kan sekeri olcumu|"
             r"troponin i olcumu|periferik kan yaymasi|spermiogram|spermogram|"
             r"sperma degerlendirilmesi|ozel sperm|sperm mar|sperm penetrasyon|antisperm|"
             r"kruger|postkoital|mantar aranmasi|karanlik saha|smear|^kultur|cohb")


# The daily CSV is written into the folder with this name
DATA_FOLDER = "veriler"


def out_dir():
    # Start at the folder of this script and go up until a folder called
    # "veriler" is found, so it works wherever the script sits inside the project
    # and whatever PyCharm's working directory is. If there is none, "veriler"
    # is created next to the script.
    here = os.path.dirname(os.path.abspath(__file__))
    folder = here
    while True:
        candidate = os.path.join(folder, DATA_FOLDER)
        if os.path.isdir(candidate):
            return candidate
        parent = os.path.dirname(folder)
        if parent == folder:
            break
        folder = parent
    return os.path.join(here, DATA_FOLDER)


def fold(text):
    # "diş" (tooth) and "dış" (outside) would both become "dis", so mark "dış" first
    text = re.sub(r"[dD][ıI][şŞ]", "dxs", text)
    # İ/I must be handled before lower(), otherwise İ becomes "i" + a combining dot
    table = str.maketrans("ÇĞİIÖŞÜçğıöşü", "cgiiosucgiosu")
    return " ".join(text.translate(table).lower().split())


def split_code(code):
    """'530010' -> ('', 530010), 'L100000' -> ('L', 100000), 'SPR102250' -> ('SPR', 102250)"""
    m = re.match(r"^([A-Za-z]*)(\d+)$", code.strip())
    if not m:
        return "", None
    return m.group(1).upper(), int(m.group(2))


def parse_price(text):
    # The page writes "412.00", "48", "1402.00" (dot = decimal). A Turkish style
    # "1.402,00" is handled too.
    text = re.sub(r"[^\d.,]", "", text)
    if not text:
        return None
    if "," in text and "." in text:
        text = text.replace(".", "").replace(",", ".")
    elif "," in text:
        text = text.replace(",", ".")
    try:
        return round(float(text), 2)
    except ValueError:
        return None


def dental_code(n, num):
    # Dental chapter (S401xxx-S407xxx). The Excel only has filling, root canal,
    # crown/prosthesis and implant, so other dental work (extraction, scaling,
    # orthodontics, exams) stays 0.
    if 401040 <= num <= 401150 and "film" in n:
        return RONTGEN                                   # dental X-ray films
    if re.search(r"kanal tedavisi|retreatment|periapikal lezyon tedavisi|kanal dolgusu|"
                  r"kanaldan kirik alet|kanal ici rezorpsiyon", n):
        return KANAL_TEDAVISI
    if re.search(r"dolgu|restorasyon|kompomer|inley|onley", n):
        return DIS_DOLGU
    if (404010 <= num <= 404495 and not re.search(
            r"stent|rehber|gece plagi|cad-?cam|gnatoloji|muayene|okluzal|bilgisayar", n)) \
            or re.search(r"protez|\bkron(lar)?\b|kuron|kopru|veneer", n):
        return DIS_KURON_PROTEZ
    if "implant" in n:
        return DIS_IMPLANT
    return NO_CODE


def coicop_code(service_name, service_code=""):
    n = fold(service_name)
    prefix, num = split_code(service_code)
    if num is None:
        num = -1

    # fees for reading images are not an examination or a scan
    if "degerlendirme ucreti" in n:
        return NO_CODE

    # dental chapter
    if prefix in ("S", "SP") and 401000 <= num <= 407999:
        return dental_code(n, num)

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
    if prefix in ("", "S") and (803310 <= num <= 803861 or num == 803410):
        return ULTRASON
    if prefix == "" and 703900 <= num <= 703910 and "ultrason" in n:
        return ULTRASON                                  # eye ultrasound
    if prefix == "" and 700590 <= num <= 700630:
        return ECHO_CODE
    if prefix in ("", "P") and 802350 <= num <= 802720 and re.search(
            r"anjiyografi|arteriyografi|venografi|aortografi|flebografi|kavagrafi|splenoportografi", n):
        return ANJIYO_CODE

    # physical therapy and rehabilitation (S101900-S102040: kinesitherapy,
    # osteopathy, manipulation, mobilization)
    if (prefix == "" and 701580 <= num <= 702510) or (prefix == "P" and 915030 <= num <= 915033) \
            or (prefix == "SP" and 915040 <= num <= 915045) \
            or (prefix == "S" and (num in (101900, 101910) or 102000 <= num <= 102040)) \
            or re.search(r"fizik tedavi", n):
        return FIZIK_TEDAVI

    # childbirth (not "doğumsal" = congenital, not "yenidoğan" = newborn)
    if re.search(r"sezaryen|sezeryan", n):
        return SEZARYEN
    if re.search(r"dogum\b", n):
        return NORMAL_DOGUM

    # doctor examination
    if re.search(r"muayene|konsultasyon", n) and not re.search(
            r"anestezi alt|muayene anestezisi|fundoskop|isigi|otoakustik|"
            r"kemik muayenesi|kil muayenesi|olu muayenesi", n):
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


def scrape():
    response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [fold(c.get_text(strip=True)) for c in trs[0].find_all(["th", "td"])]
        # Find the columns by their header, so a reordered table still works
        try:
            i_name = next(i for i, h in enumerate(header) if "hizmet adi" in h)
            i_code = next(i for i, h in enumerate(header) if "hizmet kodu" in h)
            i_price = next(i for i, h in enumerate(header) if "fiyat" in h)
        except StopIteration:
            continue  # not the price table

        for tr in trs[1:]:
            cells = [c.get_text(strip=True) for c in tr.find_all(["td", "th"])]
            if len(cells) <= max(i_name, i_code, i_price):
                continue
            rows.append((cells[i_name], cells[i_code], cells[i_price]))
    return rows


def main():
    raw = scrape()
    rows, skipped = [], []
    for name, code, price_text in raw:
        price = parse_price(price_text)
        if not name or price is None:
            skipped.append(f"{code} {name}: {price_text}")
            continue
        product_name = f"{name} ({code})" if CODE_IN_NAME and code else name
        rows.append((product_name, price, CATEGORY_NUMBER, coicop_code(name, code)))

    if not rows:
        print("No prices found; CSV not written.")
        sys.exit(1)

    date = datetime.now().strftime("%Y-%m-%d")
    folder = out_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"kav_ttb_{date}.csv")
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)
        writer.writerows(rows)

    for line in skipped:
        print(f"Skipped, price not readable: {line}")
    for code, count in sorted(Counter(r[3] for r in rows).items()):
        print(f"  {code}: {count} rows")
    print(f"Written: {len(rows)} services -> {path}")


if __name__ == "__main__":
    main()