"""EGO and ESHOT/İzmirim Kart official HTML tariff tables."""
import re
from urllib.parse import urljoin, urlparse
from common import clean, norm, row

EGO_URL = 'https://www.ego.gov.tr/tr/sayfa/2098/tasima-ucretleri'
ESHOT_URL = 'https://www.eshot.gov.tr'


def cells(tr):
    return [clean(c.get_text(' ', strip=True)) for c in tr.find_all(['td', 'th'], recursive=False)]


def parse_ego(soup):
    rows = []
    header = None
    route_number = None
    for table in soup.select('table'):
        for tr in table.select('tr'):
            values = cells(tr)
            if len(values) == 5 and [norm(x) for x in values[1:]] == ['tam', 'tam aktarma', 'indirimli', 'indirimli aktarma']:
                header = values[1:]
                continue
            if header and len(values) == 5 and any(x in norm(values[0]) for x in ['binis', 'kart ulasim']):
                for label, price in zip(header, values[1:]):
                    if norm(price) in ('-', 'yok', ''):
                        continue
                    for mode, kind in [('Otobüs', 'bus'), ('Metro/Ankaray', 'metro')]:
                        rows.append(row(f'EGO | Ankara | {mode} | {values[0]} | {label} | TL/biniş', price, kind))
            if len(values) == 7 and 'hat no' in norm(values[0]) and 'ucret' in norm(values[3]):
                route_header = values[3:]
                route_number = ''
                continue
            if route_number is not None and len(values) == 7 and values[1] and values[2]:
                if values[0]:
                    route_number = values[0]
                for label, price in zip(route_header, values[3:]):
                    if norm(price) in ('-', 'yok', ''):
                        continue
                    rows.append(row(f'EGO | Ankara | Hat {route_number} | {values[1]} | {values[2]} | {label} | TL/biniş', price, 'bus'))
    if not any('BAŞKENT KART' in r['product_name'] for r in rows):
        raise ValueError('EGO ana ücret tablosu bulunamadı')
    return rows


def parse_eshot(soup):
    rows, section, headers = [], None, None
    for tr in soup.select('table tr'):
        values = cells(tr)
        if values and re.search(r'\(\s*[A-Zİ]\s*\)\s*FİYAT TARİFESİ', values[0]):
            section = values[0]
            headers = values[1:] or None
            continue
        if section and not headers and values and any('tam' in norm(v) and '(tl)' in norm(v) for v in values):
            headers = values[1:] if not values[0] else values
            continue
        if not headers or len(values) > len(headers) + 1 or len(values) < 5:
            continue
        if not any(x in norm(values[0]) for x in ['binis', 'km basina']):
            continue
        # The İZBAN suburban tariff is beyond the requested bus/metro/tram scope.
        if 'banliyo' in norm(section):
            continue
        modes = [('Otobüs', 'bus')]
        if 'metro' in norm(section):
            modes += [('Metro', 'metro'), ('Tramvay', 'tram')]
        for label, price in zip(headers, values[1:]):
            if '(tl)' not in norm(label):
                continue  # Limits, Bilet35 counts and abonman tokens are not prices.
            if not price or norm(price) in ('-', 'ucretsiz'):
                continue
            for mode, kind in modes:
                unit = 'TL/ilave km' if 'km basina' in norm(values[0]) else 'TL/biniş'
                rows.append(row(f'ESHOT/İzmirim Kart | İzmir | {mode} | {section} | {values[0]} | {label} | {unit}', price, kind))
    if not rows:
        raise ValueError('ESHOT parasal tarife tablosu bulunamadı')
    return rows


def collect(client, source):
    if source == 'EGO':
        return parse_ego(client.soup(EGO_URL))
    home = client.soup(ESHOT_URL)
    links = {urljoin(ESHOT_URL, a['href']) for a in home.select('a[href]')
             if norm(a.get_text(' ', strip=True)) == 'ucret tarifesi'}
    if len(links) != 1:
        raise ValueError('ESHOT güncel tarife bağlantısı tekil değil')
    url = links.pop()
    if urlparse(url).hostname not in ('www.izmirimkart.com.tr', 'izmirimkart.com.tr', 'www.eshot.gov.tr'):
        raise ValueError('ESHOT beklenmeyen tarife kaynağı')
    return parse_eshot(client.soup(url))
