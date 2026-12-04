"""Adapters for the existing collectors; no Git writes or scheduled UI prompts."""
import argparse
import csv
from datetime import datetime
import importlib
import importlib.util
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
from zoneinfo import ZoneInfo

APP = Path(__file__).resolve().parent
FIELDS = ['product_name', 'price', 'category_number', 'sub_category_number']
VEHICLES = dict(Toyota='toyota', Renault='renault', Hyundai='hyundai', Honda='honda',
                Mondial='mondial', Decathlon='decathlon_live', Salcano='salcano',
                Lastikcim='lastikcim', Euromaster='euromaster')
PUBLIC = dict(Boat='Boat/boatScraper.py', Ferry='Ferry/ferryScrape.py',
              Minibus='Minibus/Scraper.py', Taxi='Taxi/scraper.py', Train='Train/trainScrape.py')
TARIFF_GROUPS = dict(PetrolOfisi='FuelAndTariffs', Opet='FuelAndTariffs',
                     IsikSurucu='Services', TUVTURK='Services', YurticiKargo='Services')


def marketplace_price(value):
    """Remove Akakce's offer-count label without treating it as part of the price."""
    from transport_common import parse_price
    value = re.sub(r'\s*(?:\+\s*\d+|TEK)\s*F[İI]YAT\s*$', '', str(value), flags=re.IGNORECASE)
    return parse_price(value.replace('TL', '').strip())


