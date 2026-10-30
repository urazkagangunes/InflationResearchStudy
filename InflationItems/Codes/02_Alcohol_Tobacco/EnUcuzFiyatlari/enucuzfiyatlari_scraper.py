"""Read the source afresh and export a four-column daily CSV.
The filename is the observation day, not the source price-effective date.
"""
import argparse
from datetime import datetime
from decimal import Decimal
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from daily_csv import fetch_html,save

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


def collect(load_html=fetch_html):
    return parse(load_html(URL))

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=HERE.parents[2]/'Datas/02_Alcohol_Tobacco/EnUcuzFiyatlari')
    parser.add_argument('--replace-day',action='store_true')
    args=parser.parse_args(argv)
    now=datetime.now(ZoneInfo('Europe/Istanbul'))
    rows=collect()
    if datetime.now(ZoneInfo('Europe/Istanbul')).date()!=now.date():
        raise RuntimeError('Toplama sirasinda gun degisti; yeniden calistirin')
    target=save(rows,'EnUcuzFiyatlari',now.date().isoformat(),args.output_dir,args.replace_day)
    print(f'{len(rows)} urun -> {target}')
    return 0
if __name__=='__main__':raise SystemExit(main())
