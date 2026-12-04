"""Daily, isolated collection with source logs and atomic, dated ZIP exports."""
import argparse
from contextlib import contextmanager
import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time
import zipfile
from zoneinfo import ZoneInfo

APP = Path(__file__).resolve().parent
TZ = ZoneInfo('Europe/Istanbul')
FIELDS = ['product_name', 'price', 'category_number', 'sub_category_number']


def jobs():
    result = [dict(id='Category11', kind='restaurants', source='Category11', timeout=5400)]
    result += [dict(id=name, kind='tariff', source=name, timeout=900)
               for name in ['EPDKPetrol', 'EPDKLPG', 'ZES', 'Trugo', 'KGM', 'IETT', 'EGO', 'ESHOT', 'TUHIM']]
    result += [dict(id=name, kind='public', source=name, timeout=900 if name == 'Minibus' else 300)
               for name in ['Boat', 'Ferry', 'Minibus', 'Taxi', 'Train']]
    result += [dict(id=name, kind='vehicle', source=name, timeout=600)
               for name in ['Toyota', 'Renault', 'Hyundai', 'Honda', 'Mondial', 'Decathlon', 'Salcano', 'Lastikcim', 'Euromaster']]
    result += [dict(id=name, kind='marketplace', source=name, timeout=600) for name in ['Akakce', 'Arabam']]
    result += [dict(id=name, kind='additional_tariff', source=name, timeout=600)
               for name in ['PetrolOfisi', 'Opet', 'IsikSurucu', 'TUVTURK', 'YurticiKargo']]
    result += [dict(id=name, kind='additional_service', source=name, timeout=900)
               for name in ['IKEA', 'EtasNakliyat', 'MetroTurizm', 'EnuygunDomestic', 'EnuygunInternational', 'EnuygunWindyCar']]
    return result


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')
    os.replace(temporary, path)


def diagnostic_json(path, entry):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        entry.setdefault('diagnostic_warnings', []).append(f'{path.name}: {error}')
        return None


def validate_csv(path, day, allowed_codes):
    errors, warnings, counts = [], [], {}
    names = set()
    if day not in path.name:
        errors.append('filename does not contain the actual collection date')
    with path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            return dict(rows=0, errors=['unexpected CSV columns'], warnings=[], codes={})
        count = 0
        for number, row in enumerate(reader, 2):
            count += 1
            if None in row or any(row.get(field) is None for field in FIELDS):
                errors.append(f'row {number}: incorrect number of CSV fields')
            name = (row.get('product_name') or '').strip()
            if not name or name in names:
                errors.append(f'row {number}: empty or duplicate product name')
            names.add(name)
            try:
                raw_price = row.get('price') or ''
                if not re.fullmatch(r'\d+(?:\.\d+)?', raw_price):
                    raise InvalidOperation
                price = Decimal(raw_price)
                if not price.is_finite() or price <= 0:
                    raise InvalidOperation
            except InvalidOperation:
                errors.append(f'row {number}: invalid/nonpositive price')
            group = (row.get('category_number') or '').lstrip('0')
            expected_group = '11' if '11_Restaurants' in path.parts else '7'
            if group != expected_group:
                errors.append(f'row {number}: incorrect category')
            code = (row.get('sub_category_number') or '').strip()
            if not re.fullmatch(r'\d+', code):
                errors.append(f'row {number}: subcategory must be an integer code or 0')
            canonical = code.zfill(7)
            if canonical not in allowed_codes or not canonical.startswith(expected_group.zfill(2)):
                warnings.append(f'row {number}: unknown subcategory {code!r}')
            counts[canonical] = counts.get(canonical, 0) + 1
    if not count:
        errors.append('header-only CSV')
    return dict(rows=count, errors=errors[:20], warnings=warnings[:20], codes=counts)


def job_status(returncode, good_files):
    if returncode == 2:
        return 'blocked'
    if returncode != 0:
        return 'partial' if good_files else 'failed'
    return 'success' if good_files else 'empty'


def due(now, scheduled, state):
    if not scheduled:
        return True
    local = now.astimezone(TZ)
    if local.hour < 17:
        return False
    return not state.get('finished')


