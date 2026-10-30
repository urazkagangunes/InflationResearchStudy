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

URL='https://www.wowturkey.com/konu/guncel-zamli-sigara-fiyatlari-agustos-2026.13949/'

def parse(html):
    body=BeautifulSoup(html,'html.parser').select_one('article.message--post .bbWrapper');records={}
    if body is None:raise ValueError('Kaynak forum mesaji bulunamadi')
    # Grouped variants stay as displayed. Known internal conflicts are excluded on both sides.
    conflicts=('CAMEL Slender / Deep Blue','Camel Slender','Camel Deep Blue','CAMEL Black & White','Camel Black & White','CAMEL Yellow & Brown','Camel Yellow & Brown')
    conflictkeys={s.casefold() for s in conflicts};excluded=[]
    def add(name,price):
        if name.casefold() in conflictkeys:excluded.append(name);return
        if name in records:assert records[name]['price']==price,name
        tobacco=any(t in name.casefold() for t in ['tütün','tutun','1000 gr','500 gr'])
        records[name]=dict(product_name=name,price=price,category='tutun' if tobacco else 'sigara')
    for table in body.select('table'):
        for tr in table.select('tr')[1:]:
            cells=[clean(c.get_text(' ',strip=True)) for c in tr.find_all(['td','th'])];assert len(cells)==2
            add(cells[0],money(cells[1]))
    for li in body.select('li'):
        text=clean(li.get_text(' ',strip=True));m=re.fullmatch(r'(.+?):\s*(.+ TL)',text);assert m,text
        add(m[1],money(m[2]))
    print('WOW conflicting entries excluded:',len(excluded),excluded,flush=True)
    if not records:raise ValueError('Kaynakta fiyat bulunamadi')
    return list(records.values())


def collect(load_html=fetch_html):
    return parse(load_html(URL))

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=HERE.parents[2]/'Datas/02_Alcohol_Tobacco/WOWTURKEY')
    parser.add_argument('--replace-day',action='store_true')
    args=parser.parse_args(argv)
    now=datetime.now(ZoneInfo('Europe/Istanbul'))
    rows=collect()
    if datetime.now(ZoneInfo('Europe/Istanbul')).date()!=now.date():
        raise RuntimeError('Toplama sirasinda gun degisti; yeniden calistirin')
    target=save(rows,'WOWTURKEY',now.date().isoformat(),args.output_dir,args.replace_day)
    print(f'{len(rows)} urun -> {target}')
    return 0
if __name__=='__main__':raise SystemExit(main())
