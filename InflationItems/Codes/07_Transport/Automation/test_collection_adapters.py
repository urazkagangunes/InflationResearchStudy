"""Offline checks at the boundary between the scheduler and source collectors."""
import csv
from datetime import datetime
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

import collect_one

CODE_ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(CODE_ROOT), str(CODE_ROOT/'07_Transport/VehiclePrices')]


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.cwd = Path.cwd()
        self.temp = tempfile.TemporaryDirectory()
        self.run = Path(self.temp.name)/'run'

    def tearDown(self):
        os.chdir(self.cwd)
        self.temp.cleanup()

    def test_marketplace_preserves_prices_and_does_not_guess_atv_leaf(self):
        class FakeAkakce:
            data_current = [
                {'Category':'Motosiklet','Title':'Example 125 cc ATV','Price':'74.990,00 TL +5 FİYAT'},
                {'Category':'Motosiklet','Title':'Example 125 cc Motosiklet','Price':'69.000,00 TL TEK FİYAT'},
                {'Category':'Bisiklet','Title':'Example Bisiklet','Price':'8.499,90 TL +2 FİYAT'},
            ]
            def run(self, max_pages):
                assert max_pages == 1
            def export_raw_csv(self, filename):
                pass
        argv=['collect_one.py','--kind','marketplace','--source','Akakce','--run-dir',str(self.run)]
        with patch.object(sys,'argv',argv), patch.object(collect_one,'load_file',return_value=SimpleNamespace(AkakceScraper=FakeAkakce)):
            self.assertEqual(collect_one.main(),0)
        day=datetime.now(ZoneInfo('Europe/Istanbul')).date().isoformat()
        target=self.run/'repository/InflationItems/Datas/07_Transport/VehiclePrices/Akakce'/f'akakce_guncel_{day}.csv'
        with target.open(encoding='utf-8-sig',newline='') as stream:
            rows=list(csv.DictReader(stream))
        self.assertEqual([r['sub_category_number'] for r in rows],['0','0712001','0713001'])
        self.assertEqual([r['price'] for r in rows],['74990.00','69000.00','8499.90'])
        self.assertEqual([r['product_name'] for r in rows],[r['Title'] for r in FakeAkakce.data_current])

    def test_ferry_receives_its_own_cli_arguments(self):
        argv=['collect_one.py','--kind','public','--source','Ferry','--run-dir',str(self.run)]
        called=[]
        fake=SimpleNamespace(main=lambda args: called.append(args) or 0)
        with patch.object(sys,'argv',argv), patch.object(collect_one,'load_file',return_value=fake):
            self.assertEqual(collect_one.main(),0)
        self.assertEqual(called,[[
            '--output-dir',str(self.run/'repository/InflationItems/Datas/07_Transport/PublicTransportation/Ferry'),
            '--evidence-dir',str(self.run/'raw/Ferry'),
        ]])


if __name__=='__main__':
    unittest.main()
