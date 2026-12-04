"""Current Arabam prices with stable vehicle identities and raw evidence."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import time
import requests
from arabam_identity import FIELDS, aggregate, parse_page

class ArabamScraper:
    def __init__(self, base_url='https://www.arabam.com/ikinci-el/otomobil', evidence_dir=None):
        self.base_url = base_url
        self.headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'}
        self.day = datetime.now(timezone(timedelta(hours=3))).date().isoformat()
        self.evidence_dir = Path(evidence_dir or 'arabam-evidence') / self.day
        self.evidence_dir.mkdir(parents=True, exist_ok=True)
        self.data, self.pages = [], []

    def scrape_page(self, page_num):
        url = f'{self.base_url}?page={page_num}'
        response = requests.get(url, headers=self.headers, timeout=45)
        response.raise_for_status()
        records = parse_page(response.text, self.day)
        if not records:
            raise ValueError('No Arabam listings: access blocked or source layout changed')
        path = self.evidence_dir / f'page-{page_num}.html'
        path.write_text(response.text, encoding='utf-8')
        self.pages.append(dict(url=url, file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        self.data.extend(records)
        return True

    def run(self, max_pages=2, *, browser=False, headless=False):
        if browser:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                instance = p.chromium.launch(headless=headless)
                context = instance.new_context(locale='tr-TR', timezone_id='Europe/Istanbul')
                page = context.new_page()
                try:
                    for number in range(1, max_pages + 1):
                        url = f'{self.base_url}?page={number}'
                        response = page.goto(url, wait_until='domcontentloaded', timeout=45000)
                        if not response or response.status != 200:
                            raise ValueError('Arabam browser request was refused')
                        page.locator('tr.listing-list-item').first.wait_for(state='attached', timeout=20000)
                        html = page.content()
                        records = parse_page(html, self.day)
                        if not records:
                            raise ValueError('No usable vehicle listings')
                        path = self.evidence_dir / f'page-{number}.html'
                        path.write_text(html, encoding='utf8')
                        self.pages.append(dict(url=url, file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
                        self.data.extend(records)
                        if number < max_pages:
                            time.sleep(1)
                finally:
                    context.close()
                    instance.close()
            return
        for page in range(1, max_pages + 1):
            self.scrape_page(page)
            if page < max_pages:
                time.sleep(1)

    def export_csv(self, filename=None):
        if not self.data:
            raise ValueError('No data to export')
        path = Path(filename) if filename else self.evidence_dir / f'arabam_raw_{self.day}.csv'
        fields = list(dict.fromkeys(k for row in self.data for k in row))
        with path.open('w', encoding='utf-8-sig', newline='') as handle:
            writer = csv.DictWriter(handle, fields)
            writer.writeheader()
            writer.writerows(self.data)
        return path

    def export_prices(self, output_dir):
        rows, audit = aggregate(self.data)
        target = Path(output_dir) / f'arabam_{self.day}.csv'
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('w', encoding='utf-8-sig', newline='') as handle:
            writer = csv.DictWriter(handle, FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        (self.evidence_dir / 'receipt.json').write_text(json.dumps(dict(
            observed_day=self.day, mileage_band_km=50000, aggregation='daily median',
            pages=self.pages, cohorts=audit), ensure_ascii=False, indent=2), encoding='utf-8')
        print(f'Arabam: {len(self.data)} listings -> {len(rows)} cohorts: {target}')
        return target

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pages', type=int, default=2)
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).resolve().parents[3] / 'Datas/07_Transport/VehiclePrices/Arabam')
    parser.add_argument('--evidence-dir', type=Path)
    parser.add_argument('--browser', action='store_true', help='Use an ordinary browser when requests is refused')
    parser.add_argument('--headless', action='store_true')
    args = parser.parse_args()
    scraper = ArabamScraper(evidence_dir=args.evidence_dir)
    scraper.run(args.pages, browser=args.browser, headless=args.headless)
    scraper.export_csv()
    scraper.export_prices(args.output_dir)