def load_file(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--kind', required=True, choices=['restaurants', 'tariff', 'vehicle', 'public', 'marketplace', 'additional_tariff', 'additional_service'])
    parser.add_argument('--source', required=True)
    parser.add_argument('--run-dir', required=True, type=Path)
    args = parser.parse_args()
    repo = args.run_dir / 'repository'
    data = repo / 'InflationItems/Datas'
    transport = repo / 'InflationItems/Codes/07_Transport'
    raw_dir = args.run_dir / 'raw' / args.source
    raw_dir.mkdir(parents=True, exist_ok=True)
    os.chdir(raw_dir)
    if args.kind == 'restaurants':
        sys.path.insert(0, str(APP / 'category11/Codes'))
        from scraper_common.paths import CODES_ROOT, CATEGORY_CSV
        from scraper_common.providers import discover
        from scraper_common.classification import terminal_codes
        import run_all
        providers = discover(CODES_ROOT)
        if not providers or len(terminal_codes()) != 20 or not CATEGORY_CSV.is_file():
            raise RuntimeError('Category 11 source discovery/taxonomy preflight failed')
        report = run_all.run_all(datas_root=data / '11_Restaurants',
                                 only=os.environ.get('INFLATION_CATEGORY11_ONLY', '').split(',') if os.environ.get('INFLATION_CATEGORY11_ONLY') else None,
                                 audit_path=args.run_dir / 'logs/category11-items.csv')
        summary = {'provider_count': len(providers), 'providers': [
            {'name': entry.provider, 'kind': entry.kind, 'status': entry.status,
             'rows': entry.row_count, 'message': entry.message}
            for entry in report.entries]}
        (args.run_dir / 'logs/category11-results.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
        return 0 if report.entries and report.ok else 1
    if args.kind == 'tariff':
        sys.path.insert(0, str(transport / 'FuelAndTariffs'))
        import run_tariffs
        return run_tariffs.main(['--sources', args.source, '--output-root', str(data / '07_Transport/FuelAndTariffs')])
    if args.kind == 'additional_tariff':
        return subprocess.call([sys.executable, '-u', str(transport / TARIFF_GROUPS[args.source] / args.source / 'scraper.py'),
                                '--output-root', str(data),
                                '--evidence-root', str(raw_dir)])
    if args.kind == 'additional_service':
        if args.source in {'EnuygunDomestic', 'EnuygunInternational'}:
            source = {'EnuygunDomestic': 'domestic', 'EnuygunInternational': 'international'}[args.source]
            script = 'PublicTransportation/Flights/flight_quotes.py'
        elif args.source == 'EnuygunWindyCar':
            source = 'enuygun_windycar'
            script = 'Services/rental_quotes.py'
        elif args.source == 'MetroTurizm':
            source = 'metro'
            script = 'PublicTransportation/IntercityBus/metro_bus_scraper.py'
        else:
            source = {'IKEA': 'ikea', 'EtasNakliyat': 'etas', 'MetroTurizm': 'metro'}[args.source]
            script = 'Services/additional_services_scraper.py'
        return subprocess.call([sys.executable, '-u', str(transport / script),
                                '--source', source, '--output-root', str(data / '07_Transport'),
                                '--evidence-root', str(raw_dir)])
    if args.kind == 'vehicle':
        sys.path.insert(0, str(transport / 'VehiclePrices'))
        from transport_common import publish
        module = importlib.import_module(VEHICLES[args.source])
        options = {'headless': True} if args.source == 'Decathlon' else ({'hidden': True} if args.source == 'Salcano' else {'headed': False})
        result = module.collect(**options)
        rows = result[0]
        if not rows:
            raise ValueError('Collector returned no prices')
        day = rows[0]['collected_at'][:10]
        target = publish(data / '07_Transport/VehiclePrices', args.source, day, rows)
        print(f'{args.source}: {len(rows)} rows -> {target}', flush=True)
        return 0
    if args.kind == 'public':
        path = transport / 'PublicTransportation' / PUBLIC[args.source]
        if args.source == 'Train':
            module = load_file(path, 'tcdd_source')
            return module.main([
                '--output-dir', str(data / '07_Transport/PublicTransportation/Train'),
                '--diagnostics-dir', str(raw_dir),
            ])
        elif args.source == 'Ferry':
            module = load_file(path, 'ido_source')
            return module.main([
                '--output-dir', str(data / '07_Transport/PublicTransportation/Ferry'),
                '--evidence-dir', str(raw_dir),
            ])
        else:
            os.environ['INFLATION_DATA_ROOT'] = str(data)
            os.environ['INFLATION_DIAGNOSTICS_ROOT'] = str(raw_dir)
            runpy.run_path(str(path), run_name='__main__')
        return 0
    sys.path.insert(0, str(transport / 'VehiclePrices'))
    sys.path.insert(0, str(transport.parent))
    from price_csv import is_unresolved_atv
    day = datetime.now(ZoneInfo('Europe/Istanbul')).date().isoformat()
    path = transport / 'VehiclePrices' / f'{args.source.lower()}_scraper.py'
    module = load_file(path, f'{args.source.lower()}_source')
    instance = module.ArabamScraper() if args.source == 'Arabam' else module.AkakceScraper()
    instance.run(max_pages=2 if args.source == 'Arabam' else 1)
    instance.export_csv()
    if args.source == 'Arabam':
        instance.export_prices(data / '07_Transport/VehiclePrices/Arabam')
        return 0
    records = instance.data_current
    if not records:
        raise ValueError('Collector returned no prices; no daily CSV created')
    rows = []
    for record in records:
        name_parts = [args.source] + [str(record.get(key, '')).strip() for key in ('Model', 'Title', 'Year', 'KM', 'URL')]
        name = str(record.get('Title', '')).strip() if args.source == 'Akakce' else ' | '.join(value for value in name_parts if value)
        price = marketplace_price(record.get('Price', ''))
        if not price or not record.get('Title'):
            raise ValueError('Source record has no valid product title or price; inspect raw CSV')
        # A used car's fuel cannot be inferred reliably from its advert title.
        code = {'Motosiklet': '0712001', 'Bisiklet': '0713001'}.get(record.get('Category'), '0') if args.source == 'Akakce' else '0'
        if args.source == 'Akakce' and is_unresolved_atv(name):
            code = '0'
        rows.append(dict(zip(FIELDS, [name, price, '7', code])))
    filename = f'akakce_guncel_{day}.csv' if args.source == 'Akakce' else f'arabam_{day}.csv'
    target = data / '07_Transport/VehiclePrices' / args.source / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f'{args.source}: {len(rows)} rows -> {target}', flush=True)
    if any(row['sub_category_number'] in ('', '0') for row in rows):
        print('REVIEW: some subcategory codes are unknown; not guessed from advert titles', flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
