"""Migrate historical route CSVs without inventing prices, stops or dates.

Dry run by default. --apply requires --backup-root outside the data directory.
Legacy Minibus zero rows are discarded only when their route/count signature
matches zero-price headings in a detailed historical file. Legacy Taxi files
are left alone: only ISO-dated, four-column taksi-dolmus observations are fixed.
"""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re

from route_output import FIELDS, normalize, price_value


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def serialize(rows):
    output = io.StringIO(newline='')
    writer = csv.DictWriter(output, FIELDS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().encode('utf-8-sig')


def signature(rows, name_field, price_field):
    return tuple(sorted(Counter(
        row[name_field].split(' | ')[0].strip()
        for row in rows if not price_value(row[price_field])
    ).items()))


def migrate(root, backup=None, apply=False):
    root = root.resolve()
    if apply and (backup is None or backup.resolve().is_relative_to(root)):
        raise ValueError('A backup directory outside the data directory is required')
    # Establish known non-fare heading signatures from detailed records first.
    valid_headings = set()
    files = sorted((root / 'Minibus').rglob('*.csv'))
    for path in files:
        fields, rows = read(path)
        if fields == FIELDS:
            normalize(rows, 'Minibus')  # Reject unexpected zero fares.
            valid_headings.add(signature(rows, 'product_name', 'price'))
    files += sorted(path for path in (root / 'Taxi').glob('*.csv')
                    if re.search(r'\d{4}-\d{2}-\d{2}', path.name))
    changes = []
    plans = []
    for path in files:
        source = 'Minibus' if 'Minibus' in path.relative_to(root).parts else 'Taxi'
        fields, records = read(path)
        legacy = fields == ['Güzergah', 'Ücret']
        if legacy:
            if source != 'Minibus' or signature(records, 'Güzergah', 'Ücret') not in valid_headings:
                raise ValueError(f'Unverified legacy zero-price rows: {path}')
            mapped = [dict(product_name=row['Güzergah'], price=row['Ücret'])
                      for row in records]
            excluded = [row for row in mapped if not price_value(row['price'])]
            positive = [row for row in mapped if price_value(row['price']) > 0]
            rows, unexpected = normalize(positive, source)
            assert not unexpected
        elif fields == FIELDS:
            mapped = records
            rows, excluded = normalize(records, source)
        else:
            raise ValueError(f'Unexpected schema: {path}: {fields}')
        # The ordered positive observations, including repeated equal fares,
        # must survive exactly once. No averaging or deduplication is allowed.
        positive = [row for row in mapped if price_value(row['price']) > 0]
        assert len(positive) == len(rows)
        for old, new in zip(positive, rows):
            base = re.sub(r'\s+', ' ', old['product_name']).strip()
            assert new['product_name'] == base or re.fullmatch(
                re.escape(base) + r' \| tarife satırı \d+', new['product_name'])
            assert price_value(old['price']) == price_value(new['price'])
        assert normalize(rows, source)[0] == rows
        before = path.read_bytes()
        after = serialize(rows)
        if before == after:
            continue
        relative = path.relative_to(root)
        changes.append(dict(path=relative.as_posix(), source=source,
                            before_rows=len(records), after_rows=len(rows),
                            excluded_zero_headings=len(excluded), legacy=legacy,
                            before_sha256=hashlib.sha256(before).hexdigest(),
                            after_sha256=hashlib.sha256(after).hexdigest()))
        plans.append((path, relative, before, after))
    if apply:
        backup.mkdir(parents=True, exist_ok=True)
        for path, relative, before, after in plans:
            saved = backup / relative
            saved.parent.mkdir(parents=True, exist_ok=True)
            if saved.exists() and saved.read_bytes() != before:
                raise ValueError(f'Backup collision: {saved}')
            if not saved.exists():
                saved.write_bytes(before)
        for path, relative, before, after in plans:
            if path.read_bytes() != before:
                raise ValueError(f'File changed during migration: {path}')
            path.write_bytes(after)
        (backup / 'migration.json').write_text(
            json.dumps(changes, ensure_ascii=False, indent=2), encoding='utf-8')
    return changes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-root', type=Path, required=True,
                        help='Datas/07_Transport/PublicTransportation')
    parser.add_argument('--backup-root', type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    changes = migrate(args.data_root, args.backup_root, args.apply)
    print(json.dumps(dict(changed_files=len(changes),
                          sources=dict(Counter(row['source'] for row in changes)),
                          excluded_zero_headings=sum(row['excluded_zero_headings'] for row in changes),
                          applied=args.apply), indent=2))
