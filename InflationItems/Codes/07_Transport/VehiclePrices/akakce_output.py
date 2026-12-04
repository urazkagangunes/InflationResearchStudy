"""Akakce's public four-column output; raw offer counts are not price digits."""
import csv
from datetime import date
from decimal import Decimal
import os
from pathlib import Path
import re
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from price_csv import FIELDS, is_unresolved_atv


def akakce_price(value):
    value = re.sub(r'\s*(?:\+\s*\d+|TEK)\s*F[İI]YAT\s*$', '', str(value), flags=re.IGNORECASE)
    from transport_common import parse_price
    result = parse_price(value)
    if result is None:
        raise ValueError('Akakce has no observed positive price')
    return result


def canonical_rows(records, day):
    date.fromisoformat(day)
    rows, names = [], set()
    for record in records:
        if record.get('Date_Scraped',day) != day:
            raise ValueError('Akakce observation date does not match the output filename')
        name = str(record.get('Title') or record.get('product_name') or '').strip()
        if not name or name in names:
            raise ValueError('Empty or duplicate Akakce product name')
        names.add(name)
        code = {'Motosiklet':'0712001','Bisiklet':'0713001'}.get(record.get('Category'),'0')
        if is_unresolved_atv(name):code='0'
        amount = akakce_price(record.get('Price') or record.get('price') or '')
        rows.append(dict(zip(FIELDS,[name,amount,'7',code])))
    if not rows:raise ValueError('No Akakce observations; no empty daily CSV written')
    return rows


def publish(records, day, target):
    rows = canonical_rows(records,day)
    target=Path(target)
    if day not in target.name:raise ValueError('Output filename must contain the observation date')
    target.parent.mkdir(parents=True,exist_ok=True)
    temporary=None
    try:
        with tempfile.NamedTemporaryFile('w',encoding='utf-8-sig',newline='',dir=target.parent,delete=False) as f:
            temporary=Path(f.name)
            writer=csv.DictWriter(f,FIELDS,lineterminator='\n');writer.writeheader();writer.writerows(rows)
            f.flush();os.fsync(f.fileno())
        os.replace(temporary,target)
    finally:
        if temporary is not None:temporary.unlink(missing_ok=True)
    return target,rows
