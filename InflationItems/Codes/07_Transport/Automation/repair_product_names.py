"""Auditable, idempotent migration of known unstable category 7/11 names.

Defaults to a dry run. Supply --apply after inspecting the report. Raw historical
attributes are optional, but must have been verified against same-day evidence.
Existing prices/codes/order are preserved except explicitly requested Arabam
listing deduplication and daily cohort medians. Original data remain in Git.
"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import date
import hashlib
import io
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'VehiclePrices'))
from arabam_identity import FIELDS, aggregate, clean, enrich, listing_id, price


def stable_name(name, source, day):
    if source in ('EPDKLPG', 'EPDKPetrol'):
        return re.sub(r' \| (?:kaynak|sorgu) tarihi: \d{4}-\d{2}-\d{2}$', '', name)
    if source == 'Hotels':
        def stay(m):
            offset = (date.fromisoformat(m[1]) - day).days
            if not 0 <= offset <= 365:
                raise ValueError('Unexpected hotel lead time')
            return f'check-in +{offset} days,'
        return re.sub(r'check-in (\d{4}-\d{2}-\d{2}),', stay, name)
    if source in ('EnuygunDomestic', 'EnuygunInternational', 'MetroTurizm'):
        def journey(m):
            offset = (date.fromisoformat(m[1]) - day).days
            if not 0 <= offset <= 365:
                raise ValueError('Unexpected journey lead time')
            return f'hareket +{offset} gün '
        return re.sub(r'hareket (\d{4}-\d{2}-\d{2}) ', journey, name)
    if source == 'EnuygunWindyCar':
        def rental(m):
            start, end = [(date.fromisoformat(m[i]) - day).days for i in (1, 3)]
            if not 0 <= start < end <= 365:
                raise ValueError('Unexpected rental dates')
            return f'+{start} gün {m[2]} - +{end} gün {m[4]};'
        return re.sub(r'(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) - (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2});', rental, name)
    if source == 'Dormitories':
        name = re.sub(r'(?<= \| )[\d.,]+ TL per (?=[^|]* months, per person \|)', 'per ', name)
        return re.sub(r' \| 20\d{2}-20\d{2} \| ', ' | current academic year | ', name)
    return name


def legacy_vehicle(row, day, documents):
    name = row['product_name']
    if not name.startswith('Arabam | '):
        return None
    body, year, km, url = name.rsplit(' | ', 3)
    model, title = body.removeprefix('Arabam | ').split(' | ', 1)
    record = dict(Date_Scraped=str(day), Model=model, Title=title, Year=year,
                  KM=km, URL=url, Price=row['price'], category_number=row['category_number'],
                  sub_category_number=row['sub_category_number'])
    doc = documents.get(listing_id(url))
    if doc:
        # The evidence builder also validates the original price and HTML hash.
        if price(doc['_observed_price']) != price(row['price']):
            raise ValueError('Historical price mismatch')
        record = enrich(record, doc)
    return record


def migrate(repository, evidence, report_path, apply=False):
    report = dict(version=1, files=[], unresolved=[], sources={}, applied=apply)
    totals = Counter()
    for category in ('07_Transport', '11_Restaurants'):
        for path in sorted((repository / 'InflationItems/Datas' / category).rglob('*.csv')):
            relative = path.relative_to(repository).as_posix()
            if '/Archive/' in relative:
                continue
            match = re.search(r'\d{4}-\d{2}-\d{2}', path.name)
            if not match:
                continue
            day = date.fromisoformat(match[0])
            source = ('Hotels' if '/Accommodations/Hotels/Enuygun/' in relative else
                      'Dormitories' if '/Accommodations/Dormitories/' in relative else path.parent.name)
            if source not in {'Arabam','Hotels','Dormitories','EPDKLPG','EPDKPetrol','EnuygunDomestic','EnuygunInternational','MetroTurizm','EnuygunWindyCar'}:
                continue
            original = path.read_bytes()
            rows = list(csv.DictReader(io.StringIO(original.decode('utf-8-sig'))))
            if not rows or list(rows[0]) != FIELDS:
                raise ValueError(f'Unexpected schema: {relative}')
            audit = None
            if source == 'Arabam':
                records = [legacy_vehicle(r, day, evidence.get(str(day), {})) for r in rows]
                if all(r is None for r in records):
                    if not all(' | Arabam' in r['product_name'] for r in rows):
                        report['unresolved'].append(dict(path=relative, rows=len(rows), reason='Title-only historical CSV has no verified model/year/mileage; unchanged'))
                    continue
                if any(r is None for r in records):
                    raise ValueError('Mixed legacy/canonical Arabam file')
                changed, audit = aggregate(records)
                totals['arabam_input_rows'] += len(rows)
                totals['arabam_output_rows'] += len(changed)
                totals['arabam_complete_cohorts'] += sum(a['complete'] for a in audit)
                totals['arabam_incomplete_cohorts'] += sum(not a['complete'] for a in audit)
            else:
                changed = [dict(r, product_name=stable_name(r['product_name'], source, day)) for r in rows]
                assert [(r['price'],r['category_number'],r['sub_category_number']) for r in changed] == [(r['price'],r['category_number'],r['sub_category_number']) for r in rows]
                origins = defaultdict(set)
                for old, new in zip(rows, changed):
                    origins[new['product_name']].add(old['product_name'])
                if any(len(values)>1 for values in origins.values()):
                    raise ValueError(f'Migration would merge distinct observations: {relative}')
            if rows == changed:
                continue
            stream = io.StringIO(newline='')
            writer = csv.DictWriter(stream, FIELDS, lineterminator='\n')
            writer.writeheader(); writer.writerows(changed)
            body = stream.getvalue().encode('utf-8-sig')
            entry = dict(path=relative, before_sha256=hashlib.sha256(original).hexdigest(), after_sha256=hashlib.sha256(body).hexdigest(), before_rows=len(rows), after_rows=len(changed))
            if audit is not None: entry['cohorts'] = audit
            report['files'].append(entry)
            totals['changed_files'] += 1
            totals['changed_input_rows'] += len(rows)
            report['sources'][source] = report['sources'].get(source, 0) + 1
            if apply:
                path.write_bytes(body)
    report['totals'] = dict(totals)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(dict(totals=report['totals'], sources=report['sources'], unresolved_files=len(report['unresolved'])),ensure_ascii=False))
    return report


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repository',type=Path,required=True)
    p.add_argument('--arabam-evidence',type=Path)
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--apply',action='store_true')
    args=p.parse_args()
    evidence=json.loads(args.arabam_evidence.read_text('utf8')) if args.arabam_evidence else {}
    migrate(args.repository,evidence,args.report,args.apply)
