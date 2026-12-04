import csv
from datetime import date
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET
from unittest.mock import patch
from bs4 import BeautifulSoup as Soup
import common
import charging
import epdk
import kgm
import municipal
import tuhim


class TariffTests(unittest.TestCase):
    def test_money_does_not_confuse_ranges_distances_or_counts(self):
        self.assertEqual(common.money('₺ 1 .070,00'), '1070.00')
        self.assertEqual(common.money('3 15,00'), '315.00')
        self.assertEqual(common.money('77.26252', decimal='dot'), '77.26252')
        for bad in ['0', '-5', 'NaN', '12,00 - 14,98', '1 Kontör', '10 km', '20.07.2026', '1.2.3']:
            with self.subTest(value=bad), self.assertRaises(ValueError):
                common.money(bad)

    def test_petrol_excludes_old_records_without_putting_date_in_identity(self):
        root = ET.fromstring('''<Result>
        <PetrolPiyasasiIllereGoreAkaryakitFiyatlari><Tarih>2016-06-10 00:00:00.0</Tarih><YakitTipi>Motorin</YakitTipi><Il>ANKARA</Il><FirmaMarkasi>OLD</FirmaMarkasi><Fiyat>3.8</Fiyat></PetrolPiyasasiIllereGoreAkaryakitFiyatlari>
        <PetrolPiyasasiIllereGoreAkaryakitFiyatlari><Tarih>2026-10-22 00:00:00.0</Tarih><YakitTipi>Kurşunsuz Benzin 95 Oktan</YakitTipi><Il>ANKARA</Il><FirmaMarkasi>NEW</FirmaMarkasi><Fiyat>77.26</Fiyat></PetrolPiyasasiIllereGoreAkaryakitFiyatlari></Result>''')
        rows, stale = epdk.parse_petrol(root, date(2026, 10, 22))
        self.assertEqual(stale, 1)
        self.assertEqual(len(rows), 1)
        self.assertEqual('EPDK | ANKARA | NEW | Kurşunsuz Benzin 95 Oktan | TL/litre', rows[0]['product_name'])
        self.assertEqual(rows[0]['sub_category_number'], 722201)

    def test_lpg_excludes_bottled_and_bulk(self):
        root = ET.fromstring('<Results><Table><Row><c1>Tüplü LPG 12 KG</c1><c2>Firma</c2><c3>1660</c3></Row><Row><c1>Otogaz</c1><c2>Firma</c2><c3>35.5</c3></Row></Table></Results>')
        rows = epdk.parse_lpg(root, 6, date(2026, 10, 22))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['sub_category_number'], 722301)
        next_day = epdk.parse_lpg(root, 6, date(2026, 10, 23))
        self.assertEqual(rows[0]['product_name'], next_day[0]['product_name'])
        payload = ET.fromstring(epdk.payload(54, ['22/10/2026', 341]))
        self.assertEqual([n.text for n in payload.iter('parametreler')], ['22/10/2026', '341'])

    def test_soap_fault_is_never_data(self):
        with self.assertRaisesRegex(ValueError, 'Yetki'):
            epdk.unwrap(b'<Envelope><faultstring>Yetki yok</faultstring></Envelope>')
        with self.assertRaises(ValueError):
            epdk.unwrap(b'<Envelope><return/></Envelope>')

    def test_charging_keeps_range_bounds_separate(self):
        soup = Soup('<main>DC cihazlar için 1 kWh ücreti 12,00 TL - 14,98 TL AC cihazlar için 1 kWh ücreti 9,95 TL</main>', 'html.parser')
        rows = charging.parse_trugo(soup)
        self.assertEqual([r['price'] for r in rows], ['9.95', '12.00', '14.98'])
        self.assertIn('alt sınırı', rows[1]['product_name'])
        self.assertIn('üst sınırı', rows[2]['product_name'])

    def test_eshot_section_does_not_leak_into_next_tariff(self):
        soup = Soup('''<table>
        <tr><td>( A ) FİYAT TARİFESİ (Otobüs/Metro/Tramvay)</td><td>Tam (TL)</td><td>Genç (TL)</td><td>Öğretmen (TL)</td><td>60 Yaş (TL)</td></tr>
        <tr><td>İzmirim Kart Binişi</td><td>35,00</td><td>17,50</td><td>23,50</td><td>29,00</td></tr>
        <tr><td>( I ) FİYAT TARİFESİ ( Banliyö )</td></tr>
        <tr><td></td><td>Tam (TL)</td><td>Genç (TL)</td><td>Öğretmen (TL)</td><td>60 Yaş (TL)</td></tr>
        <tr><td>İlk Biniş Ücreti</td><td>99,00</td><td>99,00</td><td>99,00</td><td>99,00</td></tr></table>''', 'html.parser')
        rows = municipal.parse_eshot(soup)
        self.assertEqual(len(rows), 12)
        self.assertFalse(any(r['price'] == '99.00' for r in rows))

    def test_kgm_skips_distances_diagonal_and_free_crossings(self):
        table = [['İSTASYON', 'SINIF', 'A', 'B'],
                 ['A', '', '10,000 km', '']]
        for cls in '123456':
            table.append(['A' if cls == '3' else '', cls, '999,00', '0,00' if cls == '6' else '20,00'])
        rows = kgm.matrix_table(table, 'Test Otoyolu')
        self.assertEqual(len(rows), 5)
        self.assertTrue(all('çıkış: B' in r['product_name'] for r in rows))
        self.assertTrue(all(r['price'] == '20.00' for r in rows))
        self.assertTrue(all(r['sub_category_number'] == 724201 for r in rows))
        with self.assertRaises(ValueError):
            kgm.matrix_table(table[:-1], 'Test Otoyolu')

    def test_school_keeps_monthly_and_yearly_units(self):
        rows = tuhim.parse_school([('', [[['Mesafe', 'Aylık Ücret (TL)', 'Yıllık Ücret (TL)'], ['0-1 km', '4.456,00', '39.970,00']]])])
        self.assertEqual(len(rows), 2)
        self.assertEqual([r['price'] for r in rows], ['4456.00', '39970.00'])
        self.assertEqual(rows[0]['sub_category_number'], 732301)

    def test_csv_schema_and_existing_day_are_preserved(self):
        day = date(2026, 10, 22)
        rows = [common.row('Örnek | TL/litre', '75,12', 'gasoline')]
        with tempfile.TemporaryDirectory() as directory, patch('common.today', return_value=day):
            path, created = common.save(rows, 'Test', directory, day)
            self.assertTrue(created)
            self.assertFalse(common.save(rows, 'Test', directory, day)[1])
            with path.open(encoding='utf-8-sig', newline='') as stream:
                reader = csv.DictReader(stream)
                self.assertEqual(tuple(reader.fieldnames), common.FIELDS)
                self.assertEqual(len(list(reader)), 1)
            with self.assertRaises(FileExistsError):
                common.save([common.row('Örnek | TL/litre', '80,00', 'gasoline')], 'Test', directory, day)
            self.assertEqual([p.suffix for p in Path(directory).rglob('*') if p.is_file()], ['.csv'])


if __name__ == '__main__':
    unittest.main()
