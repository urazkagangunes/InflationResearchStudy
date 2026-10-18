#!/usr/bin/env python3
"""
Open-education "second university" (ikinci üniversite) fees -> CSV for the CPI project.
TÜİK item 1040002: Açıköğretim ikinci üniversite öğrenci katkı payı

Sources (each university's own official fee PDF):
    Anadolu Üniversitesi (AÖF), İstanbul Üniversitesi (AUZEF),
    Ankara Üniversitesi (ANKUZEF), Atatürk Üniversitesi (ATA AÖF)

For every source the script opens the university's fee page, finds the current
fee PDF link there (so next year's new PDF is picked up automatically), downloads
it and reads the table. If the link can't be found it uses the last known PDF.

Output : InflationItems/Datas/10_Education/Open_Education/open_education_YYYY-MM-DD.csv
Columns: product_name, price, category_number, sub_category_number
Prices are PER SEMESTER (dönemlik), as written in product_name.

Put this file in:  InflationItems/Codes/10_Education/Open_Education/

    pip install requests beautifulsoup4 pdfplumber
    python open_education.py
"""

import csv
import io
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urljoin

import pdfplumber
import requests
from bs4 import BeautifulSoup

# ---------------------------------------------------------------- settings
CATEGORY_NUMBER = 10              # 10 = Education
SUB_CATEGORY_NUMBER = 1040002     # 1040002 = Student contribution fee for open education (second degree)
DATA_SUBFOLDER = Path("Datas") / "10_Education" / "Open_Education"
COLUMNS = ["product_name", "price", "category_number", "sub_category_number"]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; StudentResearchBot/1.0; senior design project - price index)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}


# ---------------------------------------------------------------- helpers
def tr_number(text: str) -> float:
    """'3.535,00' -> 3535.0 ; '5.750' -> 5750.0"""
    return float(text.replace(".", "").replace(",", "."))


def clean_name(name: str) -> str:
    name = name.replace("*", "")
    return " ".join(name.split())


def pdf_text(pdf_bytes: bytes) -> str:
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)


def academic_year(text: str) -> str:
    m = re.search(r"(20\d\d)\s*-\s*(20\d\d)", text)
    return f"{m.group(1)}-{m.group(2)}" if m else "?"


def current_academic_year() -> str:
    """From August on, the new academic year applies (e.g. Oct 2026 -> '2026-2027')."""
    today = date.today()
    start = today.year if today.month >= 8 else today.year - 1
    return f"{start}-{start + 1}"


STALE_SOURCES = []   # filled when a PDF is from an older academic year


# ---------------------------------------------------------------- parsers
# Each parser gets the PDF text and returns a list of (level, program, price_per_semester)

def parse_anadolu(text: str):
    """Lines like '1 Acil Durum ve Afet Yönetimi ₺3.535,00' under ÖN LİSANS / LİSANS headings.
    Only the first table (YKS / İKİNCİ ÜNİVERSİTE first registration); the DGS table is skipped."""
    text = text.split("DİKEY GEÇİŞ")[0]
    rows, level = [], None
    for line in text.splitlines():
        upper = line.upper()
        if "ÖN LİSANS PROGRAMLARI" in upper:
            level = "Önlisans"
            continue
        if "LİSANS PROGRAMLARI" in upper:
            level = "Lisans"
            continue
        m = re.match(r"^\s*\d+\s+(.+?)\s*₺\s*([\d.]+,\d{2})\s*$", line)
        if m and level:
            rows.append((level, clean_name(m.group(1)), tr_number(m.group(2))))
    return rows


def parse_auzef(text: str):
    """'Programlar ve Ücretler' section: 'Coğrafya 5.750 TL' under Lisans / Önlisans headings."""
    start = text.find("Programlar ve Ücretler")
    if start == -1:
        return []
    section = text[start:].split("NOT:")[0]
    rows, level = [], None
    for line in section.splitlines():
        if line.strip().startswith("Önlisans Programları"):
            level = "Önlisans"
            continue
        if line.strip().startswith("Lisans Programları"):
            level = "Lisans"
            continue
        m = re.match(r"^\s*(.+?)\s+([\d.]+(?:,\d{2})?)\s*TL\s*$", line)
        if m and level:
            rows.append((level, clean_name(m.group(1)), tr_number(m.group(2))))
    return rows


