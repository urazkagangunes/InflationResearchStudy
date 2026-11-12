"""BirGün's yearly drink price guides, one evergreen article per drink.

Each guide keeps its number while its title and link change every year
("raki-fiyatlari-2025-guncel-271590" became "raki-fiyatlari-2026-guncel-271590"),
so it is read by number and the site's redirect to the current title is followed.
Prices are list items "<name>: <price> TL"; the colon is sometimes missing.
A name listed twice with different prices is left out.
"""
from decimal import Decimal
import re
from bs4 import BeautifulSoup
from coicop import daily

GUIDES={'raki':271590,'whisky':282074,'bira':282109,'votka':282107,'sarap':282097,'cin':282121,'tekila':282081}
ITEM=re.compile(r'(.+?)(?:\s*:\s*|\s+)((?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?)\s*TL\.?')

def parse(html):
    body=BeautifulSoup(html,'html.parser').select_one('[itemprop="articleBody"]')
    if body is None:raise ValueError('Rehber govdesi bulunamadi.')
    prices={}
    for li in body.find_all('li'):
        # The HTML has unclosed li tags, so only the item's own text is read.
        text=' '.join(' '.join(str(t) for t in li.find_all(string=True) if t.find_parent('li') is li).split())
        match=ITEM.fullmatch(text)
        if match:
            price=Decimal(match[2].replace('.','').replace(',','.'))
            prices.setdefault(match[1].strip(),set()).add(f'{price:.2f}')
    rows=[(name,found.pop()) for name,found in prices.items() if len(found)==1]
    if not rows:raise ValueError('Rehberde fiyat bulunamadi.')
    return rows

def collect(load_html=daily.fetch_html):
    rows=[]
    for kind,number in GUIDES.items():
        html=load_html(f'https://www.birgun.net/haber/x-{number}',final=rf'https://www\.birgun\.net/haber/[^/?#]*-{number}')
        rows.extend(dict(product_name=name,price=price,category=kind) for name,price in parse(html))
    return rows
