"""Canonical route CSV output; preserve every positive source observation."""
from collections import Counter
import csv
import json
from decimal import Decimal
import os
from pathlib import Path
import re
import tempfile
import time
from datetime import datetime
from zoneinfo import ZoneInfo

FIELDS = ['product_name', 'price', 'category_number', 'sub_category_number']

def price_value(value):
    text = str(value).strip().replace('\xa0', ' ')
    if 'TL' in text or '₺' in text or ',' in text:
        text = text.replace('TL', '').replace('₺', '').strip()
        if not re.fullmatch(r'(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?', text):
            raise ValueError(f'Invalid Turkish price: {value!r}')
        text = text.replace('.', '').replace(',', '.')
    elif not re.fullmatch(r'\d+(?:\.\d{1,2})?', text):
        raise ValueError(f'Invalid decimal price: {value!r}')
    price = Decimal(text)
    if not price.is_finite() or price < 0:
        raise ValueError('Invalid price')
    return price

def normalize(records, source):
    if source not in ('Minibus', 'Taxi'):
        raise ValueError(f'Unsupported route source: {source}')
    rows, excluded = [], []
    for record in records:
        name = re.sub(r'\s+', ' ', record['product_name']).strip()
        price = price_value(record['price'])
        if not price:
            route = name.rsplit(' | ', 1)[-1].split('//')
            if source != 'Minibus' or len(route) != 2:
                raise ValueError(f'Unexpected zero-price row: {name}')
            start, end = (x.strip() for x in route)
            if end and not (start == end and 'Güzergah' in start):
                raise ValueError(f'Zero price on a real destination: {name}')
            excluded.append(record)
            continue
        if not name:
            raise ValueError('Empty route')
        rows.append(dict(zip(FIELDS,[name,format(price,'.2f'),'7','0732106'])))
    totals=Counter(r['product_name'] for r in rows); occurrences=Counter()
    for row in rows:
        name=row['product_name']; occurrences[name]+=1
        if totals[name]>1:
            row['product_name']=f'{name} | tarife satırı {occurrences[name]}'
    if not rows or len({r['product_name'] for r in rows})!=len(rows):
        raise ValueError('Empty output or name collision')
    return rows, excluded

def parse_route_table(table, route_name, source, *, unpublished_routes=None):
    """Require a complete priced route; an empty route must fail the whole run.

    The public table is (journey, fare) or (start, end, fare), optionally with
    the explicitly labelled UZUNLUK distance column after the fare. A page
    containing a heading-only grid or an unavailable/malformed fare is not a
    successful observation. Recognised Minibus zero-price headings can remain
    in the raw collection; normalize validates and excludes them before output.
    """
    if source not in ('Minibus', 'Taxi'):
        raise ValueError(f'Unsupported route source: {source}')
    table_rows = table.find_all('tr')
    if not table_rows:
        raise ValueError(f'Empty fare table for {route_name}')
    headings = [cell.get_text(' ', strip=True).upper() for cell in table_rows[0].find_all(['th', 'td'])]
    has_distance = len(headings) == 4 and headings[2:] == ['ÜCRET', 'UZUNLUK']
    exact_headers = headings == ['BİNİŞ YERİ', 'İNİŞ YERİ', 'ÜCRET', 'UZUNLUK']
    # This exact template is how the source represents a route for which it
    # publishes no tariff. It is not a fare and does not count as full coverage.
    # Callers must explicitly accept the diagnostic list; no silent fallback.
    if len(table_rows) == 2 and exact_headers:
        blank_cells = [cell.get_text(' ', strip=True) for cell in table_rows[1].find_all('td', recursive=False)]
        if blank_cells == ['', '', 'TL', 'KM']:
            if unpublished_routes is None:
                raise ValueError(f'Unpublished tariff must be reported explicitly: {route_name}')
            unpublished_routes.append(route_name)
            print(f'UNPUBLISHED: {source} | {route_name} | official table contains no fare', flush=True)
            return []
    records = []
    for tr in table_rows[1:]:
        cells = tr.find_all('td', recursive=False)
        if not cells and tr.find('th'):
            continue  # A repeated column header, never a data row.
        if len(cells) not in (2, 3) and not (len(cells) == 4 and has_distance):
            raise ValueError(f'Unexpected fare row width for {route_name}: {len(cells)}')
        values = [cell.get_text(strip=True) for cell in cells]
        journey = values[0] if len(values) == 2 else f'{values[0]}  //  {values[1]}'
        amount = values[1 if len(values) == 2 else 2].replace('\xa0', ' ').strip()
        price_value(amount)  # No silent skipping of nonnumeric/unavailable fares.
        records.append(dict(product_name=f'{route_name} | {journey}', price=amount))
    # Validate zero-heading shape, empty fares and at least one positive fare
    # for EACH route, before the next route can hide an incomplete result.
    normalize(records, source)
    return [(record['product_name'], record['price']) for record in records]

def write_diagnostics(source, row_count, unpublished_routes):
    summary = dict(source=source, rows=row_count, unpublished_routes=list(unpublished_routes),
                   status='failed' if not row_count else 'partial' if unpublished_routes else 'ok')
    diagnostics_root = os.environ.get('INFLATION_DIAGNOSTICS_ROOT')
    if diagnostics_root:
        folder = Path(diagnostics_root)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'route_status.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print('ROUTE_STATUS ' + json.dumps(summary, ensure_ascii=False), flush=True)
    return summary

def save(records, source, output_root=None, *, unpublished_routes=()):
    day=datetime.now(ZoneInfo('Europe/Istanbul')).date().isoformat()
    rows, excluded=normalize(records,source)
    root=Path(output_root or os.environ.get('INFLATION_DATA_ROOT') or Path(__file__).resolve().parents[3]/'Datas')
    target=root/'07_Transport/PublicTransportation'/source/f'{"minibus" if source=="Minibus" else "taxi"}_prices_{day}.csv'
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():
        raise FileExistsError(f'Existing dated file preserved: {target}')
    temporary = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8-sig', newline='',
                                         dir=target.parent, prefix='.route-', suffix='.tmp',
                                         delete=False) as handle:
            temporary = Path(handle.name)
            writer=csv.DictWriter(handle,FIELDS,lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
            handle.flush()
            os.fsync(handle.fileno())
        # The temporary is on the same filesystem. Link is atomic and fails if
        # a competing process already published the date; unlike replace(), it
        # cannot overwrite an existing observation.
        os.link(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f'Saved {len(rows)} rows to {target}; excluded {len(excluded)} zero-price route headings')
    write_diagnostics(source, len(rows), unpublished_routes)
    return target

def bound_requests(session):
    request=session.request
    def bounded(method,url,**kwargs):
        import requests
        kwargs.setdefault('timeout',(10,30))
        for attempt in range(2):
            try:return request(method,url,**kwargs)
            except (requests.ConnectionError,requests.Timeout):
                if attempt:raise
                time.sleep(2)
    session.request=bounded
    return session
