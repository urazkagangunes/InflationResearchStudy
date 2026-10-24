"""
ido_tarife_scraper.py

TDB / İDO 2026 Ağız Diş Sağlığı Muayene ve Tedavi Ücret Tarifesi (PDF) -> CSV

Output columns (same as the other scrapers):
    product_name, price, category_number, sub_category_number

- category_number     : always "06" (Health)
- sub_category_number : COICOP code from the "Eksik Kalemler" sheet, "0" if there is no match
- price               : VAT-inclusive (10%) price by default; set USE_KDV_DAHIL = False for VAT-exclusive
"""

import csv
import io
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pdfplumber
import requests

PDF_URL = "https://www.ido.org.tr/userfiles/files/2026_Yili_Rehber_Tarife_Kitapcigi.pdf"
OUTPUT_DIR = Path("veriler")
CATEGORY_NUMBER = "06"
USE_KDV_DAHIL = True
MIN_EXPECTED_ITEMS = 250  # The PDF has ~294 items; far fewer means the PDF structure has changed

# "1-1 Dişhekimi Muayenesi 1.500,00 1.650,00"
ITEM_START = re.compile(r"^\d{1,2}-\d{1,3}\s")
PRICE = r"\d{1,3}(?:\.\d{3})*,\d{2}"
ITEM_FULL = re.compile(rf"^(\d{{1,2}})-(\d{{1,3}})\s+(.+?)\s+({PRICE})\s+({PRICE})$")

# --- Sub-category (COICOP) matching rules ---------------------------------------
RE_DOLGU = re.compile(
    r"^(amalgam|kompozit|cam ionomer|kompomer) dolgu(\s|$)|^black v kole dolgusu"
)
RE_MUAYENE = re.compile(r"^(uzman )?dişhekimi muayenesi$")
RE_BUYUK_CERRAHI = re.compile(
    r"^(çene kırığı|açık eklem cerrahisi|genioplasti|segmental osteotomi|osteotomi)"
)
RE_KURON_PROTEZ = re.compile(
    r"^(tam protez|bölümlü protez|hassas tutuculu protez|implant destekli hareketli protez"
    r"|tek parça döküm kuron|veneer kuron|implant üstü veneer kuron|jaket kuron"
    r"|tam seramik kuron|teleskop kuron|zirkonyum kron|diş üstü protezi)"
)


def tr_lower(text: str) -> str:
    """Turkish-aware lowercasing (handles the İ/I problem)."""
    return text.replace("İ", "i").replace("I", "ı").lower()


def classify(section: int, name: str) -> str:
    """Maps an item to its COICOP code; returns '0' if there is no match."""
    n = tr_lower(name)

    # 0623101 Doctor examination fee: dentist and specialist dentist examinations
    # (follow-up/control examination is excluded)
    if section == 1 and RE_MUAYENE.match(n):
        return "0623101"

    # 0641008 Laboratory test fee: saliva tests in section 1
    if section == 1 and n.startswith("tükürük"):
        return "0641008"

    # 0631002 Surgery fee: only major surgeries (jaw fracture, osteotomy, genioplasty, open joint surgery)
    if section == 5 and RE_BUYUK_CERRAHI.match(n):
        return "0631002"

    # 0641001 X-ray fee: all film / radiography items in section 1
    if section == 1 and ("film" in n or "radyografi" in n) and "tetkik" not in n:
        return "0641001"

    # 0623103 Physiotherapy fee
    if "fizik tedavi" in n:
        return "0623103"

    # 0622902 Dental filling fee: amalgam, composite, glass ionomer, compomer, Black V
    # (inlay/onlay, filling repair and filling removal are excluded)
    if section in (2, 3) and RE_DOLGU.match(n):
        return "0622902"

    # 0622907 Root canal fee (excludes the "additional canal" surcharge and dressing/removal/retreatment)
    if section in (2, 3) and "kanal tedavisi" in n and "ilave" not in n:
        return "0622907"

    # 0622906 Dental implant fee
    if section == 5 and n.startswith("kemik içi implant"):
        return "0622906"

    # 0622908 Dental crown and prosthesis fee (permanent crowns/prostheses; excludes temporary, repair, removal)
    if section == 4 and RE_KURON_PROTEZ.match(n):
        return "0622908"

    return "0"


# --- PDF reading -------------------------------------------------------------
def download_pdf(url: str) -> bytes:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; FiyatScraper/1.0)"}
    resp = requests.get(url, headers=headers, timeout=60)
    resp.raise_for_status()
    if not resp.content.startswith(b"%PDF"):
        raise ValueError("İndirilen dosya PDF değil; link değişmiş olabilir.")
    return resp.content


def extract_lines(pdf_bytes: bytes) -> list[str]:
    lines: list[str] = []
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            lines.extend(l.strip() for l in text.splitlines() if l.strip())
    return lines


def to_float(tr_number: str) -> float:
    """'1.500,00' -> 1500.0"""
    return float(tr_number.replace(".", "").replace(",", "."))


def parse_items(lines: list[str]) -> list[dict]:
    """Extracts items from lines; joins long names that wrap onto the next line."""
    items: list[dict] = []
    buf, extra = None, 0

    for line in lines:
        if ITEM_START.match(line):
            buf, extra = line, 0
        elif buf is not None:
            buf += " " + line
            extra += 1
            if extra > 3:  # don't swallow unrelated lines
                buf = None
                continue
        else:
            continue

        m = ITEM_FULL.match(buf)
        if m:
            section = int(m.group(1))
            name = re.sub(r"\s+", " ", m.group(3)).strip(" ,")
            price_hariç = to_float(m.group(4))
            price_dahil = to_float(m.group(5))
            items.append(
                {
                    "product_name": name,
                    "price": price_dahil if USE_KDV_DAHIL else price_hariç,
                    "category_number": CATEGORY_NUMBER,
                    "sub_category_number": classify(section, name),
                }
            )
            buf = None

    return items


def save_csv(items: list[dict]) -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    today = datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
    path = OUTPUT_DIR / f"ido_org_{today}.csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["product_name", "price", "category_number", "sub_category_number"],
        )
        writer.writeheader()
        writer.writerows(items)
    return path


def main() -> int:
    pdf_bytes = download_pdf(PDF_URL)
    items = parse_items(extract_lines(pdf_bytes))

    if len(items) < MIN_EXPECTED_ITEMS:
        print(f"HATA: sadece {len(items)} kalem okundu; PDF yapısı değişmiş olabilir.", file=sys.stderr)
        return 1

    path = save_csv(items)
    matched = sum(1 for i in items if i["sub_category_number"] != "0")
    print(f"{len(items)} kalem kaydedildi -> {path}")
    print(f"Alt kategori eşleşen: {matched}, eşleşmeyen (0): {len(items) - matched}")
    return 0


if __name__ == "__main__":
    sys.exit(main())