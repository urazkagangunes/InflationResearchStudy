"""Official published charging rates. Ranges are explicitly labelled bounds."""
import re
from common import clean, norm, row

URLS = {'ZES': 'https://zes.net/tr/fiyatlandirma', 'Trugo': 'https://www.trugo.com.tr/price'}
NUMBER = r'\d+[,.]\d{2}'


def parse_zes(soup):
    # Restrict to the pricing section before idle/reservation penalty fees.
    text = clean(soup.get_text(' ', strip=True))
    match = re.search(r'\bAC\s+('+NUMBER+r')\s*₺\s*/\s*kWh\s+DC-1\s+DC-2\s+('
                      +NUMBER+r')\s*₺\s*/\s*kWh\s*-\s+('+NUMBER+r')\s*₺\s*/\s*kWh', text)
    if not match:
        raise ValueError('ZES AC/DC tarife düzeni değişti; ceza bedelleri fiyat sayılmadı')
    return [row('ZES | AC | ilan edilen tarife | TL/kWh | lokasyona bağlı', match[1], 'charging'),
            row('ZES | DC-1/DC-2 | ilan edilen aralık alt sınırı | TL/kWh | lokasyona bağlı', match[2], 'charging'),
            row('ZES | DC-1/DC-2 | ilan edilen aralık üst sınırı | TL/kWh | lokasyona bağlı', match[3], 'charging')]


def parse_trugo(soup):
    for tag in soup.select('script,style,header,footer,nav'):
        tag.decompose()
    text = clean(soup.get_text(' ', strip=True))
    dc = re.search(r'\bDC\s+cihazlar için\s+1 kWh ücreti\s+('+NUMBER+r')\s*TL\s*-\s*('+NUMBER+r')\s*TL', text)
    ac = re.search(r'\bAC\s+cihazlar için\s+1 kWh ücreti\s+('+NUMBER+r')\s*TL', text)
    if not dc or not ac:
        raise ValueError('Trugo resmi tarife düzeni değişti')
    return [row('Trugo | AC | ilan edilen tarife | TL/kWh | lokasyona bağlı', ac[1], 'charging'),
            row('Trugo | DC | ilan edilen aralık alt sınırı | TL/kWh | lokasyona bağlı', dc[1], 'charging'),
            row('Trugo | DC | ilan edilen aralık üst sınırı | TL/kWh | lokasyona bağlı', dc[2], 'charging')]


def collect(client, source):
    return (parse_zes if source == 'ZES' else parse_trugo)(client.soup(URLS[source]))
