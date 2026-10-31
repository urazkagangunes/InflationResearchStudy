"""Collect eight alcohol categories and save one daily four-column CSV.

Codes come from the group's coicop package; product names are built as the
earlier price_csv export built them, so the series continue.
"""
import argparse
from decimal import Decimal
from pathlib import Path
import sys
import unicodedata
sys.path.insert(0,str(next(p for p in Path(__file__).resolve().parents if (p/'coicop').is_dir())))
import coicop  # noqa: E402
from coicop import daily  # noqa: E402
import whisky_pilot,spirits_pilot,beer_wine_pilot,more_spirits_pilot  # noqa: E402

CATEGORIES=('whisky','raki','votka','bira','sarap','cin','tekila','likor')
def collect(stamp,load_html=daily.fetch_html):
    rows=[]
    for kind in CATEGORIES:
        slug='viski' if kind=='whisky' else kind
        html=load_html(f'https://alkolfiyatlari.co/{slug}-fiyatlari/')
        if kind=='whisky':items,_=whisky_pilot.parse(html,stamp)
        elif kind in ('raki','votka'):items,_=spirits_pilot.parse(html,stamp,kind)
        elif kind in ('bira','sarap'):items,_=beer_wine_pilot.parse(html,stamp,kind)
        else:items,_=more_spirits_pilot.parse(html,stamp,kind)
        rows.extend(dict(category=kind,**r) for r in items)
    return rows
def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKD',value.casefold().replace('ı','i')) if not unicodedata.combining(c))
def export_name(row):
    name=row['product_name'].strip()
    if not name:raise ValueError(f'Bos urun adi: {row}')
    volume=row.get('volume','').strip()
    if not volume and row.get('volume_ml','').strip():volume=row['volume_ml']+' ml'
    if volume and norm(volume) not in norm(name):name+=' | '+volume
    for key in ('packaging_type','package_count'):
        if row.get(key,'').strip():name+=' | '+key+'='+row[key].strip()
    return name
def export(rows,store):
    out=[]
    for row in rows:
        price=Decimal(row['price'])
        if not price.is_finite() or price<=0:raise ValueError(f'Gecersiz fiyat: {row}')
        out.append(coicop.row(export_name(row),row['price'],row['category'],store))
    if len({r[0] for r in out})!=len(out):raise ValueError('Tekrarlanan urun adi')
    return out
def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=daily.data_dir(__file__))
    args=parser.parse_args(argv);now=daily.now();day=now.date().isoformat()
    if daily.existing(args.output_dir,day):
        print(f'Bugunun dosyasi var, korundu: {daily.existing(args.output_dir,day)}');return 0
    path,count=daily.save(export(collect(now.isoformat()),'AlkolFiyatlari'),args.output_dir,'AlkolFiyatlari',day)
    print(f'{count} urun -> {path}')
    return 0
if __name__=='__main__':raise SystemExit(main())
