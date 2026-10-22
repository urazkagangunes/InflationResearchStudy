"""İyişarap'ın herkese açık kataloğundan stoktaki içecekleri günlük CSV'ye yaz.

Çıktı: product_name,price,category_number,sub_category_number.
Tekil şaraplar 2/212101, şarap paketleri 2/0 kodunu kullanır. Paket fiyatı
şişe fiyatına bölünmez. Stokta olmayanlar, aksesuar ve hediye kartları alınmaz.
Rapor/JSON dosyası üretilmez. Python 3.9+, yalnız standart kütüphane gerekir.
"""
import argparse
from collections import Counter
import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

BASE_URL = 'https://iyisarap.plus'
FIELDS = ('product_name', 'price', 'category_number', 'sub_category_number')
TIMEZONE = ZoneInfo('Europe/Istanbul')
MAX_RESPONSE_BYTES = 20_000_000
WINE_TYPES = {
    'kirmizi sarap', 'beyaz sarap', 'rose sarap', 'roze sarap', 'kopuklu sarap',
    'dogal kopuklu', 'prosecco', 'sampanya', 'natural wine', 'tatli sarap',
    'yari tatli sarap', 'meyve sarabi', 'suni kopuklu', 'likor sarabi',
}
OTHER_DRINK_TYPES = {'raki': 211001, 'votka': 211002, 'viski': 211006,
                     'bira': 213001, 'cin': 0, 'tekila': 0, 'likor': 0, 'rom': 0}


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
        if separator and key in ('hacim', 'rekolte') and clean(value):
            value = clean(value)
            if key in result and result[key] != value:
                raise ValueError(f'Çelişen ürün özelliği: {label}')
            result[key] = value
    return result


def subcategory(product_type):
    kind = normalize(clean(product_type))
    if kind in WINE_TYPES:
        return 212101
    if kind == 'bundle':
        return 0
    return OTHER_DRINK_TYPES.get(kind)


def request_bytes(url):
    """Normal public GET, with bounded retries. No login, cookies or challenge bypass."""
    for attempt in range(3):
        try:
            request = Request(url, headers={'User-Agent': 'InflationResearchStudy-price-collector/1.0',
                                            'Accept': 'application/json' if '/products.json?' in url else 'text/html'})
            with urlopen(request, timeout=40) as response:
                target = urlparse(response.geturl())
                if target.scheme != 'https' or target.hostname != 'iyisarap.plus':
                    raise ValueError('Beklenmeyen kaynak yönlendirmesi')
                raw = response.read(MAX_RESPONSE_BYTES + 1)
                if len(raw) > MAX_RESPONSE_BYTES:
                    raise ValueError('Kaynak yanıtı boyut sınırını aştı')
                return raw
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(attempt + 1)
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
    html = request_bytes(BASE_URL + '/collections/all').decode('utf-8')
    match = re.search(r'Shopify\.currency\s*=\s*(\{[^;]+\})\s*;', html)
    if not match or json.loads(match[1]).get('active') != 'TRY':
        raise ValueError('Kaynak para birimi TRY olarak doğrulanamadı')


def signature(products):
    return [(p.get('id'), [(v.get('id'), v.get('price'), v.get('available'))
                           for v in p.get('variants', [])]) for p in products]


def collect(fetch=fetch_page, page_size=250, max_pages=100):
    if not 1 <= page_size <= 250 or max_pages < 2:
        raise ValueError('Geçersiz sayfalama sınırı')
    seen_products, seen_variants, names = set(), set(), set()
    rows = []
    stats = Counter()
    excluded_types = Counter()
    first_page = None
    for page in range(1, max_pages + 1):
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
            code = subcategory(product.get('product_type', ''))
            if code is None:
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
                variant_title = clean(variant.get('title', ''))
                if variant_title and normalize(variant_title) not in ('default title', 'default'):
                    if normalize(variant_title) not in normalize(title):
                        parts.append(variant_title)
                for label in ('hacim', 'rekolte'):
                    if label in attrs:
                        parts.append(f'{label}: {attrs[label]}')
                # Stable source identifier distinguishes equal titles and variants.
                parts.append(f'IyiSarap:{variant_id}')
                name = ' | '.join(parts)
                if name in names:
                    raise ValueError(f'Tekrarlanan ürün adı: {name}')
                names.add(name)
                rows.append({'product_name': name, 'price': f'{price:.2f}',
                             'category_number': 2, 'sub_category_number': code})
                stats['accepted_variants'] += 1
                if normalize(product['product_type']) == 'bundle':
                    stats['wine_packages'] += 1
    else:
        raise ValueError('Sayfalama sınırına ulaşıldı; eksik katalog yazılmadı')
    if signature(fetch(1, page_size)) != first_page:
        raise ValueError('Toplama sırasında ilk katalog sayfası değişti; yeniden deneyin')
    if not rows:
        raise ValueError('Stokta fiyatı doğrulanmış içecek bulunamadı')
    stats['excluded_types'] = dict(excluded_types)
    return sorted(rows, key=lambda row: row['product_name'].casefold()), dict(stats)


def default_output_dir():
    for parent in Path(__file__).resolve().parents:
        if parent.name == 'InflationItems':
            return parent / 'Datas/02_Alcohol_Tobacco/IyiSarap'
    return Path.cwd() / 'InflationItems/Datas/02_Alcohol_Tobacco/IyiSarap'


def save_csv(rows, output_dir, day, replace=False):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f'iyisarap_{day}.csv'
    temporary = None
    lock = output_dir / '.iyisarap-write.lock'
    with lock.open('x'):
        pass
    try:
        if target.exists() and not replace:
            raise FileExistsError(f'Bugünün dosyası korunuyor: {target}')
        with tempfile.NamedTemporaryFile('w', encoding='utf-8-sig', newline='',
                                         dir=output_dir, delete=False) as stream:
            temporary = Path(stream.name)
            writer = csv.DictWriter(stream, FIELDS, lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        lock.unlink(missing_ok=True)
    return target


def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=default_output_dir())
    parser.add_argument('--replace-day', action='store_true', help='Aynı günün CSV dosyasını yenile')
    args = parser.parse_args(argv)
    now = datetime.now(TIMEZONE)
    target = args.output_dir / f'iyisarap_{now.date().isoformat()}.csv'
    if target.exists() and not args.replace_day:
        print(f'Bugünün dosyası var, korundu: {target}')
        return 0
    try:
        verify_currency()
        rows, stats = collect()
        day = datetime.now(TIMEZONE).date().isoformat()
        if day != now.date().isoformat():
            raise ValueError('Toplama sırasında gün değişti; tekrar çalıştırın')
        path = save_csv(rows, args.output_dir, day, args.replace_day)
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
