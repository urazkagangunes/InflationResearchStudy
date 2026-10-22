"""Haber Gazetesi'nin Metro alkol listesini TekelList'in 12 sütunuyla kaydet.

Çalıştırma: python InflationItems/Codes/02_Alcohol_Tobacco/HaberGazetesi/habergazetesi_scraper.py
Çıktı: InflationItems/Datas/02_Alcohol_Tobacco/HaberGazetesi/habergazetesi_YYYY-MM-DD.csv
Bağımlılıklar: requests, beautifulsoup4

Kullanıcı tercihiyle yaklaşık fiyatlar doğrudan price alanına yazılır.
Bir fiyatla birlikte listelenen ayrı çeşitler aynı fiyatla ayrı satırlara
ayrılır. Özet tablosu ve yazı içindeki fiyat tekrarları alınmaz. Hacimler
ml, fiyatlar TRY cinsindedir; depozito ürün fiyatına eklenmez.
price_date, satırda fiyatın yürürlük günü belirtilmediği için boş kalır;
makalenin güncelleme tarihi fiyatın yürürlük tarihi olarak kullanılmaz.
"""

import argparse
import csv
import logging
import re
import tempfile
import unicodedata
from collections import Counter
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


SOURCE_URL = "https://www.habergazetesi.com.tr/metro-alkol-fiyatlari"
OUTPUT_DIR = Path(__file__).resolve().parents[3] / "Datas/02_Alcohol_Tobacco/HaberGazetesi"
TIMEZONE = ZoneInfo("Europe/Istanbul")
FIELDS = (
    "product_name", "price", "category_number", "sub_category_number",
    "volume_ml", "packaging_type", "package_count", "deposit_status", "category",
    "source_url", "collected_at", "price_date",
)
SUBCATEGORIES = {
    "Rakı": "0211001", "Votka": "0211002", "Viski": "0211006",
    "Şarap": "0212101", "Bira": "0213001", "Sigara": "0230101",
}
TABLE_CATEGORIES = {
    "rakı": "Rakı", "bira": "Bira", "viski": "Viski", "votka": "Votka",
    "tekila": "Tekila", "cin": "Cin", "likör / aperitif": "Likör",
    "şampanya / köpüklü şarap": "Şampanya / Köpüklü Şarap", "şarap": "Şarap",
    "rom": "Rom", "konyak": "Konyak", "vermut": "Vermut",
}
REQUIRED_CATEGORIES = {"Rakı", "Bira", "Viski", "Votka", "Tekila", "Cin", "Likör",
                       "Şampanya / Köpüklü Şarap", "Şarap"}
NUMBER = r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?"
PRICE_RE = re.compile(
    rf"(?:yaklaşık\s+)?({NUMBER})\s*(?:TL|₺)"
    rf"(?:\s*\+\s*(?:{NUMBER}\s*(?:TL|₺)\s*)?depozito)?", re.I,
)
VOLUME_RE = re.compile(r"(\d+(?:[,.]\d+)?)\s*(ml|cl|lt|l)", re.I)
PACK_RE = re.compile(r"\b(\d+)\s*(?:['’]\s*l[ıiuü]|adet(?:li)?|l[ıiuü])\b", re.I)
CHOICE = (
    r"(?:Cabernet Sauvignon|Cabernet Franc|Sauvignon Blanc|Chardonnay|"
    r"Öküzgözü|Boğazkere|Narince|Emir|Syrah|Merlot|Malbec|Kırmızı|Beyaz|Roze|Blush|"
    r"Kutu|Şişe)"
)
CHOICES_RE = re.compile(rf"\b{CHOICE}(?:\s*/\s*{CHOICE})+\b", re.I)
LOGGER = logging.getLogger("habergazetesi")


def normalize(value):
    return " ".join(unicodedata.normalize("NFC", value).split())


def key(value):
    return normalize(value).replace("İ", "i").casefold()


def parse_price(raw):
    match = PRICE_RE.fullmatch(normalize(raw))
    if not match:
        raise ValueError(f"Fiyat biçimi tanınmadı: {raw!r}")
    value = Decimal(match[1].replace(".", "").replace(",", "."))
    if value <= 0:
        raise ValueError(f"Fiyat pozitif olmalı: {raw!r}")
    return f"{value:.2f}"


def parse_volume(raw):
    match = VOLUME_RE.fullmatch(normalize(raw))
    if not match:
        raise ValueError(f"Hacim biçimi tanınmadı: {raw!r}")
    value = Decimal(match[1].replace(",", ".")) * {"ml": 1, "cl": 10, "lt": 1000, "l": 1000}[match[2].lower()]
    if value <= 0:
        raise ValueError(f"Hacim pozitif olmalı: {raw!r}")
    return format(value.normalize(), "f")


def split_products(name):
    """DLC Boğazkere / Öküzgözü -> two products, retaining the shared prefix."""
    name = normalize(name)
    match = CHOICES_RE.search(name)
    if match is None:
        if "/" in name:
            raise ValueError(f"Birlikte yazılmış ürünler ayrılamadı: {name!r}")
        return [name]
    suffix = re.sub(r"^\s+serileri\b", "", name[match.end():], flags=re.I)
    names = [normalize(name[:match.start()] + choice.strip() + suffix)
             for choice in match[0].split("/")]
    if any("/" in n for n in names):
        raise ValueError(f"Birlikte yazılmış ürünler ayrılamadı: {name!r}")
    return names


