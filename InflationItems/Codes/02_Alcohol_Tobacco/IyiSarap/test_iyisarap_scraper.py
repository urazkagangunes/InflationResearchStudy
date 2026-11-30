import copy
import csv
import io
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import iyisarap_scraper as scraper


def product(identifier=1, price='1250.00', available=True, kind='Kırmızı Şarap'):
    return {'id': identifier, 'title': f'Örnek Şarap {identifier}', 'product_type': kind,
            'body_html': '<ul><li><strong>Rekolte:</strong> 2022</li>'
                         '<li><strong>Hacim:</strong> 75 cl (750 ml)</li></ul>',
            'variants': [{'id': identifier * 10, 'product_id': identifier,
                          'title': 'Default Title', 'price': price,
                          'available': available, 'compare_at_price': '2000.00',
                          'grams': 9999}]}


class CollectorTests(unittest.TestCase):
    def test_pagination_includes_later_pages_and_verifies_first(self):
        calls = []
        pages = {1: [product(1), product(2)], 2: [product(3)], 3: []}
        def fetch(page, size):
            calls.append(page)
            return copy.deepcopy(pages[page])
        rows, stats = scraper.collect(fetch, page_size=2)
        self.assertEqual(calls, [1, 2, 3, 1])
        self.assertEqual(len(rows), 3)
        self.assertEqual(stats['catalog_products'], 3)
        self.assertEqual(rows[0]['price'], '1250.00')  # current price, never compare-at
        self.assertIn('hacim: 75 cl (750 ml)', rows[0]['product_name'])
        self.assertEqual(rows[0]['product_name'], 'Örnek Şarap 1 | hacim: 75 cl (750 ml)')
        self.assertNotIn('rekolte', rows[0]['product_name'])
        self.assertNotIn('IyiSarap:', rows[0]['product_name'])
        self.assertNotIn('9999', rows[0]['product_name'])  # shipping mass is not volume

    def test_variants_are_distinct_and_stock_is_respected(self):
        p = product()
        p['variants'][0]['title'] = '75 cl'
        p['variants'].append(dict(p['variants'][0], id=11, title='150 cl', price='2200.00'))
        unavailable = product(2, available=False)
        rows, stats = scraper.collect(lambda page, size: [p, unavailable] if page == 1 else [])
        self.assertEqual(len(rows), 2)
        self.assertEqual(len({r['product_name'] for r in rows}), 2)
        self.assertEqual(stats['unavailable_variants'], 1)
        self.assertIn('hacim: 150 cl', rows[1]['product_name'] + rows[0]['product_name'])

    def test_packages_are_not_divided_and_non_drinks_are_excluded(self):
        products = [product(1, kind='Bundle', price='3500.00'),
                    product(2, kind='Şarap Kadehi'), product(3)]
        rows, stats = scraper.collect(lambda page, size: products if page == 1 else [])
        package = next(r for r in rows if r['sub_category_number'] == '0')
        self.assertEqual(package['price'], '3500.00')
        self.assertEqual(stats['wine_packages'], 1)
        self.assertEqual(stats['excluded_types'], {'Şarap Kadehi': 1})

    def test_conflicting_or_invalid_data_stops_collection(self):
        for bad in ('0', '-10', 'NaN', 'Infinity', '12.345', 'price missing'):
            with self.subTest(price=bad), self.assertRaises(ValueError):
                scraper.collect(lambda page, size: [product(price=bad)] if page == 1 else [])
        with self.assertRaises(ValueError):
            scraper.collect(lambda page, size: [product()], max_pages=3)

    def test_page_limit_is_not_silent_truncation(self):
        with self.assertRaises(ValueError):
            scraper.collect(lambda page, size: [product(page)], max_pages=3)

    def test_catalog_changes_during_collection_are_detected(self):
        first_reads = []
        def fetch(page, size):
            if page != 1:
                return []
            first_reads.append(True)
            return [product(price='1200.00' if len(first_reads) == 1 else '1300.00')]
        with self.assertRaises(ValueError):
            scraper.collect(fetch)

    def test_csv_has_only_four_columns_and_preserves_existing_file(self):
        rows, _ = scraper.collect(lambda page, size: [product()] if page == 1 else [])
        with tempfile.TemporaryDirectory() as folder:
            path = scraper.save_csv(rows, folder, '2026-10-22')
            original = path.read_bytes()
            parsed = list(csv.reader(io.StringIO(original.decode('utf-8-sig'))))
            self.assertEqual(parsed[0], list(scraper.FIELDS))
            self.assertEqual(len(parsed[1]), 4)
            self.assertEqual(parsed[1][2:], ['02', '0212101'])
            with self.assertRaises(FileExistsError):
                scraper.save_csv(rows, folder, '2026-10-22')
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual([p.name for p in Path(folder).iterdir()], [path.name])

    def test_verify_currency_reads_homepage(self):
        seen = []
        def fake_request(url):
            seen.append(url)
            return b'<script>Shopify.currency = {"active":"TRY","rate":"1.0"};</script>'
        with mock.patch.object(scraper, 'request_bytes', side_effect=fake_request):
            scraper.verify_currency()
        self.assertEqual(seen, ['https://iyisarap.plus/'])
        with mock.patch.object(scraper, 'request_bytes',
                               return_value=b'<script>Shopify.currency = {"active":"USD"};</script>'):
            with self.assertRaises(ValueError):
                scraper.verify_currency()

    def test_retry_after_is_honored_and_clamped_on_429(self):
        class FakeResponse:
            def __init__(self, status_code, headers=None, body=b''):
                self.status_code = status_code
                self.headers = headers or {}
                self.url = 'https://iyisarap.plus/products.json?limit=250&page=1'
                self._body = body

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def raise_for_status(self):
                if self.status_code >= 400:
                    raise scraper.requests.HTTPError(f'{self.status_code}')

            def iter_content(self, chunk_size=65536):
                yield self._body

        calls = [
            FakeResponse(429, {'Retry-After': '60'}),
            FakeResponse(429, {'Retry-After': '999'}),
            FakeResponse(200, body=b'{"products":[]}'),
        ]
        sleeps = []
        with mock.patch.object(scraper.requests, 'get', side_effect=calls), \
             mock.patch.object(scraper.time, 'sleep', side_effect=sleeps.append):
            body = scraper.request_bytes('https://iyisarap.plus/products.json?limit=250&page=1')
        self.assertEqual(body, b'{"products":[]}')
        self.assertEqual(sleeps, [60.0, float(scraper.MAX_RETRY_AFTER)])


if __name__ == '__main__':
    unittest.main()
