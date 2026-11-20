"""Offline safety regressions using small synthetic provider-shaped fixtures.

Fixture prices are invented test values, never collection output. Run:
python -B -m unittest discover -s tests -v
"""
import copy
import csv
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import row, write_csv
from sources import petrol_ofisi, isik_driving, tuv_turk, yurtici_cargo

DAY = date(2026, 11, 20)


class FixtureClient:
    def __init__(self, responses):
        self.responses = responses

    def fetch(self, url, *, name, **kwargs):
        content = self.responses[name]
        return content.encode("utf-8") if isinstance(content, str) else content


def fuel_fixture():
    header = "<thead><tr><th>Şehir</th><th>V/Max Diesel</th><th>V/Max Kurşunsuz 95</th></tr></thead>"
    price = '<td><span class="with-tax">12.00</span><span class="without-tax">10.00</span>TL/LT</td>'
    body = "".join(f"<tr><td>City {n}</td>{price}{price}</tr>" for n in range(70))
    return {"homepage.html": "20.11.2026 akaryakıt litre fiyatlarını",
            "prices.html": f'<table class="table-prices">{header}<tbody>{body}</tbody></table>'}


def driving_fixture():
    names = ["A1 Sınıfı", "A2 Sınıfı", "A Sınıfı", "B Sınıfı", "B Otomatik Sınıfı", "B Engelli Sınıfı"]
    rows = "".join(f"<tr><td></td><td>{name}</td><td>1.250,50 ₺</td></tr>" for name in names)
    # A commercial class upgrade must not become an initial consumer course.
    rows += "<tr><td>B Sınıfı</td><td>C Sınıfı</td><td>2.000,00 ₺</td></tr>"
    return {"course-prices.html": "2026 yılı KDV dahil güncel Kurs Ücretleridir"
            + f"<table><caption>2026 MOTORLU TAŞIT</caption><tbody>{rows}</tbody></table>"}


def inspection_fixture():
    titles = {"key": "titles", "childs": [{"componentDetails": [{"key": "title", "text": name}]}
                                         for name in [None, "Heavy", "Car", "Motorcycle"]]}
    contents = {"key": "contents", "childs": [{"componentDetails": [{"key": "Column", "text": cell}
                                                                 for cell in values]}
                for values in [["Araç Muayenesi", "120,00 TL", "90,00 TL", "60,00 TL"],
                               ["Egzoz Gazı Emisyon Ölçümü", "12,00 TL", "12,00 TL", "-"],
                               ["Yola Elverişlilik Muayenesi*", "50,00 TL", "25,00 TL", "-"]]]}
    panel = {"key": "inspection", "componentDetails": [{"key": "title", "text": "2026 Araç Muayene Fiyatları"}],
             "notice": "fiyatlara KDV dahildir", "childs": [{"key": "table", "childs": [titles, contents]}]}
    payload = "25:" + json.dumps(["$", None, {"array": [panel]}], ensure_ascii=False) + "\n"
    return {"inspection-prices.html": "<script>self.__next_f.push(" + json.dumps([1, payload], ensure_ascii=False) + ")</script>"}


def cargo_fixture():
    offer = {"IsValid": True, "ProductName": "STANDART", "ProductPrice": 10,
             "ProductVat": 2, "TotalPrice": 15, "TaxRate": 0.2,
             "ProductCampaignPrice": 1, "TotalCampaignPrice": 1,
             "ComplementaryProducts": [
                 {"Name": "ADRES ALIM", "IsSelected": True, "Price": 2, "Vat": 0.4},
                 {"Name": "ADRES TESLİM", "IsSelected": True, "Price": 3, "Vat": 0.6},
                 {"Name": "EXTRA", "IsSelected": False, "Price": 100, "Vat": 20}]}
    fixtures = {"calculator.html": "KDV ve posta hizmet bedeli (%2,35) dahildir"}
    for index, (city, county) in enumerate([("ankara", "çankaya"), ("istanbul", "kadıköy"), ("izmir", "konak")]):
        fixtures[f"district-{index}.json"] = json.dumps([{"CityName": city, "CountyName": county,
                                                        "CityId": index + 1, "CountyId": index + 10}])
    for origin, destination in [(0, 1), (1, 2), (2, 0)]:
        for weight in (1, 5):
            fixtures[f"quote-{origin}-{destination}-{weight}kg.json"] = json.dumps([offer])
    return fixtures


