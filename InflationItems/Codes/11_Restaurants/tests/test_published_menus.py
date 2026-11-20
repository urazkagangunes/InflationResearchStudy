"""Protect service-setting classification and fail-closed menu parsing."""
from datetime import date
from decimal import Decimal
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scraper_common.output import Outcome, ResultRow, write_result_csv
from scraper_common.providers import CANTEEN, CANTEEN_CODES, RESTAURANT, Provider, discover
from scraper_common.published_menus import menu_price, parse_akdeniz, parse_bingol_simit, parse_publin_beers
from run_all import _finalise


AKDENIZ = """<h1>Kantin Fiyatları</h1><p>Son güncelleme : 7.09.2026</p>
<table><tr><th>ÜRÜN ADI</th><th>FİYAT</th></tr>
<tr><td>TOST KAŞARLI</td><td>125 TL</td></tr>
<tr><td>ÇAY</td><td>10 TL</td></tr>
<tr><td>TÜRK KAHVESİ</td><td>50 TL</td></tr></table>"""
BINGOL = """<h1>Kampüs Börek ve Pide Fiyat Listesi</h1><table>
<tr><td>Adana Böreği</td><td>130,00</td><td>Çay</td><td>10,00</td></tr>
<tr><td>Poğaça</td><td>25,00</td><td>Simit</td><td>999,00</td></tr>
<tr><td>Simit</td><td>20,00</td><td></td><td></td></tr></table>"""


def beer_item(name="Beer (50 CL)", price="295₺"):
    return (f'<li class="menu-item"><span class="menu-item-name">{name}</span>'
            f'<span class="menu-item-price">{price}</span></li>')


def beer_menu(items):
    return '<section class="menu-section"><h2>Biralar</h2><ul>' + items + '</ul></section>'


class PublishedMenuTests(unittest.TestCase):
    def test_single_turkish_price_only(self):
        self.assertEqual(menu_price("₺1.250,50"), Decimal("1250.50"))
        for value in ("0 TL", "-10 TL", "10 - 20 TL", "100 TL / 200 TL", "100 TL'den", "1.2 TL"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                menu_price(value)

    def test_canteen_service_setting_and_non_target_excluded(self):
        rows, published = parse_akdeniz(AKDENIZ, date(2026, 11, 20))
        self.assertEqual(published, "2026-09-07")
        self.assertEqual([r.sub_category_number for r in rows], ["1112108", "1112120"])
        self.assertEqual([r.price for r in rows], [Decimal("125"), Decimal("10")])

    def test_incomplete_table_and_invalid_date_fail_closed(self):
        for markup in (AKDENIZ.replace("ÇAY", "SU"), AKDENIZ.replace("7.09.2026", "7.09.2027"),
                       AKDENIZ.replace("7.09.2026", "unknown"), AKDENIZ.replace("125 TL", "--")):
            with self.subTest(markup=markup), self.assertRaises(ValueError):
                parse_akdeniz(markup, date(2026, 11, 20))

    def test_simit_uses_food_column_not_adjacent_drink_column(self):
        rows = parse_bingol_simit(BINGOL)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].price, Decimal("20.00"))
        self.assertEqual(rows[0].sub_category_number, "1112113")

    def test_missing_or_combined_simit_is_not_silently_accepted(self):
        with self.assertRaises(ValueError):
            parse_bingol_simit(BINGOL.replace("<td>Simit</td><td>20,00", "<td>Poğaça - Simit</td><td>20,00"))

    def test_beer_scope_excludes_soft_drinks_and_alcohol_free(self):
        markup = beer_menu(beer_item() + beer_item("Alkolsüz bira (33 CL)"))
        markup += '<section class="menu-section"><h2>Soft İçecekler</h2>' + beer_item("Cola (33 CL)") + '</section>'
        rows = parse_publin_beers(markup)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].sub_category_number, "1111156")

    def test_beer_missing_size_or_ambiguous_price_is_rejected(self):
        for markup in (beer_menu(beer_item("Beer")), beer_menu(beer_item(price="295₺ / 400₺")),
                       beer_menu(""), beer_menu(beer_item()).replace("Biralar", "Menü")):
            with self.subTest(markup=markup), self.assertRaises(ValueError):
                parse_publin_beers(markup)

    def test_discovery_and_permissions_keep_canteen_codes_out_of_restaurants(self):
        root = Path(__file__).resolve().parents[1]
        discovered = discover(root)
        self.assertEqual({p.name for p in discovered if p.kind == CANTEEN},
                         {"AkdenizUniversitesi", "BingolUniversitesi"})
        with patch("scraper_common.providers.terminal_codes", return_value={c: c for c in CANTEEN_CODES}):
            self.assertEqual(Provider(CANTEEN, Path("Canteens/test"), root).allowed_codes(), CANTEEN_CODES)
        with patch("scraper_common.providers.restaurant_codes", return_value={"1111156"}), \
                patch("scraper_common.providers.terminal_codes", return_value={c: c for c in CANTEEN_CODES}):
            self.assertEqual(Provider(RESTAURANT, Path("Restaurants/test"), root).allowed_codes(), {"1111156"})

    def test_failed_or_invalid_result_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            provider = Provider(CANTEEN, Path("Canteens/test"), root)
            path = root / "Canteens/test/test_2026-11-20.csv"
            write_result_csv(path, [ResultRow("old", Decimal("10"), "1112120")])
            before = path.read_bytes()
            outcomes = [Outcome.failed("blocked"), Outcome.from_rows([
                ResultRow("invalid", Decimal("-1"), "1112120")], "", "")]
            for outcome in outcomes:
                result = _finalise(provider, outcome, CANTEEN_CODES, root, date(2026, 11, 20))
                self.assertEqual(result.status, "failed")
                self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