def packaging_attributes(name, raw_price):
    folded = key(name)
    packaging = ""
    if re.search(r"\bfıçı\b", folded):
        packaging = "keg"
    elif re.search(r"\bkutu\b", folded):
        packaging = "can"
    elif re.search(r"\bşişe\b", folded):
        packaging = "bottle"
    elif re.search(r"\btek yön\b", folded):
        packaging = "one_way"
    deposit = ""
    if re.search(r"\bdepozitosuz\b|\btek yön\b", folded):
        deposit = "non_returnable"
    elif re.search(r"\bdepozitolu\b", folded) or "depozito" in key(raw_price):
        deposit = "returnable"
    pack = PACK_RE.search(folded)
    return {"packaging_type": packaging, "package_count": pack[1] if pack else "",
            "deposit_status": deposit}


def parse_page(html, collected_at):
    soup = BeautifulSoup(html, "html.parser")
    article = soup.select_one(".article-text")
    if article is None:
        raise ValueError("Makale içeriği bulunamadı; sayfa yapısı değişmiş olabilir")
    rows, seen, counts = [], {}, Counter()
    summary_count = 0
    for table in article.find_all("table"):
        table_rows = table.find_all("tr")
        if not table_rows:
            raise ValueError("Boş fiyat tablosu bulundu")
        headers = [key(c.get_text(" ", strip=True)) for c in table_rows[0].find_all(["th", "td"], recursive=False)]
        heading = table.find_previous(["h2", "h3"])
        heading_text = key(heading.get_text(" ", strip=True)) if heading else ""
        if "özet" in heading_text and headers and headers[0] == "ürün":
            summary_count += len(table_rows) - 1
            continue
        if len(headers) != 3 or "hacim" not in headers[1] or "fiyat" not in headers[2]:
            raise ValueError(f"Fiyat tablosu sütunları değişmiş: {headers}")
        category = TABLE_CATEGORIES.get(headers[0])
        if category is None:
            raise ValueError(f"Tanınmayan ürün kategorisi: {headers[0]}")
        if len(table_rows) < 2:
            raise ValueError(f"{category} tablosu boş")
        for tr in table_rows[1:]:
            cells = [normalize(c.get_text(" ", strip=True)) for c in tr.find_all(["th", "td"], recursive=False)]
            if len(cells) != 3 or not all(cells):
                raise ValueError(f"Eksik ürün/fiyat satırı: {cells}")
            raw_name, raw_volume, raw_price = cells
            price, volume = parse_price(raw_price), parse_volume(raw_volume)
            for name in split_products(raw_name):
                full_name = normalize(f"{name} {raw_volume}")
                row = {
                    "product_name": full_name, "price": price,
                    "category_number": "02", "sub_category_number": SUBCATEGORIES.get(category, "0"),
                    "volume_ml": volume, **packaging_attributes(name, raw_price),
                    "category": category, "source_url": SOURCE_URL,
                    "collected_at": collected_at, "price_date": "",
                }
                identity = (key(full_name), category)
                if identity in seen:
                    if seen[identity] != {k: row[k] for k in row if k != "collected_at"}:
                        raise ValueError(f"Çelişen ürün kaydı: {full_name}")
                    continue
                seen[identity] = {k: row[k] for k in row if k != "collected_at"}
                counts[category] += 1
                rows.append(row)
    if missing := REQUIRED_CATEGORIES - counts.keys():
        raise ValueError(f"Beklenen kategoriler eksik: {sorted(missing)}")
    LOGGER.info("Kategoriler: %s; atlanan özet satırı: %d", dict(counts), summary_count)
    return sorted(rows, key=lambda row: (row["sub_category_number"], key(row["product_name"])))


def make_session():
    session = requests.Session()
    session.headers.update({"User-Agent": "InflationResearchStudy/1.0"})
    retry = Retry(total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504),
                  allowed_methods=("GET",))
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


def scrape(session, collected_at):
    response = session.get(SOURCE_URL, timeout=(10, 40))
    response.raise_for_status()
    response.encoding = "utf-8"
    return parse_page(response.text, collected_at)


def save_csv(rows, output_dir, date):
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"habergazetesi_{date}.csv"
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8-sig", newline="",
                                         dir=output_dir, suffix=".tmp", delete=False) as handle:
            temporary = Path(handle.name)
            writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    now = datetime.now(TIMEZONE)
    try:
        with make_session() as session:
            rows = scrape(session, now.isoformat(timespec="seconds"))
        path = save_csv(rows, args.output_dir, now.strftime("%Y-%m-%d"))
    except (requests.RequestException, ValueError, OSError) as error:
        LOGGER.error("Veri çekimi tamamlanamadı: %s", error)
        return 1
    LOGGER.info("%d kayıt -> %s", len(rows), path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
