"""Regression tests for false joins, median weights, and rolling sampling dates."""
import csv
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
import sys
import tempfile
import unittest

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parent/'VehiclePrices'),str(HERE.parents[1]/'11_Restaurants')]
from arabam_identity import aggregate, identity, kilometres, parse_page
from repair_product_names import stable_name, migrate
from scraper_common.enuygun import HotelOffer


def car(ident='1', **changes):
    r=dict(Date_Scraped='2026-12-03', Model='Ford Focus 1.5 TDCi Titanium', Year='2020',
           KM='105.000 KM', Fuel='Dizel', Transmission='Otomatik', Engine='1499 CC',
           Power='120 HP', Drive='Önden Çekiş', Price='1000000',
           Title='HATASIZ BOYASIZ', URL='https://www.arabam.com/ilan/car/'+ident)
    return dict(r,**changes)


class IdentityTests(unittest.TestCase):
    def test_advertising_and_exact_km_do_not_change_cohort(self):
        self.assertEqual(identity(car()), identity(car('2',Title='ACİL',KM='149.999 KM')))

    def test_quality_dimensions_stay_separate(self):
        for field,value in [('Model','Ford Focus 1.5 TDCi Trend'),('Year','2021'),('Fuel','Benzin'),
                            ('Transmission','Düz'),('Engine','1598 CC'),('Power','90 HP'),
                            ('Drive','Dört Çeker'),('KM','150.000 KM')]:
            self.assertNotEqual(identity(car()),identity(car(**{field:value})))

    def test_half_open_mileage_bands(self):
        self.assertIn('0-49999 km',identity(car(KM='49.999 KM')))
        self.assertIn('50000-99999 km',identity(car(KM='50.000 KM')))
        with self.assertRaises(ValueError):kilometres('1.2 KM')

    def test_daily_median_not_mean_and_duplicate_ads_not_weighted_twice(self):
        a,b,c=car('1',Price='10'),car('2',Price='20'),car('3',Price='900')
        rows,audit=aggregate([a,b,c,c])
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['price'],'20.00')
        self.assertEqual(audit[0]['observations'],3)

    def test_even_median(self):
        self.assertEqual(aggregate([car(Price='10'),car('2',Price='15')])[0][0]['price'],'12.50')

    def test_conflicting_duplicate_rejected(self):
        with self.assertRaises(ValueError):aggregate([car(),car(Price='42')])

    def test_mixed_days_rejected(self):
        with self.assertRaises(ValueError):aggregate([car(),car('2',Date_Scraped='2026-12-04')])

    def test_unknown_features_are_not_merged_or_inferred_from_title(self):
        rows,_=aggregate([car('1',Fuel='',Title='DIZEL'),car('2',Fuel='',Title='DIZEL')])
        self.assertEqual(len(rows),2)
        self.assertTrue(all('yakıt bilinmiyor' in r['product_name'] for r in rows))

    def test_current_price_not_crossed_out_price(self):
        html='<table><tr class="listing-list-item"><td><a href="/ilan/car/1"></a></td><td>Ford Focus</td><td>AD TITLE</td><td>2020</td><td>100.000 KM</td><td>White</td><td><del>2.000 TL</del><span class="listing-price">1.250,50 TL</span></td><td>Today</td></tr></table>'
        record=parse_page(html,'2026-12-03')[0]
        self.assertEqual(record['Price'],'1250.50')
        self.assertEqual(record['Model'],'Ford Focus')

    def test_hotel_preserves_lead_time_and_room_terms(self):
        offer=HotelOffer('1','Hotel','Ankara','hotel','Double','Breakfast',True,Decimal('10'),date(2027,1,2),1,2)
        label=offer.label(observation_date=date(2026,12,3))
        old='Hotel | Ankara | Double | Breakfast, refundable | check-in 2027-01-02, 1 night, 2 adults | enuygun.com/otel/detay/hotel/'
        self.assertEqual(stable_name(old,'Hotels',date(2026,12,3)),label)
        self.assertIn('check-in +30 days',label)

    def test_rolling_dates_do_not_strip_other_numbers(self):
        day=date(2026,12,3)
        for source,name,expected in [
            ('EnuygunDomestic','Flight XX123; hareket 2026-12-04 12:30; 15 kg','Flight XX123; hareket +1 gün 12:30; 15 kg'),
            ('MetroTurizm','hareket 2026-12-04 12:30; sefer 123','hareket +1 gün 12:30; sefer 123'),
            ('EnuygunWindyCar','2026-12-04 10:00 - 2026-12-05 10:00; 1 gün; 500 km','+1 gün 10:00 - +2 gün 10:00; 1 gün; 500 km'),
            ('EPDKLPG','EPDK | il kodu 34 | X | Otogaz | TL/litre | sorgu tarihi: 2026-12-03','EPDK | il kodu 34 | X | Otogaz | TL/litre'),
            ('Dormitories','Uni | Dorm | 2 kişilik | 50.000 TL per semester ÷ 4.5 months, per person | 2026-2027 | ref','Uni | Dorm | 2 kişilik | per semester ÷ 4.5 months, per person | current academic year | ref')]:
            with self.subTest(source=source):
                self.assertEqual(stable_name(name,source,day),expected)
                self.assertEqual(stable_name(expected,source,day),expected)

    def test_migration_retains_prices_codes_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);path=root/'InflationItems/Datas/07_Transport/FuelAndTariffs/EPDKLPG/epdk_2026-12-03.csv'
            path.parent.mkdir(parents=True)
            path.write_text('product_name,price,category_number,sub_category_number\nEPDK | X | sorgu tarihi: 2026-12-03,29.65,07,0722301\n','utf8')
            report=migrate(root,{},root/'report.json',True)
            self.assertEqual(report['totals']['changed_files'],1)
            with path.open(encoding='utf-8-sig') as handle:
                row=list(csv.DictReader(handle))[0]
            self.assertEqual([row[k] for k in ('price','category_number','sub_category_number')],['29.65','07','0722301'])
            self.assertFalse(migrate(root,{},root/'second.json')['files'])


if __name__=='__main__':unittest.main()