def parse_ankuzef(text: str):
    """Only the 'AÇIKÖĞRETİM/SINAVSIZ İKİNCİ ÜNİVERSİTE' table (the other tables are distance
    programs you enter with YKS, not second-university). Rows look like:
        'Elektronik Ticaret ve Yönetimi (Lisans)' + '6.250,00 6.250,00 12.500,00'
    The first number is the fall-semester (güz) fee."""
    start = text.find("SINAVSIZ İKİNCİ ÜNİVERSİTE")
    if start == -1:
        return []
    section = text[start:]
    star = section.find("\n*")
    if star != -1:
        section = section[:star]
    rows = []
    for m in re.finditer(r"^\s*(.+?)\s*\((Lisans|Ön Lisans)\)\s*\n?\s*([\d.]+,\d{2})", section, re.MULTILINE):
        level = "Lisans" if m.group(2) == "Lisans" else "Önlisans"
        rows.append((level, clean_name(m.group(1)), tr_number(m.group(3))))
    return rows


def parse_ata(text: str):
    """Lines like 'Acil Durum ve Afet Yönetimi 3500 239.5' (material fee, katkı payı) under
    ÖN LİSANS / LİSANS headings. Stops at the 'LİSANS TAMAMLAMA' tables (not second-university).
    Programs marked '(Pasif)' take no new students, so they are skipped."""
    text = re.split(r"LİSANS TAMAMLAMA", text)[0]
    rows, level = [], None
    for line in text.splitlines():
        upper = line.upper()
        if "ÖN LİSANS PROGRAMLARI" in upper:
            level = "Önlisans"
            continue
        if "LİSANS PROGRAMLARI" in upper:
            level = "Lisans"
            continue
        m = re.match(r"^\s*(.+?)\s+(\d[\d.]*)\s+\d[\d.,]*\s*$", line)
        if m and level and "(Pasif)" not in m.group(1):
            rows.append((level, clean_name(m.group(1)), tr_number(m.group(2))))
    return rows


SOURCES = [
    {
        "name": "Anadolu Üniversitesi AÖF",
        "page": "https://www.anadolu.edu.tr/acikogretim/nasil-ogrenci-olabilirim/ogretim-giderleri",
        "link_pattern": r"aof_kilavuz/.+\.pdf",
        "fallback_pdf": "https://www.anadolu.edu.tr/uploads/anadolu/files/aof_kilavuz/6a7d60ef24a84.pdf",
        "parser": parse_anadolu,
        "min_rows": 20,
    },
    {
        "name": "İstanbul Üniversitesi AUZEF",
        "page": "https://auzef.istanbul.edu.tr/tr/",
        "link_pattern": r"ikinci-universite-kayit-kilavuzu.*\.pdf",
        "fallback_pdf": "https://cdn.istanbul.edu.tr/FileHandler2.ashx?f=2026-2027-ikinci-universite-kayit-kilavuzu_639207472009449967.pdf",
        "parser": parse_auzef,
        "min_rows": 10,
    },
    {
        "name": "Ankara Üniversitesi ANKUZEF",
        "page": "https://ankuzef.ankara.edu.tr/tr/25-ogrenci-isleri/ogrenci-isleri.html",
        "link_pattern": r"Ogrenim_ve_Materyal_Ucret.*\.pdf",
        "fallback_pdf": "https://ankuzef.ankara.edu.tr/images/2026/aday/EK-1-Ogrenim_ve_Materyal_Ucretleri20261.pdf",
        "parser": parse_ankuzef,
        "min_rows": 3,
    },
    {
        "name": "Atatürk Üniversitesi ATA AÖF",
        "page": "https://ataaof.edu.tr/s/Materyal-ucretleri",
        "link_pattern": r"materyal_ucretleri.*\.pdf",
        "fallback_pdf": "https://ataaof.edu.tr//file/materyal_ucretleri_2026.pdf",
        "parser": parse_ata,
        "min_rows": 15,
    },
]


