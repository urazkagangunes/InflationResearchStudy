"""Butikicki ürün ve fiyatlarını TekelList ile aynı günlük klasör düzeninde kaydet.

Çalıştırma: python InflationItems/Codes/02_Alcohol_Tobacco/Butikicki/butikicki_scraper.py
Kurulum: pip install requests beautifulsoup4
"""

import argparse
import csv
import logging
import re
import tempfile
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


BASE_URL = "https://www.butikicki.com"
API_URL = BASE_URL + "/wp-json/wc/store/v1/products"
OUTPUT_DIR = Path(__file__).resolve().parents[3] / "Datas/02_Alcohol_Tobacco/Butikicki"
TIMEZONE = ZoneInfo("Europe/Istanbul")
FIELDS = (
    "product_name", "price", "category_number", "sub_category_number",
    "volume_ml", "weight_g", "package_count", "category", "stock_status",
    "regular_price", "product_id", "variation_id", "sku", "variant",
    "source_url", "collected_at",
)
SCOPE_ROOTS = {"kitler", "anason", "aromalar", "baslarken", "setler", "5-al-az-ode"}
VOLUME_RE = re.compile(r"(?<![\d.,])\b(\d+(?:[.,]\d+)?)\s*(ml|cl|lt|litre|l)\b", re.I)
WEIGHT_RE = re.compile(r"\b(\d+(?:[.,]\d+)?)\s*(kg|gram|gr|g)\b", re.I)
PACK_RE = re.compile(r"\b(\d+)\s*(?:['’]\s*l[ıiuü]|adet\b|al\s+\d+\s+öde\b)", re.I)
LOGGER = logging.getLogger("butikicki")


def plain(value):
    # Some source descriptions contain HTML escaped twice.
    value = BeautifulSoup(str(value or ""), "html.parser").get_text(" ", strip=True)
    return " ".join(unicodedata.normalize("NFC", value).split())


def folded(value):
    return plain(value).replace("İ", "i").casefold()


def make_session():
    session = requests.Session()
    session.headers.update({"User-Agent": "InflationResearchStudy/1.0", "Accept": "application/json"})
    retry = Retry(total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504),
                  allowed_methods=("GET",), respect_retry_after_header=True)
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


def fetch_collection(session, **filters):
    """Follow API pagination and fail if a page or a product is missing."""
    products, seen = [], set()
    page, pages, total = 1, None, None
    while True:
        response = session.get(API_URL, params={
            "per_page": 100, "page": page, "orderby": "id", "order": "asc",
            "catalog_visibility": "any", **filters,
        }, timeout=(10, 40))
        response.raise_for_status()
        batch = response.json()
        if not isinstance(batch, list):
            raise ValueError("Ürün API yanıtı bir liste değil")
        reported_pages = response.headers.get("X-WP-TotalPages")
        reported_total = response.headers.get("X-WP-Total")
        if reported_pages is not None and reported_total is not None:
            current_pages, current_total = max(1, int(reported_pages)), int(reported_total)
            if pages is not None and (current_pages, current_total) != (pages, total):
                raise ValueError("Tarama sırasında ürün sayısı değişti; yeniden çalıştırın")
            pages, total = current_pages, current_total
        for product in batch:
            if not isinstance(product, dict) or not isinstance(product.get("id"), int):
                raise ValueError("API ürün kimliği eksik/geçersiz")
            if product["id"] in seen:
                raise ValueError(f"Sayfalama ürün tekrarladı: {product['id']}")
            seen.add(product["id"])
            products.append(product)
        if pages is not None:
            if page >= pages:
                if len(products) != total:
                    raise ValueError(f"Eksik API taraması: {len(products)}/{total}")
                return products
            if not batch:
                raise ValueError("Ürün sayfalarından biri boş geldi")
        elif len(batch) < 100:
            return products
        page += 1


