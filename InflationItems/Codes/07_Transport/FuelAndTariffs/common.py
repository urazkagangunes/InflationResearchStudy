"""Shared validation and four-column CSV output; never publish files or reports."""
import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
import io
import os
from pathlib import Path
import re
import tempfile
import time
import unicodedata
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

FIELDS = ('product_name', 'price', 'category_number', 'sub_category_number')
ZONE = ZoneInfo('Europe/Istanbul')
# Verified against the user's Eksik Kalemler workbook, 22 October 2026.
CODES = dict(diesel=722101, gasoline=722201, lpg=722301, charging=722398,
             bridge=724202, motorway=724201, bus=732101, metro=731201,
             tram=731203, minibus=732106, taxi=732201, school=732301)


def clean(value):
    return re.sub(r'\s+', ' ', str(value or '').replace('\u200b', '')).strip()


def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', clean(value).casefold().replace('ı', 'i'))
                   if not unicodedata.combining(c))


def today():
    return datetime.now(ZONE).date()


def money(value, decimal='tr'):
    """Strict monetary cells only: dates, distances, limits and ranges are errors."""
    text = re.sub(r'\s+', '', clean(value)).replace('₺', '')
    text = re.sub(r'(TL|TRY)(/(KM|KWH|SAAT|DAKİKA))?$', '', text, flags=re.I)
    if decimal == 'tr':
        if not re.fullmatch(r'(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)?|\d+\.\d{1,2}', text):
            raise ValueError(f'Belirsiz fiyat hücresi: {value!r}')
        if ',' in text:
            text = text.replace('.', '').replace(',', '.')
        elif re.fullmatch(r'\d{1,3}(?:\.\d{3})+', text):
            text = text.replace('.', '')
    elif not re.fullmatch(r'\d+(?:\.\d+)?', text):
        raise ValueError(f'Geçersiz sayısal fiyat: {value!r}')
    try:
        number = Decimal(text)
    except InvalidOperation as e:
        raise ValueError(f'Geçersiz fiyat: {value!r}') from e
    if not number.is_finite() or number <= 0:
        raise ValueError(f'Pozitif fiyat gerekli: {value!r}')
    # Preserve the source precision, including EPDK averages, without float rounding.
    return format(number, 'f')


def row(name, price, kind, decimal='tr'):
    if not clean(name):
        raise ValueError('Boş ürün adı')
    return dict(zip(FIELDS, (clean(name), money(price, decimal), 7, CODES[kind])))


class Client:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers['User-Agent'] = 'InflationResearchStudy-tariff-collector/1.0'

    def get(self, url, **kwargs):
        return self.request('GET', url, **kwargs)

    def request(self, method, url, **kwargs):
        for attempt in range(3):
            response = self.session.request(method, url, timeout=(15, 45), **kwargs)
            if response.status_code in (429, 502, 503, 504) and attempt < 2:
                time.sleep(1 + attempt)
                continue
            response.raise_for_status()
            if len(response.content) > 40_000_000:
                raise ValueError('Kaynak yanıtı boyut sınırını aştı')
            if urlparse(response.url).scheme != 'https':
                raise ValueError('Kaynak güvenli olmayan adrese yönlendirdi')
            return response
        raise RuntimeError('Kaynağa erişilemiyor')

    def soup(self, url):
        response = self.get(url)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        if 'verify you are human' in norm(soup.get_text(' ', strip=True)):
            raise ValueError('Erişim doğrulaması gerekiyor; CAPTCHA aşılmaz')
        return soup


def unique(rows):
    result = {}
    for item in rows:
        if tuple(item) != FIELDS:
            raise ValueError('CSV şeması dört sütun olmalı')
        key = item['product_name']
        if key in result and result[key] != item:
            raise ValueError(f'Çelişen fiyat/kategori: {key}')
        result[key] = item
    if not result:
        raise ValueError('Doğrulanmış fiyat bulunamadı; boş CSV yazılmadı')
    return sorted(result.values(), key=lambda r: r['product_name'])


def default_data_root():
    return Path(__file__).resolve().parents[3] / 'Datas' / '07_Transport' / 'FuelAndTariffs'


def save(rows, source, root, day):
    rows = unique(rows)
    if day != today():
        raise ValueError('Gün değişti; veri bugünün adıyla yazılmadı')
    target = Path(root) / source / f'{source.lower()}_{day.isoformat()}.csv'
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, FIELDS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    raw = stream.getvalue().encode('utf-8-sig')
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_bytes() == raw:
            return target, False
        raise FileExistsError(f'Aynı günün farklı çıktısı korunuyor: {target}')
    # Exclusive creation prevents overwriting another process or an existing day.
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
            temporary = Path(temp.name)
            temp.write(raw)
        # Windows rename is exclusive. On POSIX use a hard link for the same guarantee.
        if os.name == 'nt':
            os.rename(temporary, target)
        else:
            os.link(temporary, target)
    finally:
        if temporary:
            temporary.unlink(missing_ok=True)
    return target, True
