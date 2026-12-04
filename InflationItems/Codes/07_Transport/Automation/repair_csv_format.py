"""Loss-audited category 7/11 CSV schema migration. Dry run unless --apply.

Recognizes only inspected legacy schemas, never guesses price punctuation or a
missing observation year. Non-price rows are retained in a separate JSONL audit.
Existing unknown classification becomes 0; it is not assigned an invented leaf.
"""
import argparse
from collections import Counter
import csv
from datetime import date
from decimal import Decimal
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'VehiclePrices'),str(HERE.parent/'PublicTransportation'),str(HERE.parent/'PublicTransportation/Ferry')]
from akakce_output import akakce_price
from route_output import normalize as normalize_route
from ferry_core import classify as classify_ferry
FIELDS=['product_name','price','category_number','sub_category_number']
PREFIXES=dict(Boat='sehirhatlari_fares',Ferry='ido_fares',Minibus='minibus_prices',Taxi='taxi_prices',Train='tcdd_trains')


def amount(text):
    text=str(text).strip()
    turkish=any(mark in text for mark in ('TL','₺',','))
    value=text.replace('TL','').replace('₺','').strip()
    if turkish:
        if not re.fullmatch(r'(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,5})?',value):
            raise ValueError('Non-price or ambiguous Turkish amount')
        value=value.replace('.','').replace(',','.')
    elif not re.fullmatch(r'\d+(?:\.\d+)?',value):
        raise ValueError('Non-price or ambiguous decimal amount')
    result=Decimal(value)
    if not result.is_finite():raise ValueError('Nonfinite amount')
    return result


def code(text):
    value=str(text or '').strip()
    if value in ('','nan','NaN','None'):return '0'
    if re.fullmatch(r'\d+\.0+',value):return value.split('.')[0]
    if not value.isdigit():raise ValueError(f'Unrecognized category code {value!r}')
    return value


def target_path(path, source, legacy_year):
    folder=path.parent.parent if path.parent.name=='Datas' and source in PREFIXES else path.parent
    if re.search(r'\d{4}-\d{2}-\d{2}',path.name):return folder/path.name
    old=re.fullmatch(r'(.+)-(\d{2})-(\d{2})-(\d{2})',path.stem)
    if old:
        day=date(2000+int(old[2]),int(old[3]),int(old[4]))
        return folder/f'{old[1]}-{day.isoformat()}.csv'
    old=re.search(r'(\d{1,2})-(\d{1,2})$',path.stem)
    if old and source in PREFIXES:
        if legacy_year is None:raise ValueError('Explicit confirmed --legacy-year required for month/day filenames')
        day=date(legacy_year,int(old[1]),int(old[2]))
        return folder/f'{PREFIXES[source]}_{day.isoformat()}.csv'
    raise ValueError(f'Unrecognized historical filename {path.name}')


