"""Haber Gazetesi'nin Metro alkol listesini dört sütunlu günlük CSV'ye kaydet.

Çalıştırma: python InflationItems/Codes/02_Alcohol_Tobacco/HaberGazetesi/habergazetesi_scraper.py
Çıktı: InflationItems/Datas/02_Alcohol_Tobacco/HaberGazetesi/habergazetesi_YYYY-MM-DD.csv
Bağımlılıklar: requests, beautifulsoup4

Kullanıcı tercihiyle yaklaşık fiyatlar doğrudan price alanına yazılır;
aralık olarak verilen fiyatın ("1.050–1.080 TL") ortası alınır.
Bir fiyatla birlikte listelenen ayrı çeşitler aynı fiyatla ayrı satırlara
ayrılır. Özet tablosu, 24'lü kasa hesabı, "önceki fiyat referansı" tablosu
ve yazı içindeki fiyat tekrarları alınmaz. Marka tablolarındaki şişe boyları
(ör. "Metro Jack Daniel's Fiyatları") üstteki kategori tablosundaki ürünün
adıyla yazılır. Hacimler ml, fiyatlar TRY cinsindedir; depozito ürün
fiyatına eklenmez.
price_date, satırda fiyatın yürürlük günü belirtilmediği için boş kalır;
makalenin güncelleme tarihi fiyatın yürürlük tarihi olarak kullanılmaz.
Kodlar 02'nin coicop paketinden, ürün adı ve tablonun kategorisine göre.
Günün dosyası varsa hiçbir şey çekilmez ya da yazılmaz.
"""

import argparse
import logging
import re
import sys
import unicodedata
from collections import Counter
from decimal import Decimal
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402


SOURCE_URL = "https://www.habergazetesi.com.tr/metro-alkol-fiyatlari"
STORE = "HaberGazetesi"
OUTPUT_DIR = daily.data_dir(__file__)
FIELDS = coicop.FIELDS
# Since the November 2026 rewrite the first header names the brand column
# ("Rakı markası ve çeşidi"), so the category is read from the header and the
# section heading. Sparkling wine comes before wine because both say "şarap".
CATEGORY_WORDS = [
    (r"şampanya|prosecco|köpüklü", "Şampanya / Köpüklü Şarap"),
    (r"rakı", "Rakı"), (r"bira", "Bira"), (r"viski", "Viski"), (r"votka", "Votka"),
    (r"tekila", "Tekila"), (r"cin|gin", "Cin"), (r"likör|aperitif", "Likör"),
    (r"şarap", "Şarap"), (r"rom", "Rom"), (r"konyak", "Konyak"), (r"vermut", "Vermut"),
]
REQUIRED_CATEGORIES = {"Rakı", "Bira", "Viski", "Votka", "Tekila", "Cin", "Likör", "Şarap"}
NUMBER = r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?"
PRICE_RE = re.compile(
    rf"(?:yaklaşık\s+)?({NUMBER})(?:\s*[–-]\s*({NUMBER}))?\s*(?:TL|₺)"
    rf"(?:\s*\+\s*(?:{NUMBER}\s*(?:TL|₺)\s*)?depozito)?", re.I,
)
BRAND_HEADING_RE = re.compile(r"^metro\s+(.+?)\s+fiyatları\b", re.I)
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
    numbers = [Decimal(n.replace(".", "").replace(",", ".")) for n in (match[1], match[2]) if n]
    value = sum(numbers) / len(numbers)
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


def table_category(*texts):
    for text in texts:
        for pattern, category in CATEGORY_WORDS:
            if re.search(rf"\b(?:{pattern})\b", text):
                return category
    return None


def brand_name(heading, names):
    """'Metro Jack Daniel's Fiyatları' -> the one listed product of that brand."""
    match = BRAND_HEADING_RE.match(normalize(heading))
    if match is None:
        raise ValueError(f"Marka tablosunun başlığı tanınmadı: {heading!r}")
    brand = match[1]
    listed = sorted({n for n in names if key(n).startswith(key(brand))})
    return listed[0] if len(listed) == 1 else brand


