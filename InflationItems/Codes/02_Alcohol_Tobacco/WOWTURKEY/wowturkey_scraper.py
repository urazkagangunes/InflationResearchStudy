"""Read WOWTURKEY's cigarette price thread afresh and save one daily four-column CSV.

The filename is the observation day (Europe/Istanbul), not the source
price-effective date. The list is the first post of one thread that a
moderator edits and renames ("Şubat 2026", later "Ağustos 2026"); a new title
gives the thread a new link, so it is read by its number and the site's
redirect to the current title is followed. If the forum section's first three
pages show a newer "güncel zamlı sigara fiyatları" thread, that one is read
instead. Codes come from the group's coicop package: cigarettes 0230101,
rolling tobacco 0.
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

THREAD=13949
FORUM='https://www.wowturkey.com/forumlar/sicak-firsatlar.417/'
PRICE_THREAD=re.compile(r'/konu/guncel-zamli-sigara-fiyatlari-[^/"]*\.(\d+)/')

def parse(html):
    body=BeautifulSoup(html,'html.parser').select_one('article.message--post .bbWrapper');records={}
    if body is None:raise ValueError('Kaynak forum mesaji bulunamadi')
    # Grouped variants stay as displayed. The post lists these Camels twice, in the past at
    # different prices; they are written under the first name only while both places agree.
    twice={'CAMEL Slender / Deep Blue':('Camel Slender','Camel Deep Blue'),'CAMEL Black & White':(),'CAMEL Yellow & Brown':()}
    groupof={n.casefold():group for group,names in twice.items() for n in (group,*names)};quoted={}
    def add(name,price):
        group=groupof.get(name.casefold())
        if group:quoted.setdefault(group,set()).add(price);return
        if name in records:assert records[name]['price']==price,name
        tobacco=any(t in name.casefold() for t in ['tütün','tutun','1000 gr','500 gr'])
        records[name]=dict(product_name=name,price=price,category='tutun' if tobacco else 'sigara')
    for table in body.select('table'):
        for tr in table.select('tr')[1:]:
            cells=[clean(c.get_text(' ',strip=True)) for c in tr.find_all(['td','th'])];assert len(cells)==2
            add(cells[0],money(cells[1]))
    for li in body.select('li'):
        text=clean(li.get_text(' ',strip=True))
        # The post also lists links to the site's other price threads.
        if li.find('a') and not text.endswith(' TL'):continue
        m=re.fullmatch(r'(.+?):\s*(.+ TL)',text);assert m,text
        add(m[1],money(m[2]))
    conflicts=[group for group,prices in quoted.items() if len(prices)>1]
    print('WOW conflicting entries excluded:',len(conflicts),conflicts,flush=True)
    for group,prices in quoted.items():
        if len(prices)==1:records[group]=dict(product_name=group,price=prices.pop(),category='sigara')
    if not records:raise ValueError('Kaynakta fiyat bulunamadi')
    return list(records.values())

def latest_thread(load_html=daily.fetch_html):
    found={THREAD}
    for page in ('','sayfa-2','sayfa-3'):
        found.update(int(n) for n in PRICE_THREAD.findall(load_html(FORUM+page)))
    return max(found)

def collect(load_html=daily.fetch_html):
    thread=latest_thread(load_html)
    print(f'Konu: {thread}')
    return parse(load_html(f'https://www.wowturkey.com/konu/{thread}/',
                           final=rf'https://www\.wowturkey\.com/konu/[^/]*\.{thread}/'))

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=daily.data_dir(__file__))
    args=parser.parse_args(argv);now=daily.now();day=now.date().isoformat()
    if daily.existing(args.output_dir,day):
        print(f'Bugunun dosyasi var, korundu: {daily.existing(args.output_dir,day)}');return 0
    rows=collect()
    if daily.today()!=day:
        raise RuntimeError('Toplama sirasinda gun degisti; yeniden calistirin')
    path,count=daily.save(export(rows,'WOWTURKEY'),args.output_dir,'WOWTURKEY',day)
    print(f'{count} urun -> {path}')
    return 0
if __name__=='__main__':raise SystemExit(main())