def convert(body, source, category):
    raw=list(csv.reader(io.StringIO(body.decode('utf-8-sig'))))
    exclusions=[];events=Counter();rows=[]
    if not raw:return rows,exclusions,dict(empty_file_preserved=1)
    def excluded(line,row,reason):exclusions.append(dict(line=line,original=row,reason=reason))
    def emit(name,value,leaf,line,original,group=None):
        if not str(name).strip():excluded(line,original,'missing_product_name');return
        try:p=amount(value)
        except ValueError:excluded(line,original,'no_unambiguous_observed_price');return
        if p<=0:excluded(line,original,'zero_price_not_a_positive_inflation_observation');return
        # Do not round historical precision or change an already numeric value.
        formatted=str(value).strip() if re.fullmatch(r'\d+(?:\.\d+)?',str(value).strip()) else format(p,'f')
        mapped_code=code(leaf)
        if mapped_code != str(leaf or ''):events['normalized_unknown_or_numeric_code']+=1
        rows.append(dict(zip(FIELDS,[name,formatted,group or category,mapped_code])))
    header=raw[0]
    if 'product_name' in header and 'price' in header:
        known=set(FIELDS)|{'campaign_price','model_year','collected_at','price_type','price_label','source_url','Date_Scraped','Source','Category','URL'}
        if len(set(header))!=len(header) or set(header)-known:raise ValueError('Unreviewed extra columns')
        for line,values in enumerate(raw[1:],2):
            if len(values)!=len(header):raise ValueError(f'Ragged row {line}')
            record=dict(zip(header,values));value=record['price']
            if source=='Akakce' and re.search(r'TL|₺|F[İI]YAT|,',value,re.I):
                value=akakce_price(value);events['akakce_price_cleaned']+=1
            emit(record['product_name'],value,record.get('sub_category_number'),line,record,record.get('category_number') or category)
        if header!=FIELDS:events['extra_columns_removed']=len(header)-len(FIELDS)
    elif header==['Güzergah','Ücret'] and source=='Taxi':
        for line,values in enumerate(raw[1:],2):
            if len(values)!=2:raise ValueError('Unexpected taxi row width')
            emit(values[0],values[1],'0732106',line,values)
        if rows:rows,_=normalize_route(rows,'Taxi')
    elif header==['Departure // Arrival','MinimumPrice (TL)'] and source=='Train':
        for line,values in enumerate(raw[1:],2):
            if len(values)!=2:raise ValueError('Unexpected train row width')
            # Intercity/urban class is not recoverable for all 16,000+ routes.
            emit(values[0]+' | minimum fare (legacy)',values[1],'0',line,values)
    elif source=='Ferry' and len(header)==2 and header[0]=='Yolcu (Tam)':
        # This CSV has NO header. The first passenger observation must survive.
        for line,values in enumerate(raw,1):
            if len(values)!=2:raise ValueError('Unexpected ferry row width')
            leaf,_=classify_ferry(values[0],str(amount(values[1])))
            emit(values[0],values[1],leaf,line,values)
    elif source=='Boat' and all(len(r)==2 for r in raw):
        paired_fares=False
        for line,values in enumerate(raw,1):
            name,value=values
            if name=='ADAKARTSIZ/ADAKARTLI':paired_fares=True;excluded(line,values,'fare_column_heading');continue
            if name.startswith(('3 iskeleden','(Adalar Hariç)','Diğer toplu ulaşım araçlarını')):
                excluded(line,values,'wrapped_route_note_not_an_additional_price');continue
            if '/' in value:
                parts=value.split('/')
                if len(parts)!=2:raise ValueError('Unexpected compound fare')
                labels=('Adakartsız','Adakartlı') if paired_fares else ('eski fiyat 1 (kart türü kaydedilmemiş)','eski fiyat 2 (kart türü kaydedilmemiş)')
                for label,part in zip(labels,parts):emit(name+' | '+label,part.strip(),'0734001',line,values)
                if not paired_fares:events['fare_qualifier_not_recoverable']+=1
                events['paired_fare_rows_split']+=1
            else:emit(name,value,'0734001',line,values)
    else:raise ValueError(f'Unrecognized schema {header} for {source}')
    if source=='Ferry':
        totals=Counter(r['product_name'] for r in rows);seen=Counter()
        for row in rows:
            name=row['product_name'];seen[name]+=1
            if totals[name]>1:
                row['product_name']=name+f' | eski tarife satırı {seen[name]}'
                events['ambiguous_legacy_tariff_rows_distinguished']+=1
    return rows,exclusions,dict(events)


def serialize(rows):
    out=io.StringIO(newline='');writer=csv.DictWriter(out,FIELDS,lineterminator='\n')
    writer.writeheader();writer.writerows(rows)
    return out.getvalue().encode('utf-8-sig')


