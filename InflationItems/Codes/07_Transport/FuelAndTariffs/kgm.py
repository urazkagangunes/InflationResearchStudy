"""KGM bridge and motorway PDF tables; distances/diagonal maxima excluded."""
import io
import re
from urllib.parse import urljoin, urlparse
import pdfplumber
from common import clean, norm, row

URL = 'https://www.kgm.gov.tr/Sayfalar/KGM/SiteTr/Otoyollar/UcretlerYeni.aspx'


def bridge_tables(tables, title):
    rows = []
    for table in tables:
        for values in table:
            if not values or clean(values[0]) not in ('1', '2', '3', '4', '5', '6'):
                continue
            # FSM PDF has an extra legacy column: use the explicitly titled bridge fee.
            index = 2 if len(values) == 4 else 1 if len(values) == 2 else None
            if index is None:
                raise ValueError('KGM köprü tablosu sütunları değişti')
            rows.append(row(f'KGM | {title} | Araç sınıfı {clean(values[0])} | TL/geçiş', values[index], 'bridge'))
    if len(rows) != 6:
        raise ValueError('KGM köprü tablosunda altı araç sınıfı doğrulanamadı')
    return rows


def matrix_table(table, title):
    header_index = next((i for i, r in enumerate(table[:5])
                         if any(norm(v) in ('sinif', 'arac sinifi') for v in r)), None)
    if header_index is None:
        return []
    header = table[header_index]
    class_col = next(i for i, v in enumerate(header) if norm(v) in ('sinif', 'arac sinifi'))
    station_col = class_col - 1
    exit_start = class_col + 1
    exits = header[exit_start:]
    start = header_index + 1
    if norm(exits[0]) == 'cikis giseleri':
        exits = table[start][exit_start:]
        start += 1
    exits = [clean(v) for v in exits]
    if not all(exits) or len(exits) < 2:
        raise ValueError('KGM çıkış gişeleri bölünemedi')
    origin_parts, rows, groups, block = [], [], {}, []
    for values in table[start:]:
        if len(values) != len(header):
            raise ValueError('KGM satır genişliği değişti')
        label = clean(values[station_col])
        cls = clean(values[class_col])
        if label and not label.lower().startswith('not'):
            origin_parts.append(label)
        if cls not in ('1', '2', '3', '4', '5', '6'):
            continue  # km-distance rows are never monetary rows.
        block.append((cls, values[exit_start:]))
        if cls != '6':
            continue
        if [c for c, _ in block] != list('123456'):
            raise ValueError('KGM araç sınıfları sıralaması değişti')
        origin = clean(' '.join(dict.fromkeys(origin_parts)))
        origin_parts = []
        if not origin:
            raise ValueError('KGM giriş gişesi okunamadı')
        groups[origin] = set('123456')
        for cls, prices in block:
            for destination, price in zip(exits, prices):
                if not clean(price) or re.fullmatch(r'0(?:[,.]0+)?', clean(price)):
                    continue  # Explicit zero means a free crossing, not missing data.
                key = lambda s: re.sub(r'\s*\(g\d+\)', '', norm(s)).replace(' ', '')
                if key(origin) == key(destination):
                    continue
                if 'kumkisik' in norm(origin) and 'kumkisik' in norm(destination):
                    continue
                rows.append(row(f'KGM | {title} | giriş: {origin} | çıkış: {destination} | Araç sınıfı {cls} | TL/geçiş', price, 'motorway'))
        block = []
    if block:
        raise ValueError('KGM son araç sınıfı grubu eksik')
    if not rows or any(classes != set('123456') for classes in groups.values()):
        raise ValueError('KGM güzergâh/araç sınıfı tablosu eksik')
    return rows