def exclusion_reason(product):
    text = folded(product.get("short_description", "") + " " + product.get("description", ""))
    if "gıdaya uygun değildir" in text:
        return "gıda dışı bakım yağı"
    if "hediye" in folded(product.get("name")) and "otomatik" in text and "sepet" in text:
        return "koşullu sepet hediyesi"
    for category in product.get("categories", []):
        path = urlsplit(category.get("link", "")).path.strip("/").split("/")
        if category.get("slug") in SCOPE_ROOTS or (
            len(path) > 1 and path[0] == "product-category" and path[1] in SCOPE_ROOTS
        ):
            return ""
    return "alkol hazırlama/servis kategorilerinin dışında"


def price_value(product, field):
    """Use the API's current price in minor currency units, never a coupon price."""
    prices = product.get("prices")
    if not isinstance(prices, dict) or prices.get("currency_code") != "TRY":
        raise ValueError(f"TRY fiyat bilgisi eksik: {product.get('id')}")
    raw = prices.get(field)
    if raw in (None, ""):
        return ""
    unit = prices.get("currency_minor_unit")
    if not isinstance(unit, int) or not 0 <= unit <= 4 or not re.fullmatch(r"\d+", str(raw)):
        raise ValueError(f"Geçersiz fiyat: {product.get('id')}: {raw!r}")
    value = Decimal(str(raw)) / (Decimal(10) ** unit)
    return f"{value:.2f}"


def number(value, multiplier=1):
    try:
        result = Decimal(value.replace(",", ".")) * multiplier
    except InvalidOperation as exc:
        raise ValueError(f"Geçersiz ölçü: {value}") from exc
    if result <= 0:
        raise ValueError(f"Geçersiz ölçü: {value}")
    return format(result.normalize(), "f")


def volume_in_label(label):
    label = plain(label)
    for match in VOLUME_RE.finditer(label):
        # '5 Lt Uyumlu' is the target batch, not the bottle's volume.
        if re.match(r"\s*(?:uyumlu|için|bitmiş)", label[match.end():], re.I):
            continue
        return number(match[1], {"ml": 1, "cl": 10, "lt": 1000, "litre": 1000, "l": 1000}[match[2].lower()])
    return ""


def variant_attributes(parent, product):
    if parent["id"] == product["id"]:
        return []
    entry = next((v for v in parent.get("variations", []) if v["id"] == product["id"]), {})
    attributes = entry.get("attributes", []) or product.get("attributes", [])
    if attributes:
        return [{"name": plain(a["name"]), "value": plain(a.get("value"))}
                for a in attributes if a.get("value") not in (None, "")]
    # Variation objects may omit attributes. Their public links retain the selection.
    return [{"name": key.removeprefix("attribute_").removeprefix("pa_"), "value": plain(values[0])}
            for key, values in parse_qs(urlsplit(product.get("permalink", "")).query).items()
            if key.startswith("attribute_") and values[0]]


def product_volume(parent, product, attributes):
    for attr in attributes:
        if value := volume_in_label(attr["value"]):
            return value
        # This site calls Anason Yağı's ml selection 'Gramaj'. The description
        # explicitly identifies the offered 30..210 options as millilitres.
        if folded(parent["name"]) == "anason yağı" and folded(attr["name"]) == "gramaj":
            if re.search(r"30\s*ml.*210\s*ml", plain(parent.get("description", "")), re.I):
                if re.fullmatch(r"\d+", attr["value"]):
                    return number(attr["value"])
    if value := volume_in_label(plain(parent["name"])):
        return value
    if product["type"] == "simple":
        # Informational option tables on simple products do not define extra prices.
        for attr in parent.get("attributes", []):
            defaults = [t for t in attr.get("terms", []) if t.get("default")]
            if len(defaults) == 1 and (value := volume_in_label(plain(defaults[0]["name"]))):
                return value
    # Only explicit package statements, never arbitrary recipe/dosage numbers.
    description = plain(parent.get("description", ""))
    match = re.search(r"\b(\d+(?:[.,]\d+)?)\s*ml\s*['’](?:lik|lık|dir|dır)", description, re.I)
    return number(match[1]) if match else ""


