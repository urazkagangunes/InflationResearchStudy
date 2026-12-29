"""
ido_org_scraper.py

TDB / İDO Ağız Diş Sağlığı Muayene ve Tedavi Ücret Tarifesi (PDF) -> CSV

The home page links the newest year's PDF, which goes up before the year begins
(2027's on 29 December 2026); a tariff is read only from its own year on.

Output: InflationItems/Datas/06_Health/ido_org/ido_org_YYYY-MM-DD.csv with
product_name, price, category_number, sub_category_number. Items are coded by
coicop with the tariff section as the category (coicop/rules.py, İDO rules);
items without a basket item get 0 in both code columns.

- price: VAT-inclusive (10%) price by default; set USE_KDV_DAHIL = False for VAT-exclusive
"""

import csv
import io
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin
from zoneinfo import ZoneInfo

import pdfplumber
import requests

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUTPUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

HOME_URL = "https://www.ido.org.tr/"
PDF_2026 = "https://www.ido.org.tr/userfiles/files/2026_Yili_Rehber_Tarife_Kitapcigi.pdf"
PDF_LINK = re.compile(r"/userfiles/files/(20\d\d)_yili_rehber_tarife[^\"'\s]*\.pdf", re.I)
STORE = "ido_org"
USE_KDV_DAHIL = True
MIN_EXPECTED_ITEMS = 250  # The PDF has ~294 items; far fewer means the PDF structure has changed

# Section headings of the tariff ("1 TEŞHİS VE TEDAVİ PLANLAMASI KDV Hariç ...")
SECTIONS = {
    1: "Teşhis ve Tedavi Planlaması",
    2: "Tedavi ve Endodonti",
    3: "Pedodonti",
    4: "Protez",
    5: "Ağız-Diş ve Çene Cerrahisi",
    6: "Periodontoloji",
    7: "Ortodonti",
}

# "1-1 Dişhekimi Muayenesi 1.500,00 1.650,00"
ITEM_START = re.compile(r"^\d{1,2}-\d{1,3}\s")
PRICE = r"\d{1,3}(?:\.\d{3})*,\d{2}"
ITEM_FULL = re.compile(rf"^(\d{{1,2}})-(\d{{1,3}})\s+(.+?)\s+({PRICE})\s+({PRICE})$")


# --- PDF reading -------------------------------------------------------------
def get(url: str) -> requests.Response:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; FiyatScraper/1.0)"}
    resp = requests.get(url, headers=headers, timeout=60)
    resp.raise_for_status()
    return resp


def tariff_url(year: int) -> str:
    links = {int(m[1]): urljoin(HOME_URL, m[0]) for m in PDF_LINK.finditer(get(HOME_URL).text)}
    in_force = [y for y in links if y <= year]
    if in_force:
        return links[max(in_force)]
    if year == 2026:
        return PDF_2026
    raise ValueError(f"{year} tarifesinin bağlantısı ana sayfada bulunamadı: {links}")


def download_pdf(url: str) -> bytes:
    resp = get(url)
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


def parse_items(lines: list[str]) -> list[list]:
    """Extracts items from lines; joins long names that wrap onto the next line."""
    items: list[list] = []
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
            price = price_dahil if USE_KDV_DAHIL else price_hariç
            items.append(coicop.row(name, price, f"{section} {SECTIONS.get(section, '')}", STORE))
            buf = None

    return items


def save_csv(items: list[list]) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    today = datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
    path = OUTPUT_DIR / f"ido_org_{today}.csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(items)
    return path


def main() -> int:
    url = tariff_url(datetime.now(ZoneInfo("Europe/Istanbul")).year)
    print(f"Tarife: {url}")
    pdf_bytes = download_pdf(url)
    items = parse_items(extract_lines(pdf_bytes))

    if len(items) < MIN_EXPECTED_ITEMS:
        print(f"HATA: sadece {len(items)} kalem okundu; PDF yapısı değişmiş olabilir.", file=sys.stderr)
        return 1

    path = save_csv(items)
    matched = sum(1 for i in items if i[3] != "0")
    print(f"{len(items)} kalem kaydedildi -> {path}")
    print(f"Alt kategori eşleşen: {matched}, eşleşmeyen (0): {len(items) - matched}")
    return 0


if __name__ == "__main__":
    sys.exit(main())