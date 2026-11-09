from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
import sys
import unittest
from unittest.mock import Mock, patch
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trensaat


def html(origin="Ankara", destination="Eskişehir", price="1.250,50", title_price=None):
    title = f"{origin} – {destination} Tren Saatleri, Bilet {title_price or price} TL"
    return f'''<title>{title} | Tren Rehberi</title><h1 class="entry-title">{title}</h1>
    <div class="entry-content"><p>Ekonomi Sınıfı Tam Bilet Ücreti {price} TL’dir.</p>
    <ul><li>Çocuk Bilet: 625 ₺</li><li>Tam Bilet (Ekonomi): {price} ₺</li></ul></div>'''


def response(content, url, status=200):
    return SimpleNamespace(text=content, content=content.encode('utf-8'), url=url,
                           status_code=status, raise_for_status=Mock())


class TrensaatTests(unittest.TestCase):
    def test_adult_fare_is_separate_from_discounts_and_marked_as_published(self):
        row, evidence = trensaat.parse_page(html(), 'Ankara', 'Eskişehir')
        self.assertEqual(row['price'], '1250.50')
        self.assertIn('Trensaat (yayımlanan fiyat)', row['product_name'])
        self.assertEqual((row['category_number'],row['sub_category_number']),('7','0731102'))
        self.assertIsNone(evidence['source_price_verified_at'])

    def test_conflicting_source_fares_are_rejected(self):
        # Reproduces the observed Ankara-Sivas title/item disagreement.
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            trensaat.parse_page(html('Ankara','Sivas','515','1.000'),'Ankara','Sivas')

    def test_wrong_route_missing_or_duplicate_fare_is_rejected(self):
        invalid_pages = [html('Eskişehir','Ankara'),
                         html().replace('Tam Bilet (Ekonomi)', 'Genç Bilet'),
                         html().replace('</ul>', '<li>Tam Bilet (Ekonomi): 1.250,50 ₺</li></ul>'),
                         html(price='0'),
                         html().replace('Ekonomi Sınıfı Tam Bilet Ücreti','layout changed')]
        for content in invalid_pages:
            with self.assertRaises(ValueError):
                trensaat.parse_page(content,'Ankara','Eskişehir')

    def test_city_selection_is_bounded_and_deduplicated(self):
        self.assertEqual(trensaat.select_pairs(['ANKARA|ESKİŞEHİR','Ankara|Eskişehir'],40),
                         [('ankara','eskisehir')])
        self.assertEqual(len(trensaat.select_pairs(None,40)),14)
        with self.assertRaises(ValueError):
            trensaat.select_pairs(['Ankara|London'],40)

    def collect(self, responses):
        args=SimpleNamespace(route=['Ankara|Eskişehir','Ankara|İstanbul'],max_routes=40,budget_seconds=45)
        tz=ZoneInfo('Europe/Istanbul')
        with patch.object(trensaat.requests,'Session') as session, patch.object(trensaat.time,'sleep'):
            get=session.return_value.__enter__.return_value.get
            get.side_effect=responses
            result=trensaat.collect(args,datetime.now(tz),tz)
            return result,get.call_count

    def test_valid_fares_survive_a_rejected_route_and_report_partial(self):
        (rows,report,code),calls=self.collect([
            response(html(),trensaat.BASE_URL+'ankara-eskisehir-tren-saatleri/'),
            response(html('Ankara','İstanbul','515','990'),trensaat.BASE_URL+'ankara-istanbul-tren-saatleri/')])
        self.assertEqual((len(rows),report['status'],code,calls),(1,'partial',1,2))
        self.assertEqual(report['routes'][1]['status'],'rejected')
        self.assertFalse(report['official_fares_verified'])

    def test_rate_limit_stops_further_requests(self):
        (rows,report,code),calls=self.collect([response('',trensaat.BASE_URL,429)])
        self.assertEqual((rows,report['status'],code,calls),([],'blocked',2,1))

    def test_complete_collection_reports_success(self):
        (rows,report,code),calls=self.collect([
            response(html(),trensaat.BASE_URL+'ankara-eskisehir-tren-saatleri/'),
            response(html('Ankara','İstanbul','990'),trensaat.BASE_URL+'ankara-istanbul-tren-saatleri/')])
        self.assertEqual((len(rows),report['status'],code,calls),(2,'success',0,2))


if __name__=='__main__':
    unittest.main()
