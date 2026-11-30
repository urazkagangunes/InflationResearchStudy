"""İyişarap'ın herkese açık kataloğundan stoktaki içecekleri günlük CSV'ye yaz.

Çıktı: product_name,price,category_number,sub_category_number.
Ürün adı yalnız kaynak başlığı ve açık hacim bilgisidir; rekolte ve teknik kimlik eklenmez.
Kodlar 02'nin coicop paketinden, ürün adı ve ürün türüne göre: tekil şaraplar
02/0212101, şarap paketleri 0/0. Paket fiyatı şişe fiyatına bölünmez. Stokta
olmayanlar, aksesuar ve hediye kartları alınmaz. Günün dosyası varsa hiçbir şey
çekilmez ya da yazılmaz. Rapor/JSON dosyası üretilmez. Python 3.9+ ve requests
gerekir.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import time
import unicodedata
from urllib.parse import urlencode, urlparse

import requests

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / 'coicop').is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402

BASE_URL = 'https://iyisarap.plus'
STORE = 'IyiSarap'
FIELDS = coicop.FIELDS
MAX_RESPONSE_BYTES = 20_000_000
MAX_RETRY_AFTER = 120
PAGE_DELAY = 1.0
WINE_TYPES = {
    'kirmizi sarap', 'beyaz sarap', 'rose sarap', 'roze sarap', 'kopuklu sarap',
    'dogal kopuklu', 'prosecco', 'sampanya', 'natural wine', 'tatli sarap',
    'yari tatli sarap', 'meyve sarabi', 'suni kopuklu', 'likor sarabi',
}
OTHER_DRINK_TYPES = {'raki', 'votka', 'viski', 'bira', 'cin', 'tekila', 'likor', 'rom'}


def normalize(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', value.casefold().replace('ı', 'i'))
                   if not unicodedata.combining(c))


def clean(value):
    return re.sub(r'\s+', ' ', str(value)).strip()


class ProductDetails(HTMLParser):
    """Read explicit labelled list items; never infer volume from shipping grams."""
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.current = []
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag == 'li':
            if self.depth == 0:
                self.current = []
            self.depth += 1

    def handle_data(self, data):
        if self.depth:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == 'li' and self.depth:
            self.depth -= 1
            if self.depth == 0:
                self.items.append(clean(' '.join(self.current)))


def details(body_html):
    parser = ProductDetails()
    parser.feed(body_html or '')
    result = {}
    for item in parser.items:
        label, separator, value = item.partition(':')
        key = normalize(clean(label))
        if separator and key == 'hacim' and clean(value):
            value = clean(value)
            if key in result and result[key] != value:
                raise ValueError(f'Çelişen ürün özelliği: {label}')
            result[key] = value
    return result


def is_drink(product_type):
    kind = normalize(clean(product_type))
    return kind in WINE_TYPES or kind == 'bundle' or kind in OTHER_DRINK_TYPES


def retry_delay(response, attempt):
    """Honor Retry-After on HTTP 429, bounded by MAX_RETRY_AFTER."""
    if response is not None and response.status_code == 429:
        header = response.headers.get('Retry-After')
        if header:
            header = header.strip()
            try:
                return max(1.0, min(float(header), float(MAX_RETRY_AFTER)))
            except ValueError:
                try:
                    dt = parsedate_to_datetime(header)
                    if dt.tzinfo is None:
                        dt = dt.replace(tzinfo=timezone.utc)
                    seconds = (dt - datetime.now(timezone.utc)).total_seconds()
                    return max(1.0, min(seconds, float(MAX_RETRY_AFTER)))
                except (TypeError, ValueError):
                    pass
    return float(attempt + 1)


def request_bytes(url):
    """Normal public GET, with bounded retries. No login, cookies or challenge bypass."""
    headers = {
        'User-Agent': 'InflationResearchStudy-price-collector/1.0',
        'Accept': 'application/json' if '/products.json?' in url else 'text/html',
    }
    for attempt in range(3):
        delay = float(attempt + 1)
        try:
            with requests.get(url, headers=headers, timeout=40, stream=True) as response:
                if response.status_code in (429, 500, 502, 503, 504):
                    if attempt == 2:
                        response.raise_for_status()
                    delay = retry_delay(response, attempt)
                else:
                    response.raise_for_status()
                    target = urlparse(response.url)
                    if target.scheme != 'https' or target.hostname != 'iyisarap.plus':
                        raise ValueError('Beklenmeyen kaynak yönlendirmesi')
                    chunks = []
                    total = 0
                    for chunk in response.iter_content(chunk_size=65536):
                        if not chunk:
                            continue
                        total += len(chunk)
                        if total > MAX_RESPONSE_BYTES:
                            raise ValueError('Kaynak yanıtı boyut sınırını aştı')
                        chunks.append(chunk)
                    return b''.join(chunks)
        except requests.HTTPError:
            raise
        except requests.RequestException:
            if attempt == 2:
                raise
        time.sleep(delay)
    raise RuntimeError('Kaynak yanıtı alınamadı')


def fetch_page(page, page_size=250):
    query = urlencode({'limit': page_size, 'page': page})
    data = json.loads(request_bytes(BASE_URL + '/products.json?' + query))
    if not isinstance(data, dict) or not isinstance(data.get('products'), list):
        raise ValueError('Ürün kataloğu biçimi değişti; CSV yazılmadı')
    products = data['products']
    if len(products) > page_size:
        raise ValueError('Kaynak sayfa boyutuna uymuyor')
    return products


def verify_currency():
    # Read currency from the homepage; /collections/all is heavily rate-limited (429).
    html = request_bytes(BASE_URL + '/').decode('utf-8')
    match = re.search(r'Shopify\.currency\s*=\s*(\{[^;]+\})\s*;', html)
    if not match or json.loads(match[1]).get('active') != 'TRY':
        raise ValueError('Kaynak para birimi TRY olarak doğrulanamadı')


def signature(products):
    return [(p.get('id'), [(v.get('id'), v.get('price'), v.get('available'))
                           for v in p.get('variants', [])]) for p in products]


def collect(fetch=fetch_page, page_size=250, max_pages=100, page_delay=None):
    if not 1 <= page_size <= 250 or max_pages < 2:
        raise ValueError('Geçersiz sayfalama sınırı')
    if page_delay is None:
        page_delay = PAGE_DELAY if fetch is fetch_page else 0.0
    seen_products, seen_variants, names = set(), set(), set()
    rows = []
    stats = Counter()
    excluded_types = Counter()
    first_page = None
    for page in range(1, max_pages + 1):
        if page > 1 and page_delay > 0:
            time.sleep(page_delay)
        products = fetch(page, page_size)
        if first_page is None:
            first_page = signature(products)
        if not products:
            if not seen_products:
                raise ValueError('Kaynak boş katalog döndürdü')
            break
        stats['catalog_pages'] += 1
        for product in products:
            product_id = product.get('id')
            if type(product_id) is not int or product_id in seen_products:
                raise ValueError('Eksik/tekrarlanan ürün kimliği; sayfalama doğrulanamadı')
            seen_products.add(product_id)
            stats['catalog_products'] += 1
            title = clean(product.get('title', ''))
            if not title:
                raise ValueError('Boş ürün adı')
            if not is_drink(product.get('product_type', '')):
                excluded_types[clean(product.get('product_type', '')) or '(boş tür)'] += 1
                stats['excluded_non_drinks_or_unknown_types'] += 1
                continue
            variants = product.get('variants')
            if not isinstance(variants, list) or not variants:
                raise ValueError(f'{title}: varyant verisi eksik')
            attrs = details(product.get('body_html'))
            for variant in variants:
                variant_id = variant.get('id')
                if type(variant_id) is not int or variant_id in seen_variants:
                    raise ValueError(f'{title}: varyant kimliği eksik/tekrarlanıyor')
                seen_variants.add(variant_id)
                if variant.get('product_id') != product_id:
                    raise ValueError(f'{title}: ürün/varyant kimliği uyuşmuyor')
                if type(variant.get('available')) is not bool:
                    raise ValueError(f'{title}: stok bilgisi belirsiz')
                if not variant['available']:
                    stats['unavailable_variants'] += 1
                    continue
                try:
                    price = Decimal(str(variant['price']))
                except (InvalidOperation, KeyError):
                    raise ValueError(f'{title}: fiyat okunamadı') from None
                if not price.is_finite() or price <= 0 or price != price.quantize(Decimal('.01')):
                    raise ValueError(f'{title}: geçersiz fiyat')
                parts = [title]
                # Variant/source identifiers still validate the catalog internally.
                # Export only an explicit volume, never vintage or other variant metadata.
                variant_title = clean(variant.get('title', ''))
                volume = variant_title if re.fullmatch(r'\d+(?:[.,]\d+)?\s*(?:cl|ml|l)', variant_title, re.I) else attrs.get('hacim')
                if volume:
                    parts.append(f'hacim: {volume}')
                name = ' | '.join(parts)
                if name in names:
                    raise ValueError(f'Tekrarlanan ürün adı: {name}')
                names.add(name)
                rows.append(dict(zip(FIELDS, coicop.row(name, f'{price:.2f}', product['product_type'], STORE))))
                stats['accepted_variants'] += 1
                if normalize(product['product_type']) == 'bundle':
                    stats['wine_packages'] += 1
    else:
        raise ValueError('Sayfalama sınırına ulaşıldı; eksik katalog yazılmadı')
    if page_delay > 0:
        time.sleep(page_delay)
    if signature(fetch(1, page_size)) != first_page:
        raise ValueError('Toplama sırasında ilk katalog sayfası değişti; yeniden deneyin')
    if not rows:
        raise ValueError('Stokta fiyatı doğrulanmış içecek bulunamadı')
    stats['excluded_types'] = dict(excluded_types)
    return sorted(rows, key=lambda row: row['product_name'].casefold()), dict(stats)


def save_csv(rows, output_dir, day):
    """Bugünün dosyası varsa FileExistsError; var olan dosya değişmez."""
    path, _ = daily.save(([row[f] for f in FIELDS] for row in rows), output_dir, STORE, day)
    return path


def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=daily.data_dir(__file__))
    args = parser.parse_args(argv)
    now = daily.now()
    target = daily.existing(args.output_dir, now.date().isoformat())
    if target:
        print(f'Bugünün dosyası var, korundu: {target}')
        return 0
    try:
        verify_currency()
        rows, stats = collect()
        day = daily.today()
        if day != now.date().isoformat():
            raise ValueError('Toplama sırasında gün değişti; tekrar çalıştırın')
        path = save_csv(rows, args.output_dir, day)
    except (OSError, ValueError, ArithmeticError) as error:
        print(f'HATA: {error}')
        return 1
    print(f'{stats["catalog_products"]} katalog ürünü, {stats["catalog_pages"]} sayfa; '
          f'{len(rows)} stoktaki içecek/paket -> {path}')
    print(f'Stokta olmayan varyant: {stats.get("unavailable_variants", 0)}; '
          f'şarap paketi (alt kategori 0): {stats.get("wine_packages", 0)}; '
          f'kapsam dışı türler: {stats["excluded_types"]}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
