import contextlib
import csv
from datetime import date, datetime
from decimal import Decimal
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trainScrape as train

STATIONS = [dict(id=98, name="ANKARA GAR", pairs=[93, 93, 98, 999]),
            dict(id=93, name="ESKİŞEHİR", pairs=[98])]
ROUTE = train.build_routes(STATIONS)[0]
TRAVEL_DATE = date(2026, 11, 10)
# Synthetic result markup exercises the previously observed TCDD card structure.
# It is not a live fare capture and must never be published as collected data.
CARD = '''<div class="card"><div class="card-header">
 <div class="textStationName"><span class="left">ANKARA GAR</span>
 <span class="right">ESKİŞEHİR</span></div>
 <div class="textDateArea"><span class="textRecipe">10.11.2026</span></div>
 <span class="price">1.250,50 TL</span></div></div>'''
HTML = '<div id="accordionSefer">' + CARD + '</div>'


class TrainTests(unittest.TestCase):
    def test_turkish_prices_and_invalid_values(self):
        for value, expected in [("₺1.250,50", "1250.50"), ("450 TL", "450.00"),
                                ("1.000", "1000.00"), ("450,5 ₺", "450.50")]:
            self.assertEqual(train.parse_price(value), Decimal(expected))
        for invalid in ("", "0 TL", "-10 TL", "NaN", "450.00", "450 / 900 TL", "Tükendi"):
            with self.assertRaises(ValueError, msg=invalid):
                train.parse_price(invalid)

    def test_fares_require_matching_route_and_date(self):
        self.assertEqual(train.parse_results(HTML, ROUTE, TRAVEL_DATE), [Decimal("1250.50")])
        for invalid in (HTML.replace("10.11.2026", "09.11.2026"),
                        HTML.replace("ESKİŞEHİR", "KONYA"),
                        HTML.replace('class="textDateArea"', 'class="changed"'),
                        HTML.replace("1.250,50 TL", "0 TL")):
            with self.assertRaises(ValueError):
                train.parse_results(invalid, ROUTE, TRAVEL_DATE)
        self.assertEqual(train.parse_results(HTML.replace('class="price"', 'class="sold-out"'),
                                             ROUTE, TRAVEL_DATE), [])

    def test_unique_valid_pairs_and_explicit_routes(self):
        routes = train.build_routes(STATIONS)
        self.assertEqual(len(routes), 2)
        self.assertEqual(train.build_routes(STATIONS, limit=1), routes[:1])
        self.assertEqual(train.build_routes(STATIONS, ["ESKİŞEHİR|ANKARA GAR"]), routes[1:])
        with self.assertRaises(ValueError):
            train.build_routes(STATIONS, ["ANKARA|KONYA"])

    def test_daily_csv_schema_and_no_overwrite(self):
        row = dict(product_name="Train ticket: Ankara -> Eskişehir", price="450.00",
                   category_number="7", sub_category_number="0731102")
        with tempfile.TemporaryDirectory() as directory:
            path = train.save_results([row], directory, date(2026, 11, 9))
            original = path.read_bytes()
            self.assertEqual(path.name, "tcdd_trains_2026-11-09.csv")
            with path.open(encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle)
                self.assertEqual(reader.fieldnames, train.OUTPUT_COLUMNS)
                self.assertEqual(list(reader), [row])
            self.assertEqual(train.save_results([row], directory, date(2026, 11, 9)), path)
            with self.assertRaises(FileExistsError):
                train.save_results([dict(row, price="451.00")], directory, date(2026, 11, 9))
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(list(Path(directory).glob("*.tmp")), [])
            self.assertIsNone(train.save_results([], directory, date(2026, 11, 8)))
            self.assertFalse((Path(directory) / "tcdd_trains_2026-11-08.csv").exists())

    def run_mocked_collection(self, directory, side_effect, close_error=None):
        class FixedDateTime(datetime):
            @classmethod
            def now(cls, tz=None):
                # It is still Nov 8 in UTC; the collection date must be Nov 9 in Turkey.
                return cls.fromisoformat("2026-11-08T21:05:00+00:00").astimezone(tz)
        playwright = MagicMock()
        playwright.__enter__.return_value.chromium.launch.return_value.close.side_effect = close_error
        with (patch.object(train, "datetime", FixedDateTime),
              patch.object(train, "fetch_stations", return_value=STATIONS),
              patch("playwright.sync_api.sync_playwright", return_value=playwright),
              patch.object(train, "search_route", side_effect=side_effect),
              contextlib.redirect_stdout(io.StringIO())):
            code = train.main(["--source", "tcdd", "--output-dir", str(Path(directory) / "csv"),
                               "--diagnostics-dir", directory])
        report = json.loads((Path(directory) / "train_status.json").read_text(encoding="utf-8"))
        return code, report

    def test_blocked_run_returns_two_without_creating_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            code, report = self.run_mocked_collection(directory, train.CollectionBlocked("Verification required"))
            self.assertEqual((code, report["status"], report["rows"]), (2, "blocked", 0))
            self.assertEqual(report["collection_date"], "2026-11-09")
            self.assertEqual(report["travel_date"], "2026-11-10")
            self.assertEqual(list(Path(directory).rglob("*.csv")), [])

    def test_partial_run_keeps_only_observed_fares_and_signals_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            code, report = self.run_mocked_collection(directory,
                [[Decimal("500"), Decimal("450")], TimeoutError("No results")])
            self.assertEqual((code, report["status"], report["rows"]), (1, "partial", 1))
            self.assertEqual(report["routes"][0]["minimum_base_fare"], "450.00")
            self.assertTrue(Path(report["output"]).is_file())

    def test_success_and_empty_are_distinct(self):
        for fares, expected in [([Decimal("450")], (0, "success", 2)), ([], (1, "empty", 0))]:
            with tempfile.TemporaryDirectory() as directory:
                code, report = self.run_mocked_collection(directory, [fares, fares])
                self.assertEqual((code, report["status"], report["rows"]), expected)

    def test_browser_failure_never_reports_success(self):
        with tempfile.TemporaryDirectory() as directory:
            code, report = self.run_mocked_collection(directory,
                [[Decimal("450")], [Decimal("450")]], RuntimeError("Browser closed unexpectedly"))
            self.assertEqual((code, report["status"]), (1, "partial"))

    def test_default_output_path(self):
        self.assertEqual(train.OUTPUT_DIR.parts[-4:],
                         ("Datas", "07_Transport", "PublicTransportation", "Train"))


if __name__ == "__main__":
    unittest.main()