def migrate(repo,report_path,backup,legacy_year=None,apply=False):
    plans=[];quarantine=[];issues=[];total=0;all_rows=0
    for category in ('07_Transport','11_Restaurants'):
        for path in sorted((repo/'InflationItems/Datas'/category).rglob('*.csv')):
            total+=1;rel=path.relative_to(repo).as_posix()
            source=path.parent.parent.name if path.parent.name=='Datas' else path.parent.name
            before=path.read_bytes();rows,excluded,events=convert(before,source,category[:2])
            target=target_path(path,source,legacy_year)
            expected_day=re.search(r'\d{4}-\d{2}-\d{2}',target.name)[0]
            with io.StringIO(before.decode('utf-8-sig')) as stream:
                for record in csv.DictReader(stream):
                    for key in ('Date_Scraped','collected_at'):
                        if record.get(key) and record[key][:10]!=expected_day:
                            raise ValueError('Observation timestamp conflicts with filename: '+rel)
            all_rows+=len(rows)
            for entry in excluded:quarantine.append(dict(path=rel,**entry))
            duplicates=len(rows)-len({r['product_name'] for r in rows})
            if duplicates:issues.append(dict(path=rel,duplicate_name_rows=duplicates,reason='Original venue/product identifiers missing; names and observations retained without invented matching keys'))
            if not rows:issues.append(dict(path=rel,empty_file=True,reason='Original file has no positive named observations; header only, not a successful collection'))
            current=list(csv.DictReader(io.StringIO(before.decode('utf-8-sig')))) if before.strip() else []
            header=next(csv.reader(io.StringIO(before.decode('utf-8-sig'))),[])
            # Preserve byte layout of files that already meet the contract.
            after=before if header==FIELDS and rows==current else serialize(rows)
            if target!=path or before!=after:
                plans.append(dict(path=rel,target=target.relative_to(repo).as_posix(),before_sha256=hashlib.sha256(before).hexdigest(),after_sha256=hashlib.sha256(after).hexdigest(),original_csv_records=len(list(csv.reader(io.StringIO(before.decode('utf-8-sig'))))),after_rows=len(rows),events=events,excluded_rows=len(excluded),before=before,after=after))
    indexed={p['target']:p for p in plans}
    if len(indexed)!=len(plans):raise ValueError('Two historical files map to one target; inspect before applying')
    for p in plans:
        destination=repo/p['target']
        if p['target']!=p['path'] and destination.exists():
            raise ValueError('A renamed historical file would overwrite an existing observation: '+p['target'])
    report=dict(legacy_year=legacy_year,scanned_files=total,result_rows=all_rows,changed_files=len(plans),renamed_files=sum(p['path']!=p['target'] for p in plans),exclusions=len(quarantine),issues=issues,changes=[{k:v for k,v in p.items() if k not in ('before','after')} for p in plans],applied=apply)
    report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
    report_path.with_suffix('.quarantine.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in quarantine),'utf8')
    if apply:
        if backup is None or backup.resolve().is_relative_to((repo/'InflationItems/Datas').resolve()):raise ValueError('Backup outside Datas required')
        with zipfile.ZipFile(backup,'x',zipfile.ZIP_DEFLATED) as z:
            for p in plans:z.writestr(p['path'],p['before'])
        for p in plans:
            old,new=repo/p['path'],repo/p['target']
            data_root=(repo/'InflationItems/Datas').resolve()
            assert old.resolve().is_relative_to(data_root) and new.resolve().is_relative_to(data_root)
            assert old.read_bytes()==p['before'],'File changed during migration'
            new.parent.mkdir(parents=True,exist_ok=True);new.write_bytes(p['after'])
            if new!=old:old.unlink()
    print(json.dumps({k:v for k,v in report.items() if k not in ('changes','issues')},ensure_ascii=False))
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository',required=True,type=Path)
    parser.add_argument('--report',required=True,type=Path)
    parser.add_argument('--backup',type=Path)
    parser.add_argument('--legacy-year',type=int)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args();migrate(args.repository,args.report,args.backup,args.legacy_year,args.apply)
