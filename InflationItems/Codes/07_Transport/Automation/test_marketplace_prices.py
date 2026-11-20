"""Regression for offer counts accidentally being parsed as product prices."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'VehiclePrices'))
from collect_one import marketplace_price


class MarketplacePrices(unittest.TestCase):
    def test_offer_count_is_not_price_digits(self):
        self.assertEqual(marketplace_price('74.990,00 TL +5 FİYAT'), '74990.00')
        self.assertEqual(marketplace_price('8.499,90 TL + 12 FIYAT'), '8499.90')
        self.assertEqual(marketplace_price('8.499,90 TL TEK FİYAT'), '8499.90')

    def test_plain_price_still_works(self):
        self.assertEqual(marketplace_price('650.000 TL'), '650000.00')

    def test_unrecognized_suffix_is_not_silently_stripped(self):
        with self.assertRaises(ValueError):
            marketplace_price('74.990 TL başka tutar 5')


if __name__ == '__main__':
    unittest.main()
