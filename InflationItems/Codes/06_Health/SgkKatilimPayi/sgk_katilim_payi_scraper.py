"""SGK patient copayments from the consolidated Sağlık Uygulama Tebliği (SUT).

The copayments are set by SUT, not by a market: article 1.8.1 (doctor and
dentist examination, by type of provider) and 1.8.2 (medicines, per
prescription and per extra box). mevzuat.gov.tr publishes the consolidated
text with every amendment; the script reads both articles from it every day,
so an amendment shows up as a price change on the day the page carries it.

Output: InflationItems/Datas/06_Health/SgkKatilimPayi/sgk_katilim_payi_YYYY-MM-DD.csv
with product_name, price, category_number, sub_category_number:
  0623102  examination copayment per provider type, and the surcharge for a
           second provider of the same branch within 10 days (1.8.1(1), (6))
  0611102  medicine copayment per prescription up to 3 boxes and per extra box
           (1.8.2(2)); the 10% / 20% shares of the medicine price are not prices
           and are only printed
Primary care (0 TL) and the 50% referral discount are left out: a zero price
has no price change, and the discount is a fixed share of the listed amount.
"""

import csv
import hashlib
import html
import re
import sys
from datetime import datetime
from pathlib import Path

import requests

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

URL = ("https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe"
       "?MevzuatTur=9&MevzuatNo=17229&MevzuatTertip=5")
# mevzuat.gov.tr does not answer the default python-requests User-Agent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

EXAM = "0623102"
MEDICINE = "0611102"

# 1.8.1(1) items as of RG 31/12/2026-33477: letter -> (word the item's text must
# contain, product name). A renumbering by a later amendment stops the script
# instead of shifting the names.
EXAM_ITEMS = {
    "a": ("İkinci basamak Sağlık Bakanlığı", "Muayene katılım payı: ikinci basamak resmi sağlık kuruluşu"),
    "b": ("eğitim ve araştırma", "Muayene katılım payı: Sağlık Bakanlığı eğitim ve araştırma hastanesi"),
    "c": ("basamaklandırılan", "Muayene katılım payı: Sağlık Bakanlığı üçüncü basamak hastanesi"),
    "d": ("Diş hekimliği fakülteleri bulunan Devlet", "Muayene katılım payı: devlet üniversitesi diş hekimliği fakültesi hastanesi"),
    "e": ("Tıp fakülteleri bulunan Devlet üniversitelerine ait", "Muayene katılım payı: devlet üniversitesi tıp fakültesi"),
    "f": ("Diş hekimliği fakülteleri bulunan vakıf", "Muayene katılım payı: vakıf üniversitesi diş hekimliği fakültesi hastanesi"),
    "g": ("Tıp fakülteleri bulunan vakıf", "Muayene katılım payı: vakıf üniversitesi tıp fakültesi"),
    "ğ": ("üçüncü basamak özel sağlık hizmeti sunucularında", "Muayene katılım payı: ikinci ve üçüncü basamak özel sağlık kuruluşu"),
}
SURCHARGE = "Muayene katılım payı: 10 gün içinde aynı branşta başka sağlık kuruluşu, ek tutar"
MEDICINE_ITEMS = {
    "a": ("3 kutuya kadar", "İlaç katılım payı: reçete başına, 3 kutuya kadar"),
    "b": ("ilave", "İlaç katılım payı: 3 kutudan sonraki her kutu"),
}

AMOUNT = r"(\d+(?:,\d+)?)\s*(?:\([^)]*\)\s*)?TL"


def page_text(page):
    text = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", page, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.sub(r"\s+", " ", text)


def between(text, start, end):
    a = text.index(start)
    return text[a:text.index(end, a)]


def items(paragraph, expected):
    """(name, amount) of the lettered items 'a) ... 50 TL' of a paragraph.

    Items are recognised by their words, not their letters, so a relettering
    keeps the names; an item missing or matched twice stops the script.
    """
    found = [(body, float(amount.replace(",", ".")))
             for body, amount in re.findall(rf"(?:^| )[a-hçğ]\) (.+?)[\s.…]*{AMOUNT}", paragraph)]
    rows = []
    for word, name in expected.values():
        hits = [amount for body, amount in found if word.lower() in body.lower()]
        if len(hits) != 1:
            raise ValueError(f"'{word}' matched {len(hits)} items: {found}")
        rows.append((name, hits[0]))
    return rows


def main():
    response = requests.get(URL, headers={"User-Agent": UA}, timeout=90)
    response.raise_for_status()
    text = page_text(response.text)

    try:
        art181 = between(text, "1.8.1 - Ayakta tedavide hekim", "1.8.2 - Ayakta tedavide")
        art182 = between(text, "1.8.2 - Ayakta tedavide", "1.8.3 - ")
        exam_par = between(art181, "(1)", "(2)")
        rows = [[name, price, EXAM[:2], EXAM] for name, price in items(exam_par, EXAM_ITEMS)]
        surcharge = re.search(rf"10 gün içerisinde aynı uzmanlık dalında.+?{AMOUNT} artırılarak", art181)
        if not surcharge:
            raise ValueError("1.8.1(6) surcharge not found")
        rows.append([SURCHARGE, float(surcharge.group(1).replace(",", ".")), EXAM[:2], EXAM])
        medicine_par = between(art182, "(2)", "(3)")
        rows += [[name, price, MEDICINE[:2], MEDICINE] for name, price in items(medicine_par, MEDICINE_ITEMS)]
        shares = re.findall(r"%(\d+)", between(art182, "(1)", "(2)"))
    except ValueError as exc:
        print(f"SUT text changed, CSV not written: {exc}")
        return 1

    amendments = sorted(set(re.findall(r"Değişik(?: ibare)?:RG-[\d/]+-\d+", art181 + art182)))
    print(f"1.8.1-1.8.2 sha256 {hashlib.sha256((art181 + art182).encode()).hexdigest()[:16]}, amendments {amendments}")
    print(f"medicine price shares: {shares} %")

    date = datetime.now().strftime("%Y-%m-%d")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"sgk_katilim_payi_{date}.csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["product_name", "price", "category_number", "sub_category_number"])
        writer.writerows(rows)
    for row in rows:
        print(f"  {row[3]}  {row[1]:>8.2f}  {row[0]}")
    print(f"Written: {len(rows)} rows -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
