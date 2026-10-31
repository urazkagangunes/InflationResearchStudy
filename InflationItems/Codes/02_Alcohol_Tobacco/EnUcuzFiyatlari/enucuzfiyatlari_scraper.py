"""Read EnUcuzFiyatlari's beer price list afresh and save one daily four-column CSV.

The filename is the observation day (Europe/Istanbul), not the source
price-effective date. The list has stayed on one page since 2024 (titled
"2024-2025", last changed 31 January 2026); if the site's post sitemap lists a
newer en-ucuz-bira page, that one is read, and if its tables cannot be read
nothing is written rather than the old list. Codes come from the group's
coicop package: beer 0213001.
"""
import argparse
from decimal import Decimal
from pathlib import Path
import re
import sys
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(next(p for p in HERE.parents if (p/'coicop').is_dir())))
sys.path.insert(0,str(HERE.parent/'AlkolFiyatlari'))
from coicop import daily  # noqa: E402
from alkolfiyatlari_scraper import export  # noqa: E402

def clean(text):
    return re.sub(r'\s+', ' ', text).strip()

def money(text):
    value=clean(text)
    if not re.fullmatch(r'(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})? TL',value):
        raise ValueError('Tek ve acik TL fiyati degil.')
    result=Decimal(value[:-3].replace('.','').replace(',','.'))
    if result<=0:raise ValueError('Pozitif fiyat gerekli.')
    return format(result,'.2f')

URL='https://enucuzfiyatlari.com/en-ucuz-bira/'
POSTS='https://enucuzfiyatlari.com/post-sitemap.xml'
BEER_LIST=r'enucuzfiyatlari\.com/en-ucuz-bira[^/]*/$'

def parse(html):
    article=BeautifulSoup(html,'html.parser').find('article');seen={};raw_count=0
    if article is None:raise ValueError('Kaynak urun makalesi bulunamadi')
    for table in article.select('table'):
        trs=table.select('tr');headers=[clean(c.get_text(' ',strip=True)) for c in trs[0].find_all(['td','th'])]
        assert headers==['Sıra','Bira Markası','Ambalaj Türü','Fiyat (TL)'],headers
        for tr in trs[1:]:
            cells=[clean(c.get_text(' ',strip=True)) for c in tr.find_all(['td','th'])];assert len(cells)==4
            name=(cells[1]+' | '+cells[2]).replace('’',"'");price=money(cells[3]);raw_count+=1
            assert name not in seen or seen[name]['price']==price
            seen[name]=dict(product_name=name,price=price,category='bira')
    assert raw_count and seen
    return list(seen.values())

def latest_url():
    links=daily.sitemap_links(POSTS,BEER_LIST)
    return links[0] if links else URL

def collect(load_html=daily.fetch_html):
    url=latest_url()
    print(f'Sayfa: {url}')
    return parse(load_html(url))

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=daily.data_dir(__file__))
    args=parser.parse_args(argv);now=daily.now();day=now.date().isoformat()
    if daily.existing(args.output_dir,day):
        print(f'Bugunun dosyasi var, korundu: {daily.existing(args.output_dir,day)}');return 0
    rows=collect()
    if daily.today()!=day:
        raise RuntimeError('Toplama sirasinda gun degisti; yeniden calistirin')
    path,count=daily.save(export(rows,'EnUcuzFiyatlari'),args.output_dir,'EnUcuzFiyatlari',day)
    print(f'{count} urun -> {path}')
    return 0
if __name__=='__main__':raise SystemExit(main())
