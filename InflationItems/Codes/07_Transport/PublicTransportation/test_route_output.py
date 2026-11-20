import unittest
from decimal import Decimal
from pathlib import Path
import json
import tempfile
from unittest.mock import patch

from bs4 import BeautifulSoup

from route_output import normalize, parse_route_table, price_value, save


class RouteOutputTests(unittest.TestCase):
    def setUp(self):
        environment = patch.dict('os.environ', {'INFLATION_DIAGNOSTICS_ROOT': ''})
        environment.start()
        self.addCleanup(environment.stop)

    def test_turkish_and_numeric_prices(self):
        for text in ('1.250,50 TL', '1250.50', '₺1.250,50'):
            self.assertEqual(price_value(text), Decimal('1250.50'))
        for text in ('TL', '5-10 TL', 'NaN', '-20', '20 TL indirim'):
            with self.assertRaises(ValueError):
                price_value(text)

    def test_preserves_repeated_fares_and_removes_only_route_heading(self):
        records = [
            {'product_name': 'A1 | Güzergah // Güzergah', 'price': '0 TL'},
            {'product_name': 'A1 | Durak\nA // Durak B', 'price': '45 TL'},
            {'product_name': 'A1 | Durak A // Durak B', 'price': '45 TL'},
            {'product_name': 'A1 | Durak A // Durak B', 'price': '40 TL'},
        ]
        rows, excluded = normalize(records, 'Minibus')
        self.assertEqual([r['price'] for r in rows], ['45.00', '45.00', '40.00'])
        self.assertEqual(len(excluded), 1)
        self.assertEqual(len({r['product_name'] for r in rows}), 3)
        self.assertEqual(normalize(rows, 'Minibus')[0], rows)

    def test_real_zero_fare_fails_instead_of_being_discarded(self):
        with self.assertRaises(ValueError):
            normalize([dict(product_name='A1 | Durak A // Durak B', price='0 TL')], 'Minibus')

    def test_taksi_dolmus_is_shared_minibus_code(self):
        rows, _ = normalize([dict(product_name='D1 | A - B', price='45 TL')], 'Taxi')
        self.assertEqual(rows[0]['sub_category_number'], '0732106')

    @staticmethod
    def table(body):
        return BeautifulSoup('<table><tr><th>Route</th><th>Fare</th></tr>' + body + '</table>', 'html.parser').table

    def test_each_route_must_have_a_positive_fare(self):
        valid = self.table('<tr><td>A-B</td><td>30,00 TL</td></tr>')
        self.assertEqual(parse_route_table(valid, 'D1', 'Taxi'), [('D1 | A-B', '30,00 TL')])
        for source in ('Minibus', 'Taxi'):
            with self.subTest(source=source), self.assertRaises(ValueError):
                parse_route_table(self.table(''), 'D2', source)
        heading_only = self.table('<tr><td>Güzergah</td><td>Güzergah</td><td>0 TL</td></tr>')
        with self.assertRaises(ValueError):
            parse_route_table(heading_only, 'M1', 'Minibus')

    def test_bad_fare_in_otherwise_priced_route_is_not_silently_skipped(self):
        for bad in ('YOK', '', '30 TL / 40 TL'):
            table = self.table('<tr><td>A-B</td><td>30,00 TL</td></tr>'
                               f'<tr><td>A-C</td><td>{bad}</td></tr>')
            with self.subTest(fare=bad), self.assertRaises(ValueError):
                parse_route_table(table, 'D1', 'Taxi')

    def test_minibus_real_fares_survive_heading_validation(self):
        table = self.table('<tr><td>Güzergah</td><td>Güzergah</td><td>0 TL</td></tr>'
                           '<tr><td>A</td><td>B</td><td>45 TL</td></tr>')
        pairs = parse_route_table(table, 'M1', 'Minibus')
        rows, excluded = normalize([dict(product_name=n, price=p) for n,p in pairs], 'Minibus')
        self.assertEqual(len(excluded), 1)
        self.assertEqual([r['price'] for r in rows], ['45.00'])

    def test_live_four_column_distance_is_not_mistaken_for_fare(self):
        markup = '<table><tr><th>BİNİŞ YERİ</th><th>İNİŞ YERİ</th><th>ÜCRET</th><th>UZUNLUK</th></tr>'
        markup += '<tr><td>A</td><td>B</td><td>45 TL</td><td>6,35 KM</td></tr></table>'
        table = BeautifulSoup(markup, 'html.parser').table
        self.assertEqual(parse_route_table(table, 'M1', 'Minibus'), [('M1 | A  //  B', '45 TL')])
        with self.assertRaises(ValueError):
            parse_route_table(BeautifulSoup(markup.replace('UZUNLUK', 'BAŞKA ÜCRET'), 'html.parser').table, 'M1', 'Minibus')

    def test_exact_unpublished_template_requires_an_explicit_diagnostic(self):
        markup = '<table><tr><th>BİNİŞ YERİ</th><th>İNİŞ YERİ</th><th>ÜCRET</th><th>UZUNLUK</th></tr>'
        markup += '<tr><td></td><td></td><td>TL</td><td>KM</td></tr></table>'
        table = BeautifulSoup(markup, 'html.parser').table
        with self.assertRaises(ValueError):
            parse_route_table(table, 'D13-D14', 'Taxi')
        unpublished = []
        self.assertEqual(parse_route_table(table, 'D13-D14', 'Taxi', unpublished_routes=unpublished), [])
        self.assertEqual(unpublished, ['D13-D14'])
        for changed in (markup.replace('<td></td>', '<td>A</td>', 1),
                        markup.replace('UZUNLUK', 'DISTANCE'), markup.replace('<td>TL</td>', '<td>YOK</td>')):
            with self.subTest(markup=changed), self.assertRaises(ValueError):
                parse_route_table(BeautifulSoup(changed, 'html.parser').table, 'D13-D14', 'Taxi', unpublished_routes=[])

    def test_partial_receipt_retains_valid_fares_and_names_unpublished_routes(self):
        with tempfile.TemporaryDirectory() as folder:
            diagnostics = Path(folder) / 'diagnostics'
            with patch.dict('os.environ', {'INFLATION_DIAGNOSTICS_ROOT': str(diagnostics)}):
                path = save([dict(product_name='D1 | A-B', price='30 TL')], 'Taxi', Path(folder) / 'data',
                            unpublished_routes=['D13-D14'])
            receipt = json.loads((diagnostics / 'route_status.json').read_text(encoding='utf-8'))
            self.assertEqual(receipt, {'source':'Taxi', 'rows':1, 'unpublished_routes':['D13-D14'], 'status':'partial'})
            self.assertIn('D1 | A-B,30.00,7,0732106', path.read_text(encoding='utf-8-sig'))

    def test_flush_failure_leaves_no_final_or_temporary_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch('route_output.os.fsync', side_effect=OSError('disk unavailable')):
                with self.assertRaises(OSError):
                    save([dict(product_name='D1 | A-B', price='30 TL')], 'Taxi', folder)
            self.assertFalse([p for p in Path(folder).rglob('*') if p.is_file()])

    def test_competing_publication_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            def competing_writer(temporary, destination):
                Path(destination).write_bytes(b'competing complete observation')
                raise FileExistsError(destination)
            with patch('route_output.os.link', side_effect=competing_writer):
                with self.assertRaises(FileExistsError):
                    save([dict(product_name='D1 | A-B', price='30 TL')], 'Taxi', folder)
            files = [p for p in Path(folder).rglob('*') if p.is_file()]
            self.assertEqual(len(files), 1)
            self.assertEqual(files[0].read_bytes(), b'competing complete observation')

    def test_successful_publication_is_complete_and_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            records = [dict(product_name='D1 | A-B', price='30 TL')]
            result = save(records, 'Taxi', folder)
            content = result.read_bytes()
            self.assertIn(b'D1 | A-B,30.00,7,0732106', content)
            with self.assertRaises(FileExistsError):
                save(records, 'Taxi', folder)
            self.assertEqual(result.read_bytes(), content)
            self.assertEqual(len([p for p in Path(folder).rglob('*') if p.is_file()]), 1)


if __name__ == '__main__':
    unittest.main()