@contextmanager
def exclusive_lock(path):
    import fcntl
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            yield False
            return
        try:
            yield True
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def execute(job, run_dir):
    log = run_dir / 'logs' / f"{job['id']}.log"
    command = [sys.executable, '-u', str(APP / 'collect_one.py'), '--kind', job['kind'],
               '--source', job['source'], '--run-dir', str(run_dir)]
    env = dict(os.environ, TZ='Europe/Istanbul', PYTHONUNBUFFERED='1', PYTHONDONTWRITEBYTECODE='1',
               INFLATION_BROWSER_PROFILE_ROOT=str(APP / 'private/browser-profiles'))
    started = datetime.now(TZ).isoformat(timespec='seconds')
    with log.open('w', encoding='utf-8') as output:
        process = subprocess.Popen(command, env=env, stdout=output, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = process.wait(timeout=job['timeout'])
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()
            output.write('\nTIMEOUT: source exceeded its bounded execution time\n')
            code = 124
    return dict(id=job['id'], kind=job['kind'], returncode=code, started=started,
                finished=datetime.now(TZ).isoformat(timespec='seconds'), log=str(log.relative_to(run_dir)))


def run(args):
    selected = [job for job in jobs() if not args.only or job['id'] in args.only]
    if not selected or (args.only and set(args.only) - {job['id'] for job in selected}):
        raise ValueError('No matching jobs or unknown job name')
    if args.plan:
        print(json.dumps(selected, indent=2))
        return 0
    started = datetime.now(TZ)
    day = started.date().isoformat()
    state_path = APP / 'private/state' / f'{day}.json'
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    if not due(started, args.scheduled, state):
        print('No scheduled run is due', flush=True)
        return 0
    with exclusive_lock(APP / 'private/collect.lock') as acquired:
        if not acquired:
            print('Collection already running; skipped duplicate invocation', flush=True)
            return 0
        run_id = started.strftime('%Y-%m-%d_%H%M%S')
        run_dir = APP / 'private/runs' / run_id
        run_dir.mkdir(parents=True)
        (run_dir / 'logs').mkdir()
        shutil.copytree(APP / 'repository', run_dir / 'repository')
        if args.scheduled:
            write_json(state_path, dict(run_id=run_id, started=started.isoformat(), finished=False))
        with (APP / 'taxonomy.csv').open(encoding='utf-8-sig', newline='') as handle:
            allowed = {row['code'] for row in csv.DictReader(handle) if len(row['code']) == 7}
        summary = dict(run_id=run_id, date=day, started=started.isoformat(), scheduled=args.scheduled,
                       source_commit=json.loads((APP / 'source-manifest.json').read_text())['commit'], jobs=[], files=[])
        manifest = json.loads((APP / 'source-manifest.json').read_text())
        if manifest.get('source_overrides'):
            summary['source_overrides'] = manifest['source_overrides']
        data_root = run_dir / 'repository/InflationItems/Datas'
        known = set()
        for job in selected:
            print(f"START {job['id']}", flush=True)
            try:
                entry = execute(job, run_dir)
            except OSError as error:
                # A failed subprocess launch must not suppress later sources.
                entry = dict(id=job['id'], kind=job['kind'], returncode=1,
                             message=f'Could not launch collector: {error}',
                             finished=datetime.now(TZ).isoformat(timespec='seconds'))
            details = run_dir / 'logs/category11-results.json'
            if job['id'] == 'Category11' and details.is_file():
                provider_details = diagnostic_json(details, entry)
                if isinstance(provider_details, dict):
                    entry['providers'] = provider_details.get('providers', [])
            if job['id'] == 'Train':
                train_status = run_dir / 'raw/Train/train_status.json'
                if train_status.is_file():
                    try:
                        train_report = json.loads(train_status.read_text(encoding='utf-8'))
                        entry['collection_details'] = train_report
                        entry['message'] = train_report.get('message', 'See train collection details.')
                    except (OSError, ValueError) as error:
                        entry['message'] = f'Train diagnostics could not be read: {error}'
                elif entry['returncode'] == 2:
                    entry['message'] = 'TCDD access requires security verification.'
            if job['id'] in {'Minibus', 'Taxi'}:
                receipt = run_dir / 'raw' / job['source'] / 'route_status.json'
                if receipt.is_file():
                    entry['collection_details'] = diagnostic_json(receipt, entry)
            if job['id'] == 'Ferry':
                receipt = run_dir / 'raw' / job['source'] / 'ferry_status.json'
                if receipt.is_file():
                    entry['collection_details'] = diagnostic_json(receipt, entry)
            if job['kind'] in {'additional_tariff', 'additional_service'}:
                receipt_names = ('receipt.json',) if job['kind'] == 'additional_tariff' else ('result.json', 'receipt.json')
                receipts = sorted(path for name in receipt_names for path in (run_dir / 'raw' / job['source']).rglob(name))
                entry['collection_details'] = [diagnostic_json(path, entry) for path in receipts]
                if not receipts:
                    entry.setdefault('diagnostic_warnings', []).append('Source receipt was not written')
            new_files = set(data_root.rglob('*.csv')) - known if data_root.exists() else set()
            known.update(new_files)
            entry['files'] = []
            for path in sorted(new_files):
                try:
                    result = validate_csv(path, day, allowed)
                except (OSError, UnicodeError, csv.Error) as error:
                    result = dict(rows=0, errors=[f'CSV cannot be read: {error}'], warnings=[], codes={})
                try:
                    digest = hashlib.sha256(path.read_bytes()).hexdigest()
                except OSError:
                    digest = None
                result.update(path=path.relative_to(run_dir / 'repository').as_posix(), job=job['id'], sha256=digest)
                summary['files'].append(result)
                if not result['errors']:
                    entry['files'].append(result['path'])
            entry['status'] = job_status(entry['returncode'], entry['files'])
            source_warnings = any(item.get('warnings') for item in summary['files'] if item['job'] == job['id'])
            if (entry.get('diagnostic_warnings') or source_warnings) and entry['status'] == 'success':
                entry['status'] = 'partial'
            summary['jobs'].append(entry)
            write_json(run_dir / 'status.json', summary)
            print(f"END {job['id']}: {entry['status']}; {len(entry['files'])} usable CSVs", flush=True)
        coverage = {}
        for item in summary['files']:
            if not item['errors']:
                for code, count in item['codes'].items():
                    coverage[code] = coverage.get(code, 0) + count
        summary['category11_missing_codes'] = sorted(code for code in allowed if code.startswith('11') and not coverage.get(code))
        summary['finished'] = datetime.now(TZ).isoformat()
        summary['status'] = 'success' if all(job['status'] == 'success' for job in summary['jobs']) and all(not item['errors'] and not item['warnings'] for item in summary['files']) else 'partial'
        write_json(run_dir / 'status.json', summary)
        export = APP / 'exports' / day
        export.mkdir(parents=True, exist_ok=True)
        os.chmod(APP / 'exports', 0o750)
        os.chmod(export, 0o750)
        zip_path = export / f'inflation_{run_id}.zip'
        temporary_zip = zip_path.with_suffix('.zip.tmp')
        with zipfile.ZipFile(temporary_zip, 'w', zipfile.ZIP_DEFLATED) as archive:
            for item in summary['files']:
                if not item['errors']:
                    archive.write(run_dir / 'repository' / item['path'], item['path'])
            archive.writestr('COLLECTION_STATUS.json', json.dumps(summary, ensure_ascii=False, indent=2))
            archive.writestr('READ_ME.txt', 'CSV files retain their repository-relative folders. Read COLLECTION_STATUS.json before uploading. Missing, blocked, partial and unclassified sources are explicitly reported. No Git operation is performed.\n')
        os.replace(temporary_zip, zip_path)
        os.chmod(zip_path, 0o640)
        latest = export / 'latest.zip'
        temp_latest = export / 'latest.zip.tmp'
        shutil.copyfile(zip_path, temp_latest)
        os.chmod(temp_latest, 0o640)
        os.replace(temp_latest, latest)
        write_json(export / 'COLLECTION_STATUS.json', summary)
        os.chmod(export / 'COLLECTION_STATUS.json', 0o640)
        if args.scheduled:
            write_json(state_path, dict(run_id=run_id, finished=True, status=summary['status']))
        print(f"EXPORT {zip_path}; status={summary['status']}", flush=True)
        return 0 if summary['status'] == 'success' else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scheduled', action='store_true')
    parser.add_argument('--plan', action='store_true')
    parser.add_argument('--only', nargs='+')
    raise SystemExit(run(parser.parse_args()))
