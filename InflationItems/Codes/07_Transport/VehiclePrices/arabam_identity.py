"""Vehicle identity v1: structured attributes, 50,000 km bands, daily median.

Never infer fuel or transmission from advertising text. Incomplete observations
remain listing-specific; they must not silently join a known specification.
"""
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
import json
import re
from statistics import median
from urllib.parse import urljoin

from bs4 import BeautifulSoup

FIELDS = ['product_name', 'price', 'category_number', 'sub_category_number']
BAND_KM = 50_000


def clean(value):
    return ' '.join(str(value or '').split())


def listing_id(url):
    match = re.search(r'/([0-9]+)(?:[/?#]|$)', str(url))
    if not match:
        raise ValueError('Listing ID missing')
    return match[1]


def kilometres(value):
    text = clean(value).upper().removesuffix('KM').strip()
    if not re.fullmatch(r'(?:\d{1,3}(?:\.\d{3})+|\d+)', text):
        raise ValueError(f'Invalid mileage: {value}')
    return int(text.replace('.', ''))


def price(value):
    text = clean(value)
    if text.endswith('TL'):
        text = text[:-2].strip().replace('.', '').replace(',', '.')
    result = Decimal(text)
    if not result.is_finite() or result <= 0:
        raise ValueError('Invalid vehicle price')
    return result


def embedded_documents(html):
    """Decode public JSON, never evaluate page JavaScript or export member data."""
    documents = {}
    for script in BeautifulSoup(html, 'html.parser').find_all('script'):
        text = script.string or script.get_text()
        for match in re.finditer(r'\bvar\s+model\s*=\s*', text):
            try:
                model, _ = json.JSONDecoder().raw_decode(text[match.end():])
            except (ValueError, TypeError):
                continue
            if isinstance(model, dict):
                for doc in model.get('Documents', []):
                    documents[str(doc['Id'])] = doc
    return documents


def enrich(record, doc):
    """Only accept metadata from the very same observed listing/specification."""
    if (listing_id(record['URL']) != str(doc['Id']) or
        clean(record['Model']) != clean(doc['ModelName']) or
        str(record['Year']) != str(doc['Year']) or
        kilometres(record['KM']) != kilometres(doc['Km'])):
        raise ValueError('HTML metadata does not match the recorded vehicle')
    properties = {p['Key']: clean(p['Value']) for p in doc.get('DetailedProperties', [])}
    return dict(record, Fuel=properties.get('Yakıt tipi', ''),
                Transmission=properties.get('Vites tipi', ''),
                Engine=properties.get('Motor hacmi', ''),
                Power=properties.get('Motor gücü', ''),
                Drive=properties.get('Çekiş', ''))


def parse_page(html, day):
    soup = BeautifulSoup(html, 'html.parser')
    docs = embedded_documents(html)
    records = []
    for item in soup.select('tr.listing-list-item'):
        cells = item.find_all('td')
        current = item.select_one('.listing-price')
        link = item.select_one('a[href^="/ilan/"]')
        if len(cells) < 8 or current is None or link is None:
            raise ValueError('Arabam listing layout changed; no ambiguous price accepted')
        record = dict(Date_Scraped=str(day), Source='arabam.com', Category='Otomobil',
                      Model=clean(cells[1].get_text(' ', strip=True)),
                      Title=clean(cells[2].get_text(' ', strip=True)),
                      Year=clean(cells[3].get_text(' ', strip=True)),
                      KM=clean(cells[4].get_text(' ', strip=True)),
                      Price=str(price(current.get_text(' ', strip=True))),
                      URL=urljoin('https://www.arabam.com', link['href']))
        doc = docs.get(listing_id(record['URL']))
        records.append(enrich(record, doc) if doc else record)
    return records


def identity(record):
    model, year = clean(record.get('Model')), clean(record.get('Year'))
    if not model or not re.fullmatch(r'(?:19|20)\d{2}', year):
        raise ValueError('Verified model/year required; do not guess from an ad title')
    km = kilometres(record['KM'])
    low = (km // BAND_KM) * BAND_KM
    attributes = [clean(record.get(key)) for key in ('Fuel', 'Transmission', 'Engine', 'Power', 'Drive')]
    fuel, gear, engine, power, drive = attributes
    parts = [model, year, fuel or 'yakıt bilinmiyor', gear or 'vites bilinmiyor',
             engine or 'motor hacmi bilinmiyor', power or 'motor gücü bilinmiyor',
             drive or 'çekiş bilinmiyor', f'{low}-{low + BAND_KM - 1} km', 'Arabam']
    if not all(attributes):
        parts.append('eksik teknik bilgi; ilan ' + listing_id(record['URL']))
    return ' | '.join(parts)


def aggregate(records):
    """One observation per listing, then median per day and complete identity.

    Returns four-column rows and an audit of the contributing observations.
    A duplicate listing with contradictory attributes/price fails closed.
    """
    records = list(records)
    days = {clean(r.get('Date_Scraped')) for r in records}
    if len(days) != 1 or not next(iter(days), ''):
        raise ValueError('Aggregation requires exactly one observation day')
    groups, seen = defaultdict(list), {}
    for r in records:
        name, amount, ident = identity(r), price(r['Price']), listing_id(r['URL'])
        category, code = str(r.get('category_number', '7')), str(r.get('sub_category_number', '0'))
        entry = (name, amount, category, code)
        if ident in seen:
            if seen[ident] != entry:
                raise ValueError(f'Conflicting duplicate listing {ident}')
            continue
        seen[ident] = entry
        groups[(name, category, code)].append((ident, amount))
    rows, audit = [], []
    for (name, category, code), values in sorted(groups.items()):
        value = median([v for _, v in values]).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)
        rows.append(dict(zip(FIELDS, [name, str(value), category, code])))
        audit.append(dict(product_name=name, observations=len(values),
                          listing_ids=[i for i, _ in values], prices=[str(v) for _, v in values],
                          median=str(value), complete='eksik teknik bilgi' not in name))
    if len({r['product_name'] for r in rows}) != len(rows):
        raise ValueError('Conflicting classification for the same identity')
    return rows, audit