def aydin_denizli(page, title):
    """The colored PDF has broken cell borders; use aligned text with strict counts."""
    stations = ['AYDIN ALIN', 'KÖŞK', 'YENİ PAZAR', 'NAZİLLİ', 'KUYUCAK', 'BUHARKENT',
                'SARAYKÖY', 'KUMKISIK-A', 'KUMKISIK-B', 'PAMUKKALE', 'KOCABAŞ']
    words = page.extract_words(x_tolerance=1, y_tolerance=1)
    head = next(w for w in words if w['text'] == 'SINIF')
    x = (head['x0'] + head['x1']) / 2
    classes = sorted([w for w in words if w['text'] in list('123456')
                      and w['x0'] <= x <= w['x1'] and w['top'] > head['bottom']], key=lambda w: w['top'])
    if len(classes) != len(stations) * 6:
        raise ValueError('Aydın-Denizli tablo boyutu değişti')
    header_text = ''.join(norm(w['text']) for w in sorted(
        [w for w in words if w['x0'] > head['x1'] and head['bottom'] - 0.1 <= w['top'] < classes[0]['top']],
        key=lambda w: w['x0']))
    key = lambda s: norm(s).replace(' ', '')
    if not all(key(station) in header_text for station in stations):
        raise ValueError('Aydın-Denizli çıkış başlıkları değişti')
    rows = []
    for index, station in enumerate(stations):
        block = classes[index * 6:index * 6 + 6]
        if [w['text'] for w in block] != list('123456'):
            raise ValueError('Aydın-Denizli sınıf sırası değişti')
        label = clean(' '.join(w['text'] for w in sorted(
            [w for w in words if 60 < w['x0'] < head['x0'] and block[0]['top'] <= w['top'] <= block[-1]['bottom']],
            key=lambda w: (w['top'], w['x0']))))
        if key(label) != key(station):
            raise ValueError(f'Aydın-Denizli giriş sırası değişti: {label}')
        for cls in block:
            center = (cls['top'] + cls['bottom']) / 2
            line = ' '.join(w['text'] for w in sorted(
                [w for w in words if w['x0'] > head['x1'] and abs((w['top'] + w['bottom']) / 2 - center) < 2], key=lambda w: w['x0']))
            prices = re.findall(r'₺\s*([\d., ]+)', line)
            if len(prices) != len(stations):
                raise ValueError('Aydın-Denizli fiyat sütunu eksik')
            for destination, price in zip(stations, prices):
                if destination == station or ('KUMKISIK' in station and 'KUMKISIK' in destination):
                    continue
                rows.append(row(f'KGM | {title} | giriş: {station} | çıkış: {destination} | Araç sınıfı {cls["text"]} | TL/geçiş', price, 'motorway'))
    return rows


def parse_pdf(raw, title, bridge=False):
    if not raw.startswith(b'%PDF'):
        raise ValueError('KGM PDF içeriği gelmedi')
    with pdfplumber.open(io.BytesIO(raw)) as pdf:
        if bridge:
            return bridge_tables([t for page in pdf.pages for t in page.extract_tables()], title)
        rows = []
        for page in pdf.pages:
            if clean(page.extract_text()) in ('', '1,2549'):
                continue  # Blank trailing worksheet multiplier page, not a fare table.
            if 'aydin' in norm(title) and 'denizli' in norm(title):
                rows.extend(aydin_denizli(page, title))
                continue
            page_rows = []
            errors = []
            for settings in ({}, {'snap_tolerance': 1, 'join_tolerance': 1,
                                  'intersection_tolerance': 2,
                                  'text_x_tolerance': 1, 'text_y_tolerance': 1}):
                try:
                    candidate = [r for t in page.extract_tables(settings) for r in matrix_table(t, title)]
                    if candidate:
                        page_rows = candidate
                        break
                except ValueError as error:
                    errors.append(str(error))
            if not page_rows and re.search(r'\d+[,.]\d{2}', page.extract_text() or ''):
                raise ValueError('KGM fiyat içeren sayfa tablosu çözülemedi: '+ '; '.join(errors))
            rows.extend(page_rows)
    if not rows:
        raise ValueError('KGM tablosu çözülemedi')
    return rows


def collect(client):
    soup = client.soup(URL)
    links = {}
    for a in soup.select('a[href]'):
        if '/OtoyolKopruUcret/' not in a['href'] or not a['href'].lower().endswith('.pdf'):
            continue
        url = urljoin(URL, a['href'])
        if urlparse(url).hostname != 'www.kgm.gov.tr':
            raise ValueError('KGM tarife dosyası beklenmeyen sunucuda')
        title = re.sub(r'^\d+\s*-\s*', '', clean(a.get_text(' ', strip=True)))
        if not title:
            raise ValueError('KGM tarife adı boş')
        links[url] = title
    if not links:
        raise ValueError('KGM güncel PDF bağlantıları bulunamadı')
    rows, problems = [], []
    for url, title in links.items():
        try:
            bridge = 'otoyol' not in norm(title)
            current = parse_pdf(client.get(url).content, title, bridge)
            rows.extend(current)
            print(f'KGM {title}: {len(current)} kayıt')
        except (ValueError, OSError) as error:
            problems.append(f'{title}: {error}')
    return rows, problems
