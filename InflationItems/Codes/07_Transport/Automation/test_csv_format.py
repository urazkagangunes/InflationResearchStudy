import csv
from datetime import date
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parent/'VehiclePrices')]
from repair_csv_format import FIELDS,amount,convert,migrate,target_path
from akakce_output import akakce_price,canonical_rows,publish


def encoded(rows):
    s=io.StringIO(newline='');csv.writer(s).writerows(rows);return s.getvalue().encode('utf8')


class CsvFormatTests(unittest.TestCase):
    def test_akakce_price_suffix_is_not_part_of_amount(self):
        self.assertEqual(akakce_price('138.899,00 TL +6 FİYAT'),'138899.00')
        self.assertEqual(akakce_price('417,32 TL +10 FİYAT'),'417.32')
        self.assertEqual(akakce_price('8.499,90 TL TEK FİYAT'),'8499.90')
        with self.assertRaises(ValueError):akakce_price('100 TL + başka tutar 10')

    def test_raw_akakce_becomes_exact_four_columns(self):
        body=encoded([['Date_Scraped','Source','Category','product_name','price','URL','category_number','sub_category_number'],['2026-08-11','akakce.com','Motosiklet','Arora 125','138.899,00 TL +6 FİYAT','url','07','0712001']])
        rows,excluded,_=convert(body,'Akakce','07')
        self.assertEqual(list(rows[0]),FIELDS)
        self.assertEqual(rows[0],dict(zip(FIELDS,['Arora 125','138899.00','07','0712001'])))
        self.assertFalse(excluded)

    def test_direct_publisher_and_adapter_share_rows(self):
        records=[dict(Title='Bike 26 inch',Price='8.499,90 TL +2 FİYAT',Category='Bisiklet',Date_Scraped='2026-12-04')]
        with tempfile.TemporaryDirectory() as tmp:
            path,expected=publish(records,'2026-12-04',Path(tmp)/'akakce_2026-12-04.csv')
            with path.open(encoding='utf-8-sig') as f:
                reader=csv.DictReader(f);actual=list(reader)
            self.assertEqual(reader.fieldnames,FIELDS)
            self.assertEqual(actual,canonical_rows(records,'2026-12-04'))

    def test_akakce_preserves_reviewed_atv_exception(self):
        row=canonical_rows([dict(Title='125 cc ATV',Price='50000 TL',Category='Motosiklet')],'2026-12-04')[0]
        self.assertEqual(row['sub_category_number'],'0')

    def test_missing_or_duplicate_products_not_published(self):
        with self.assertRaises(ValueError):canonical_rows([],'2026-12-04')
        a=dict(Title='Bike',Price='100 TL',Category='Bisiklet')
        with self.assertRaises(ValueError):canonical_rows([a,a],'2026-12-04')

    def test_observation_date_not_relabelled(self):
        with self.assertRaises(ValueError):canonical_rows([dict(Title='Bike',Price='100 TL',Category='Bisiklet',Date_Scraped='2026-12-03')],'2026-12-04')

    def test_numeric_dot_and_turkish_thousands_are_distinct(self):
        self.assertEqual(str(amount('80.0')),'80.0')
        self.assertEqual(str(amount('8.499,90 TL')),'8499.90')
        self.assertEqual(str(amount('77.26252')),'77.26252')
        for bad in ('NaN','1e4','100 / 200','35 TL indirim 5'):
            with self.assertRaises(ValueError):amount(bad)

    def test_ferry_without_header_keeps_first_observation(self):
        rows,excluded,_=convert(encoded([['Yolcu (Tam)','110.0'],['Bisiklet','0'],['Motosiklet','95.0'],['Motosiklet','450.0']]),'Ferry','07')
        self.assertEqual(len(rows),3)
        self.assertEqual(rows[0]['product_name'],'Yolcu (Tam)')
        self.assertEqual([r['price'] for r in rows],['110.0','95.0','450.0'])
        self.assertEqual(len({r['product_name'] for r in rows}),3)
        self.assertEqual(excluded[0]['original'],['Bisiklet','0'])

    def test_two_boat_fares_keep_both_values_and_card_qualifier(self):
        body=encoded([['Merkez Hatlar','İstanbul Kart'],['ADAKARTSIZ/ADAKARTLI','Tam (TL)'],['BOSTANCI - ADALAR','151,23 / 90,70']])
        rows,excluded,_=convert(body,'Boat','07')
        self.assertEqual([r['price'] for r in rows],['151.23','90.70'])
        self.assertEqual([r['product_name'] for r in rows],['BOSTANCI - ADALAR | Adakartsız','BOSTANCI - ADALAR | Adakartlı'])
        self.assertEqual(len(excluded),2)

    def test_boat_missing_qualifiers_are_not_guessed(self):
        rows,_,_=convert(encoded([['BOSTANCI - ADALAR','137,48 / 82,45']]),'Boat','07')
        self.assertIn('kart türü kaydedilmemiş',rows[0]['product_name'])
        self.assertNotIn('Adakartsız',rows[0]['product_name'])

    def test_taxi_missing_tariff_is_not_zero(self):
        rows,excluded,_=convert(encoded([['Güzergah','Ücret'],['A','30 TL'],['A','39 TL'],['D13-D14','TL']]),'Taxi','07')
        self.assertEqual([r['price'] for r in rows],['30.00','39.00'])
        self.assertEqual(len({r['product_name'] for r in rows}),2)
        self.assertEqual(len(excluded),1)

    def test_train_does_not_guess_intercity_leaf(self):
        rows,_,_=convert(encoded([['Departure // Arrival','MinimumPrice (TL)'],['ADAPAZARI // ARİFİYE','80.0']]),'Train','07')
        self.assertEqual(rows[0]['sub_category_number'],'0')

    def test_missing_codes_become_explicit_unknown_without_changing_price(self):
        rows,_,_=convert(encoded([FIELDS,['Vehicle 2026','100.12345','07','']]),'Other','07')
        self.assertEqual(rows[0]['price'],'100.12345')
        self.assertEqual(rows[0]['sub_category_number'],'0')

    def test_unreviewed_extra_columns_rejected(self):
        with self.assertRaises(ValueError):convert(encoded([FIELDS+['package_size'],['Thing','10','07','0','2 kg']]),'Other','07')

    def test_confirmed_legacy_year_and_known_two_digit_year(self):
        p=Path('PublicTransportation/Taxi/Datas/taxi_prices_5-31.csv')
        with self.assertRaises(ValueError):target_path(p,'Taxi',None)
        self.assertEqual(str(target_path(p,'Taxi',2026).name),'taxi_prices_2026-05-31.csv')
        self.assertEqual(target_path(Path('Soups-26-10-16.csv'),'Soups',None).name,'Soups-2026-10-16.csv')

    def test_legacy_archived_duplicates_are_preserved_without_fake_identity(self):
        rows,_,_=convert(encoded([FIELDS,['Soup','50','11',''],['Soup','70','11','']]),'Archive','11')
        self.assertEqual([r['product_name'] for r in rows],['Soup','Soup'])

    def test_daily_export_rejects_bad_price_or_code_format(self):
        from run_daily import validate_csv
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'akakce_2026-12-04.csv'
            for price,leaf,valid in [('1234.56','0713001',True),('1234.56','0',True),('1e3','0713001',False),('1234,56 TL','0713001',False),('1234.56','',False)]:
                p.write_bytes(encoded([FIELDS,['Bike',price,'7',leaf]]))
                result=validate_csv(p,'2026-12-04',{'0713001'})
                self.assertEqual(not result['errors'],valid,(price,leaf,result))

    def test_migration_backup_quarantine_and_idempotence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);repo=root/'repo';p=repo/'InflationItems/Datas/07_Transport/PublicTransportation/Taxi/Datas/taxi_prices_5-31.csv'
            p.parent.mkdir(parents=True);p.write_bytes(encoded([['Güzergah','Ücret'],['A','30 TL'],['D13-D14','TL']]))
            original=p.read_bytes()
            result=migrate(repo,root/'report.json',root/'backup.zip',2026,True)
            self.assertFalse(p.exists())
            new=p.parent.parent/'taxi_prices_2026-05-31.csv';self.assertTrue(new.exists())
            self.assertEqual(result['exclusions'],1)
            self.assertEqual(migrate(repo,root/'second.json',None,2026)['changed_files'],0)
            import zipfile
            with zipfile.ZipFile(root/'backup.zip') as z:self.assertEqual(z.read(p.relative_to(repo).as_posix()),original)


if __name__=='__main__':unittest.main()