def build_row(parent, product, collected_at):
    name = plain(parent["name"])
    if not name:
        raise ValueError(f"Ürün adı eksik: {parent['id']}")
    attributes = variant_attributes(parent, product)
    volume = product_volume(parent, product, attributes)
    variant = " | ".join(f"{a['name']}: {a['value']}" for a in attributes)
    if volume and not volume_in_label(name):
        name += f" ({volume} ml)"
    other_options = [a for a in attributes if not volume or folded(a["name"]) not in {"gramaj", "ebat", "hacim", "pa_ebat"}]
    if other_options:
        name += " — " + "; ".join(f"{a['name']}: {a['value']}" for a in other_options)
    weight_match = WEIGHT_RE.search(plain(parent["name"]))
    weight = number(weight_match[1], 1000 if weight_match[2].lower() == "kg" else 1) if weight_match else ""
    pack_match = PACK_RE.search(plain(parent["name"]))
    stock = product.get("is_in_stock")
    if not isinstance(stock, bool):
        raise ValueError(f"Stok bilgisi eksik: {product['id']}")
    source_url = product.get("permalink", "")
    if urlsplit(source_url).netloc != urlsplit(BASE_URL).netloc:
        raise ValueError(f"Ürün bağlantısı geçersiz: {product['id']}")
    return {
        "product_name": name, "price": price_value(product, "price"),
        "category_number": "02", "sub_category_number": "0",
        "volume_ml": volume, "weight_g": weight,
        "package_count": pack_match[1] if pack_match else "",
        "category": " | ".join(plain(c["name"]) for c in parent.get("categories", [])),
        "stock_status": "in_stock" if stock else "out_of_stock",
        "regular_price": price_value(product, "regular_price"),
        "product_id": str(parent["id"]),
        "variation_id": str(product["id"]) if parent["id"] != product["id"] else "",
        "sku": plain(product.get("sku", "")), "variant": variant,
        "source_url": source_url, "collected_at": collected_at,
    }


def scrape(session, collected_at):
    products = fetch_collection(session)
    selected, excluded = [], Counter()
    for product in products:
        reason = exclusion_reason(product)
        if reason:
            excluded[reason] += 1
            LOGGER.info("Kapsam dışı: %s (%s)", plain(product.get("name")), reason)
        else:
            if product.get("type") not in {"simple", "variable"}:
                raise ValueError(f"Desteklenmeyen ürün türü: {product['id']}")
            selected.append(product)
    variables = {p["id"]: p for p in selected if p["type"] == "variable"}
    children = defaultdict(list)
    if variables:
        variations = fetch_collection(session, type="variation", parent=",".join(map(str, sorted(variables))))
        for product in variations:
            if product.get("type") != "variation" or product.get("parent") not in variables:
                raise ValueError("API varyasyon filtresine uymayan ürün döndürdü")
            children[product["parent"]].append(product)
        for parent_id, parent in variables.items():
            expected = {v["id"] for v in parent.get("variations", [])}
            actual = {v["id"] for v in children[parent_id]}
            if not actual or expected - actual:
                raise ValueError(f"Eksik varyasyonlar: {parent_id}: {sorted(expected - actual)}")
    rows = []
    for parent in selected:
        # Only real separately priced variation objects; no Cartesian expansion
        # of selectable flavours in sets, and no minimum-price parent duplicate.
        for product in children[parent["id"]] if parent["type"] == "variable" else [parent]:
            rows.append(build_row(parent, product, collected_at))
    if not rows or not any(row["price"] for row in rows):
        raise ValueError("Fiyatlı ürün bulunamadı; CSV yazılmadı")
    names = Counter(row["product_name"] for row in rows)
    if duplicates := [name for name, count in names.items() if count > 1]:
        raise ValueError(f"Aynı adla birden fazla ürün/varyasyon var: {duplicates}")
    LOGGER.info("%d ana ürün; %d kapsamda; %d satır; kapsam dışı: %s",
                len(products), len(selected), len(rows), dict(excluded))
    return sorted(rows, key=lambda r: (folded(r["product_name"]), r["product_id"], r["variation_id"]))


def save_csv(rows, output_dir, date):
    """Atomically replace today's file after the entire scrape succeeds."""
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"butikicki_{date}.csv"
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
    LOGGER.info("Stok: %s; fiyatı boş: %d", dict(Counter(r["stock_status"] for r in rows)),
                sum(not r["price"] for r in rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
