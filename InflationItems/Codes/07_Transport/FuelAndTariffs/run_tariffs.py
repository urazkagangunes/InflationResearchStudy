"""Run missing official fuel/transport tariff collectors, without Git operations."""
import argparse
import sys
import requests
from common import Client, default_data_root, save, today
import charging
import epdk
import kgm
import municipal
import tuhim

SOURCES = ('EPDKPetrol', 'EPDKLPG', 'ZES', 'Trugo', 'KGM', 'IETT', 'EGO', 'ESHOT', 'TUHIM')


def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace', line_buffering=True)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', nargs='+', choices=SOURCES, default=list(SOURCES))
    parser.add_argument('--output-root', default=default_data_root())
    parser.add_argument('--provinces', type=int, nargs='+', help='EPDK il kodları; varsayılan tüm iller, İstanbul 341/342')
    parser.add_argument('--max-fuel-age-days', type=int, default=0,
                        help='EPDK petrol için izin verilen kaynak yaşı; varsayılan 0. Kaynak tarihi ürün adında kalır.')
    args = parser.parse_args(argv)
    if args.max_fuel_age_days < 0:
        parser.error('--max-fuel-age-days negatif olamaz')
    day, client, failed = today(), Client(), False
    for source in dict.fromkeys(args.sources):
        try:
            problems = []
            if source.startswith('EPDK'):
                rows, problems = epdk.collect(client, source, day, args.provinces, args.max_fuel_age_days)
            elif source in charging.URLS:
                rows = charging.collect(client, source)
            elif source == 'KGM':
                rows, problems = kgm.collect(client)
            elif source in ('EGO', 'ESHOT'):
                rows = municipal.collect(client, source)
            else:
                rows = tuhim.collect(client, source)
            if problems:
                failed = True
                for problem in problems:
                    print(f'EKSİK {source}: {problem}')
            if rows:
                path, created = save(rows, source, args.output_root, day)
                print(f'{"KISMİ" if problems else "OK"} {source}: {len(rows)} kayıt; {"yazıldı" if created else "aynı dosya korundu"}: {path}')
            else:
                failed = True
                print(f'HATA {source}: doğrulanmış veri yok, dosya yazılmadı')
        except (requests.RequestException, OSError, ValueError) as error:
            failed = True
            print(f'HATA {source}: {error}')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
