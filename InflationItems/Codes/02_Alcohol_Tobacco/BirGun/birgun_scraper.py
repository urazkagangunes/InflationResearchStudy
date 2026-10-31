"""Collect BirGun's drink price guides and its cigarette article into a daily CSV.

The guides (raki, whisky, beer, vodka, wine, gin, tequila) are in birgun_guides;
the cigarette list is the Philip Morris article read by birgun_pilot.
The filename records the collection day, not the article's price-effective date.
Package sizes are never assumed. Codes come from the group's coicop package;
gin, tequila and rolling tobacco get 0.
"""
import argparse
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(next(p for p in HERE.parents if (p/'coicop').is_dir())))
sys.path.insert(0,str(HERE.parent/'AlkolFiyatlari'))
from coicop import daily  # noqa: E402
from alkolfiyatlari_scraper import export  # noqa: E402
from birgun_pilot import parse,URL  # noqa: E402
import birgun_guides  # noqa: E402
def collect(stamp,load_html=daily.fetch_html):
    rows,_=parse(load_html(URL),stamp)
    cigarettes=[dict(category='sigara' if r['product_type']=='cigarette' else 'tutun',**r) for r in rows]
    return birgun_guides.collect(load_html)+cigarettes
def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=daily.data_dir(__file__))
    args=parser.parse_args(argv);now=daily.now();day=now.date().isoformat()
    if daily.existing(args.output_dir,day):
        print(f'Bugunun dosyasi var, korundu: {daily.existing(args.output_dir,day)}');return 0
    path,count=daily.save(export(collect(now.isoformat()),'BirGun'),args.output_dir,'BirGun',day)
    print(f'{count} urun -> {path}')
    return 0
if __name__=='__main__':raise SystemExit(main())