# ---------------------------------------------------------------- downloading
def find_pdf_links(session, page_url, pattern):
    """Return PDF links on the fee page that match the pattern (newest page content first)."""
    try:
        r = session.get(page_url, headers=HEADERS, timeout=30)
        r.raise_for_status()
    except requests.RequestException as e:
        print(f"   ! fee page not reachable ({e})")
        return []
    soup = BeautifulSoup(r.content, "html.parser")
    links = []
    for a in soup.find_all("a", href=True):
        href = urljoin(r.url, a["href"].strip())
        if re.search(pattern, href, re.IGNORECASE) and href not in links:
            links.append(href)
    return links


def download_pdf(session, url):
    try:
        r = session.get(url, headers=HEADERS, timeout=60)
        r.raise_for_status()
    except requests.RequestException as e:
        print(f"   ! could not download {url} ({e})")
        return None
    if not r.content.startswith(b"%PDF"):
        print(f"   ! {url} is not a PDF")
        return None
    return r.content


def scrape_source(session, src):
    print(f"\n-> {src['name']}")
    candidates = find_pdf_links(session, src["page"], src["link_pattern"])
    if candidates:
        print(f"   found {len(candidates)} fee PDF link(s) on the page")
    else:
        print("   no PDF link found on the page, using the last known PDF")
    if src["fallback_pdf"] not in candidates:
        candidates.append(src["fallback_pdf"])

    for url in candidates[:5]:
        pdf_bytes = download_pdf(session, url)
        if not pdf_bytes:
            continue
        text = pdf_text(pdf_bytes)
        rows = src["parser"](text)
        if len(rows) >= src["min_rows"]:
            year = academic_year(text)
            print(f"   {len(rows)} programs read  |  academic year in PDF: {year}")
            print(f"   PDF: {url}")
            if year != "?" and year < current_academic_year():
                print(f"   WARNING: this PDF is for {year}, but the current academic year is "
                      f"{current_academic_year()}. The university has probably published a new PDF:")
                print(f"            find it on their site and paste its link into 'fallback_pdf' for {src['name']}.")
                STALE_SOURCES.append(f"{src['name']} ({year})")
            return rows
        print(f"   ! only {len(rows)} programs read from {url} (expected at least {src['min_rows']})")
    print(f"   WARNING: no prices from {src['name']}. The PDF layout may have changed.")
    return []


# ---------------------------------------------------------------- saving
def find_output_dir() -> Path:
    here = Path(__file__).resolve().parent
    for folder in [here, *here.parents]:
        if (folder / "Datas").is_dir():
            return folder / DATA_SUBFOLDER
    print("WARNING: 'Datas' folder not found above this script; saving next to it.", file=sys.stderr)
    return here


def main():
    session = requests.Session()
    out, seen, failed = [], set(), []

    for src in SOURCES:
        rows = scrape_source(session, src)
        if not rows:
            failed.append(src["name"])
        for level, program, price in rows:
            product_name = f"{src['name']} - {level} - {program} (Dönemlik)"
            if product_name in seen:
                continue
            seen.add(product_name)
            out.append({
                "product_name": product_name,
                "price": int(price) if price.is_integer() else round(price, 2),
                "category_number": CATEGORY_NUMBER,
                "sub_category_number": SUB_CATEGORY_NUMBER,
            })

    if not out:
        raise SystemExit("\nNo prices were read from any source; CSV not written.")

    out_dir = find_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"open_education_{date.today().isoformat()}.csv"
    with out_file.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(out)

    print("\n=== SUMMARY ===")
    print(f"Rows written: {len(out)}")
    print(f"Saved to: {out_file}")
    if failed:
        print(f"WARNING: no data from: {', '.join(failed)}")
    if STALE_SOURCES:
        print(f"WARNING: old-year PDF used for: {', '.join(STALE_SOURCES)} -> update 'fallback_pdf' (see above)")


if __name__ == "__main__":
    main()