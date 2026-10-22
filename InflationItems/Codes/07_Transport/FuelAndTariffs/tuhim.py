"""Discover current İBB PDF links, read explicit monetary cells, no inferred fare."""
import base64
import hashlib
import io
import re
from urllib.parse import urljoin, urlparse
import pdfplumber
from common import clean, norm, row

URL = 'https://tuhim.ibb.gov.tr/ucret-tarifeler/'
IETT_URL = 'https://www.iett.istanbul/icerik/IETT-Toplu-Ulasim-ucret-Tarifesi'


def discover(soup, text):
    links = {urljoin(URL, a['href']) for a in soup.select('a[href]')
             if a['href'].lower().endswith('.pdf') and text in norm(a.get_text(' ', strip=True))}
    if len(links) != 1:
        raise ValueError(f'TUHİM güncel PDF bağlantısı tekil değil: {text}')
    link = links.pop()
    if urlparse(link).hostname != 'tuhim.ibb.gov.tr':
        raise ValueError('TUHİM PDF kaynağı değişti')
    return link


def pdf_pages(client, url):
    raw = client.get(url).content
    if not raw.startswith(b'%PDF'):
        raise ValueError('Tarife PDF yerine farklı içerik döndürdü')
    with pdfplumber.open(io.BytesIO(raw)) as document:
        return [(p.extract_text() or '', p.extract_tables()) for p in document.pages]


def parse_school(pages):
    rows = []
    for text, tables in pages:
        for table in tables:
            if not table or not {'mesafe', 'aylik ucret (tl)', 'yillik ucret (tl)'}.issubset({norm(c) for c in table[0]}):
                continue
            for values in table[1:]:
                distance = clean(values[0])
                if not distance:
                    continue
                if 'asan km' in norm(distance):
                    prices = [p for p in values[1:] if clean(p)]
                    if len(prices) != 1:
                        raise ValueError('Okul servisi ilave km ücreti belirsiz')
                    rows.append(row(f'TUHİM | İstanbul | Okul servisi | {distance} | TL/ilave km', prices[0], 'school'))
                    continue
                for label, price in zip(('Aylık TL | gidiş-dönüş | rehber personel hariç', 'Yıllık TL | gidiş-dönüş | rehber personel hariç'), values[1:3]):
                    if price:
                        rows.append(row(f'TUHİM | İstanbul | Okul servisi | {distance} | {label}', price, 'school'))
    if not rows:
        raise ValueError('Okul servisi mesafe/aylık/yıllık tablosu okunamadı')
    return rows


def parse_taxi(pages):
    rows = []
    for text, tables in pages:
        for table in tables:
            title = clean(' '.join(str(c or '') for r in table[:2] for c in r))
            if 'taksiler' not in norm(title):
                continue
            for values in table:
                values = [clean(v) for v in values if clean(v)]
                prices = [v for v in values if re.fullmatch(r'[\d., ]+\s*TL(?:/(?:KM|Saat))?', v)]
                if len(prices) == 5:
                    for label, price in zip(('Açılış | TL', 'Mesafe | TL/km', 'Zaman | TL/saat', 'Birim mesafe | TL/100 metre', 'Birim zaman | TL/dakika'), prices):
                        rows.append(row(f'TUHİM | İstanbul | {title} | {label}', price, 'taxi'))
                elif prices:
                    raise ValueError('Taksi ücret sütunları belirsiz')
                for value in values:
                    minimum = re.fullmatch(r'YOLCULUK BAŞINA MİNİMUM ÜCRET\s+([\d.,]+)\s*TL', value)
                    if minimum:
                        rows.append(row(f'TUHİM | İstanbul | {title} | Yolculuk başına minimum | TL', minimum[1], 'taxi'))
    if not rows or len(rows) % 6:
        raise ValueError('Taksi segmenti veya ücret kalemi eksik')
    return rows


def parse_minibus(pages):
    rows = []
    for text, tables in pages:
        for table in tables:
            if not table or norm(table[0][0]) != 'mesafe':
                continue
            for values in table[1:]:
                label = clean(values[0])
                prices = [clean(v) for v in values[1:] if clean(v)]
                if not label or label.startswith('*'):
                    continue
                if len(prices) != 1:
                    raise ValueError('Minibüs fiyat hücresi belirsiz')
                rows.append(row(f'TUHİM | İstanbul | Minibüs genel tarife | {label} | TL/biniş', prices[0], 'minibus'))
                if 'her km icin ilave' in norm(label):
                    extra = re.search(r'ilave\s+([\d.,]+)\s*tl', norm(label))
                    if not extra:
                        raise ValueError('Minibüs ilave km ücreti okunamadı')
                    rows.append(row('TUHİM | İstanbul | Minibüs | 20 km üzeri ilave | TL/km', extra[1], 'minibus'))
    if not rows:
        raise ValueError('Minibüs genel tarife tablosu okunamadı')
    return rows


def parse_iett(pages):
    """İBB's machine-readable authority table, matching İETT's reviewed image."""
    rows = []
    for text, tables in pages:
        for table in tables:
            if not table:
                continue
            header = [norm(v) for v in table[0]]
            if header[0].startswith('istanbulkart / qr'):
                for values in table[1:]:
                    if len(values) != 7:
                        raise ValueError('İETT biniş tablosu değişti')
                    for label, price in zip(table[0][1:5], values[1:5]):
                        for mode, kind in [('Otobüs', 'bus'), ('Metro', 'metro'), ('Tramvay', 'tram')]:
                            rows.append(row(f'İETT/İBB | İstanbul | {mode} | {clean(values[0])} | {clean(label)} | TL/biniş', price, kind))
    if not rows:
        raise ValueError('İETT/İBB ortak biniş ücret tablosu bulunamadı')
    return rows


def collect(client, source):
    home = client.soup(URL)
    if source == 'IETT':
        # Image-only İETT page: fail on an unreviewed image instead of guessing OCR.
        soup = client.soup(IETT_URL)
        images = [i['src'] for i in soup.select('img[src]') if i['src'].startswith('data:image/')]
        if len(images) != 1:
            raise ValueError('İETT görsel tarife düzeni değişti; görsel kontrolü gerekli')
        digest = hashlib.sha256(base64.b64decode(images[0].split(',', 1)[1], validate=True)).hexdigest()
        if digest != REVIEWED_IETT_IMAGE_SHA256:
            raise ValueError('İETT tarife görseli değişti; yeni görsel/PDF eşleşmesini kontrol edin')
        pages = pdf_pages(client, discover(home, 'istanbulkart'))
        if '20.07.2026' not in pages[0][0]:
            raise ValueError('İETT görseli ile İBB PDF yürürlük tarihi yeniden doğrulanmalı')
        return parse_iett(pages)
    kinds = [('okul servis', parse_school), ('taksi tasimaciligi', parse_taxi), ('minibus ucret', parse_minibus)]
    rows = []
    for match, parser in kinds:
        rows.extend(parser(pdf_pages(client, discover(home, match))))
    return rows


REVIEWED_IETT_IMAGE_SHA256 = 'e0c504dc4a461b2bf496f2ac365317b577e8a14fc3bbc42ba1bfa84ff50d8d1d'
