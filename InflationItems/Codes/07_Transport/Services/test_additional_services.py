"""Offline semantic regression tests; no network calls or generated research data."""
from copy import deepcopy
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
import sys
import json
import tempfile
import unittest
from unittest.mock import Mock, patch

from additional_services_scraper import TSI, parse_available_metro_seats, parse_metro_trips
import additional_services_scraper as services
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "PublicTransportation" / "Flights"))
from flight_quotes import parse_quotes, write_observations


class LiveQuoteValidationTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime.now(TSI)
        self.day = self.now.date() + timedelta(days=1)
        self.config = {"origin_airports": ["IST", "SAW"]}
        self.route = {"destination_airports": ["ESB"]}
        self.quote = {
            "id": "TEST1", "segments": [{"origin": "SAW", "destination": "ESB", "cabin_class": "economy", "class": "N", "marketing_airline": "XX", "flight_number": "XX1", "departure_datetime": {"date": self.day.strftime("%d.%m.%Y"), "time": "12:00"}, "arrival_datetime": {"date": self.day.strftime("%d.%m.%Y"), "time": "13:00"}, "available_seats": 0}],
            "infos": {"cabin_class": "economy", "is_cache": False, "is_extended_search_required": False},
            "price": {"currency": "TRY", "total": 1234.56},
            "baggages": {"items": [{"display_text": "15 kg bagaj", "pax_type": "adult", "is_show": True}]},
        }
        self.payload = {"created_at": self.now.isoformat(), "currency": "TRY", "extra": {"is_cache_result": False, "is_alternative_results": False, "direct_flight_count": 1}, "airlines": {"XX": {"name": "Test Airline"}}, "flights": {"departure": [self.quote], "return": []}}
        self.html = '<div data-testid="flight-card-departure-TEST1"><button data-testid="flight-select-button-departure-TEST1"></button><div data-testid="flight-price-departure-main-price-TEST1" data-currency="TRY" data-price="1234.56"></div></div>'

    def parse(self, payload=None, html=None):
        return parse_quotes(payload or self.payload, html or self.html, self.day, self.route, self.config, self.now)

    def test_price_uses_exact_total_not_rounded_display(self):
        rows, evidence = self.parse()
        self.assertEqual(rows[0][1], Decimal("1234.56"))
        self.assertTrue(evidence["quotes"][0]["enabled_select_button"])

    def test_wrong_journey_date_rejected(self):
        self.quote["segments"][0]["departure_datetime"]["date"] = self.now.strftime("%d.%m.%Y")
        with self.assertRaisesRegex(ValueError, "date differs"):
            self.parse()

    def test_cached_whole_search_rejected(self):
        self.payload["extra"]["is_cache_result"] = True
        with self.assertRaisesRegex(ValueError, "cached"):
            self.parse()

    def test_stale_search_rejected(self):
        self.payload["created_at"] = (self.now - timedelta(hours=1)).isoformat()
        with self.assertRaisesRegex(ValueError, "observation window"):
            self.parse()

    def test_cached_individual_fares_excluded(self):
        other = deepcopy(self.quote)
        other["id"] = "CACHED"
        other["infos"]["is_cache"] = True
        self.payload["flights"]["departure"].append(other)
        self.payload["extra"]["direct_flight_count"] = 2
        rows, evidence = self.parse()
        self.assertEqual(len(rows), 1)
        self.assertEqual(evidence["excluded_direct_quotes"][0]["id"], "CACHED")

    def test_unselectable_fare_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot be selected"):
            self.parse(html=self.html.replace("<button ", "<button disabled "))

    def test_price_mismatch_rejected(self):
        with self.assertRaisesRegex(ValueError, "prices disagree"):
            self.parse(html=self.html.replace('data-price="1234.56"', 'data-price="1234.57"'))

    def test_different_same_day_output_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "quotes.csv"
            rows = [("test", Decimal("10"))]
            write_observations(target, rows, "0733101", self.now)
            original = target.read_bytes()
            write_observations(target, rows, "0733101", self.now)
            with self.assertRaises(FileExistsError):
                write_observations(target, [("test", Decimal("11"))], "0733101", self.now)
            self.assertEqual(target.read_bytes(), original)

    def test_metro_available_seat_prices_only(self):
        html = '<div>Koltuğunuzu Seçin</div><div class="seatSoldBay"></div><div class="seatNormal" onclick="selectSeat(1,1,false,1234.5)"></div>'
        self.assertEqual(parse_available_metro_seats(html), [Decimal("1234.5")])

    def test_metro_rejects_wrong_confirmed_date(self):
        with self.assertRaisesRegex(ValueError, "requested journey date"):
            parse_metro_trips('<input id="hdnDateConfirm" value="01.01.2000">', "02.01.2000", "BAYRAMPASA", "ANKARA")

    def test_metro_collects_multiple_departures_and_reports_budget_cap(self):
        config = {'journey_offset_days': 1, 'adult_count': 1, 'metro_bus': {
            'departure': 'BAYRAMPASA', 'departure_label': 'İstanbul Bayrampaşa',
            'destinations': [{'code': 'ANKARA', 'label': 'Ankara'}],
            'earliest_departure': '00:00', 'latest_departure': '24:00', 'max_seat_maps_per_route': 2}}
        trips = [{'STOPHOUR': hour, 'SEFERNO': str(i), 'BUSTYPE': '2+1', 'SATILABLE': '22'}
                 for i, hour in enumerate(['08:00', '13:00', '17:00'])]
        response = Mock(content=b'fixture', text='fixture')
        session = Mock()
        session.get.return_value = response
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            (path / 'config.json').write_text(json.dumps(config), 'utf8')
            with patch.object(services.requests, 'Session', return_value=session), \
                 patch.object(services, 'parse_metro_trips', return_value=trips), \
                 patch.object(services, 'parse_available_metro_seats', return_value=[Decimal('50'), Decimal('70')]), \
                 patch.object(services.time, 'sleep'):
                rows, detail = services.fetch_metro(path, self.now, path / 'config.json')
            self.assertEqual(len(rows), 2)  # no early break after the first fare
            self.assertEqual({price for _, price in rows}, {Decimal('50')})
            self.assertNotEqual(rows[0][0], rows[1][0])
            self.assertTrue(detail['partial'])
            self.assertEqual(detail['route_coverage'][0]['candidate_departures'], 3)
            self.assertEqual(detail['route_coverage'][0]['seat_maps_checked'], 2)


if __name__ == "__main__":
    unittest.main()