class TariffTests(unittest.TestCase):
    def test_fuel_selects_gross_and_correct_codes(self):
        rows, details = petrol_ofisi(FixtureClient(fuel_fixture()), DAY)
        self.assertEqual(len(rows), 140)
        self.assertEqual({x["price"] for x in rows}, {"12.00"})
        self.assertEqual({x["sub_category_number"] for x in rows}, {"0722101", "0722201"})
        self.assertEqual(details["published_price_date"], str(DAY))

    def test_stale_fuel_date_rejected(self):
        fixture = fuel_fixture()
        fixture["homepage.html"] = fixture["homepage.html"].replace("20.11", "19.11")
        with self.assertRaises(ValueError):
            petrol_ofisi(FixtureClient(fixture), DAY)

    def test_fuel_vat_mismatch_rejected(self):
        fixture = fuel_fixture()
        fixture["prices.html"] = fixture["prices.html"].replace('with-tax">12.00', 'with-tax">13.00', 1)
        with self.assertRaises(ValueError):
            petrol_ofisi(FixtureClient(fixture), DAY)

    def test_missing_fuel_column_rejected(self):
        fixture = fuel_fixture()
        fixture["prices.html"] = fixture["prices.html"].replace("V/Max Diesel", "Other product")
        with self.assertRaises(ValueError):
            petrol_ofisi(FixtureClient(fixture), DAY)

    def test_driving_initial_courses_only(self):
        rows, _ = isik_driving(FixtureClient(driving_fixture()), DAY)
        self.assertEqual(len(rows), 6)
        self.assertEqual({x["price"] for x in rows}, {"1250.50"})
        self.assertEqual({x["sub_category_number"] for x in rows}, {"0724302"})

    def test_expired_driving_tariff_rejected(self):
        fixture = driving_fixture()
        fixture["course-prices.html"] = fixture["course-prices.html"].replace("2026", "2025")
        with self.assertRaises(ValueError):
            isik_driving(FixtureClient(fixture), DAY)

    def test_inspection_service_scope_and_column_association(self):
        rows, _ = tuv_turk(FixtureClient(inspection_fixture()), DAY)
        self.assertEqual(len(rows), 5)
        car = [r for r in rows if "| Araç Muayenesi | Car |" in r["product_name"]]
        self.assertEqual(car[0]["price"], "90.00")
        self.assertTrue(all(r["sub_category_number"] == "0724304" for r in rows))

    def test_expired_inspection_tariff_rejected(self):
        fixture = inspection_fixture()
        fixture["inspection-prices.html"] = fixture["inspection-prices.html"].replace("2026", "2025")
        with self.assertRaises(ValueError):
            tuv_turk(FixtureClient(fixture), DAY)

    def test_missing_inspection_data_rejected(self):
        with self.assertRaises(ValueError):
            tuv_turk(FixtureClient({"inspection-prices.html": "<html>Unavailable</html>"}), DAY)

    def test_cargo_total_uses_selected_services_vat_not_campaign(self):
        rows, _ = yurtici_cargo(FixtureClient(cargo_fixture()), DAY)
        self.assertEqual(len(rows), 6)
        self.assertEqual({r["price"] for r in rows}, {"18.00"})
        self.assertTrue(all(r["sub_category_number"] == "0741201" for r in rows))

    def check_bad_cargo(self, mutate):
        fixture = cargo_fixture()
        quote = json.loads(fixture["quote-0-1-1kg.json"])
        mutate(quote[0])
        fixture["quote-0-1-1kg.json"] = json.dumps(quote)
        with self.assertRaises(ValueError):
            yurtici_cargo(FixtureClient(fixture), DAY)

    def test_invalid_cargo_offer_rejected(self):
        self.check_bad_cargo(lambda offer: offer.update(IsValid=False))

    def test_cargo_subtotal_mismatch_rejected(self):
        self.check_bad_cargo(lambda offer: offer.update(TotalPrice=1))

    def test_cargo_changed_default_services_rejected(self):
        self.check_bad_cargo(lambda offer: offer["ComplementaryProducts"][0].update(IsSelected=False))

    def test_different_same_day_observation_not_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            original = row("product", Decimal("1.00"), "0722101")
            write_csv(path, [original])
            before = path.read_bytes()
            write_csv(path, [original])
            with self.assertRaises(FileExistsError):
                write_csv(path, [dict(original, price="2.00")])
            self.assertEqual(path.read_bytes(), before)

    def test_duplicate_identity_never_written(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            product = row("product", Decimal("1.00"), "0722101")
            with self.assertRaises(ValueError):
                write_csv(path, [product, product])
            self.assertFalse(path.exists())

    def test_nonpositive_price_never_written(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            with self.assertRaises(ValueError):
                write_csv(path, [row("product", Decimal("0"), "0722101")])
            self.assertFalse(path.exists())

    def test_csv_preserves_quoted_name_and_code_leading_zero(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            product = row("İsim, ölçü", Decimal("1.005"), "0722101")
            write_csv(path, [product])
            with path.open(encoding="utf-8-sig", newline="") as handle:
                observed = list(csv.DictReader(handle))
            self.assertEqual(observed, [product])
            self.assertEqual(observed[0]["price"], "1.01")
            self.assertEqual(observed[0]["sub_category_number"], "0722101")


if __name__ == "__main__":
    unittest.main()