def parse_page(html, collected_at):
    soup = BeautifulSoup(html, "html.parser")
    article = soup.select_one(".article-text")
    if article is None:
        raise ValueError("Makale içeriği bulunamadı; sayfa yapısı değişmiş olabilir")
    rows, seen, counts, skipped = [], {}, Counter(), Counter()
    category, names = None, []

    def add(name, raw_volume, raw_price, category):
        price, volume = parse_price(raw_price), parse_volume(raw_volume)
        full_name = normalize(f"{name} {raw_volume}")
        category_number, sub_category_number = coicop.codes(full_name, category, STORE)
        row = {
            "product_name": full_name, "price": price,
            "category_number": category_number, "sub_category_number": sub_category_number,
            "volume_ml": volume, **packaging_attributes(name, raw_price),
            "category": category, "source_url": SOURCE_URL,
            "collected_at": collected_at, "price_date": "",
        }
        identity = (key(full_name), category)
        if identity in seen:
            if seen[identity] != {k: row[k] for k in row if k != "collected_at"}:
                raise ValueError(f"Çelişen ürün kaydı: {full_name}")
            return
        seen[identity] = {k: row[k] for k in row if k != "collected_at"}
        counts[category] += 1
        rows.append(row)

    for table in article.find_all("table"):
        table_rows = table.find_all("tr")
        if not table_rows:
            raise ValueError("Boş fiyat tablosu bulundu")
        headers = [key(c.get_text(" ", strip=True)) for c in table_rows[0].find_all(["th", "td"], recursive=False)]
        heading = table.find_previous(["h2", "h3"])
        heading_raw = heading.get_text(" ", strip=True) if heading else ""
        heading_text = key(heading_raw)
        body = [[normalize(c.get_text(" ", strip=True)) for c in tr.find_all(["th", "td"], recursive=False)]
                for tr in table_rows[1:]]
        if not body:
            raise ValueError(f"Boş tablo: {heading_raw!r}")
        if headers and (headers[0] == "alkollü içecek" or ("özet" in heading_text and headers[0] == "ürün")):
            skipped["özet"] += len(body)
            continue
        if len(headers) == 3 and "hesaplanan" in headers[2]:
            skipped["kasa hesabı"] += len(body)
            continue
        if len(headers) == 3 and "önceki" in headers[2]:
            skipped["önceki fiyat"] += len(body)
            continue
        if len(headers) == 2 and re.search(r"hacim|hacmi", headers[0]) and "fiyat" in headers[1]:
            if category is None:
                raise ValueError(f"Marka tablosundan önce kategori tablosu yok: {heading_raw!r}")
            name = brand_name(heading_raw, names)
            for cells in body:
                if len(cells) != 2 or not all(cells):
                    raise ValueError(f"Eksik hacim/fiyat satırı: {cells}")
                add(name, cells[0], cells[1], category)
            continue
        if len(headers) != 3 or "hacim" not in headers[1] or "fiyat" not in headers[2]:
            raise ValueError(f"Fiyat tablosu sütunları değişmiş: {headers}")
        category = table_category(headers[0], heading_text)
        if category is None:
            raise ValueError(f"Tanınmayan ürün kategorisi: {headers[0]} / {heading_raw}")
        names = []
        for cells in body:
            if len(cells) != 3 or not all(cells):
                raise ValueError(f"Eksik ürün/fiyat satırı: {cells}")
            raw_name, raw_volume, raw_price = cells
            for name in split_products(raw_name):
                names.append(name)
                add(name, raw_volume, raw_price, category)
    if missing := REQUIRED_CATEGORIES - counts.keys():
        raise ValueError(f"Beklenen kategoriler eksik: {sorted(missing)}")
    LOGGER.info("Kategoriler: %s; atlanan satırlar: %s", dict(counts), dict(skipped))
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
    path, _ = daily.save(([row[field] for field in FIELDS] for row in rows), output_dir, STORE, date)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    now = daily.now()
    if existing := daily.existing(args.output_dir, now.strftime("%Y-%m-%d")):
        LOGGER.info("Bugünün dosyası var, korundu: %s", existing)
        return 0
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
