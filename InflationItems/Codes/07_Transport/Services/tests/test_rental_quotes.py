"""Offline rental identity, fee and date regressions; synthetic prices only."""
import copy
import json
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rental_quotes import TSI, validate_offer, validate_parameters, product_row, validate_detail


def offer_fixture():
    office = {"referenceId": "535", "address": "Fixed Yenikapi office"}
    return {"provider": "windy-car", "days": 1, "status": "INIT", "orderId": None,
            "vehicle": {"brand": "Hyundai", "name": "i20", "class": "Ekonomik", "fuel": "Benzin", "transmission": "Otomatik"},
            "location": {"slug": "istanbul-yenikapi"}, "dropOffLocation": {"slug": "istanbul-yenikapi"},
            "office": {"pickUp": copy.deepcopy(office), "dropOff": copy.deepcopy(office)},
            "delivery": {"slug": "officeDelivery"}, "dropOffDelivery": {"slug": "officeDelivery"},
            "minDriverAge": 21, "maxDriverAge": None, "minDriverLicenceYear": 1,
            "limitedKm": 200, "campaign": None, "providerDiscount": None, "extraServices": [],
            "price": {"currency": "TRY", "totalPrice": 123.45, "chargePrice": 123.45,
                      "officePrice": 0, "dailyPrice": 123.45, "extraServicesServicePrice": 0,
                      "discountPrice": 0, "discountTotalPrice": None},
            "breakdowns": [{"currency": "TRY", "type": "reservation", "totalPrice": 123.45},
                           {"currency": "TRY", "type": "drop", "totalPrice": 0},
                           {"currency": "TRY", "type": "extraServices", "totalPrice": 0}],
            "provision": {"currency": "TRY", "price": 1000}}


class RentalTests(unittest.TestCase):
    def test_models_are_separate_stable_products_at_same_fixed_conditions(self):
        names = []
        for brand, model in [("Hyundai", "i20"), ("Hyundai", "i10"), ("Renault", "Clio")]:
            offer = offer_fixture()
            offer['vehicle'].update(brand=brand, name=model)
            total = validate_offer(offer)
            names.append(product_row(offer, total)['product_name'])
        self.assertEqual(len(set(names)), 3)
        self.assertTrue(all('+1 gün 10:00 - +2 gün 10:00' in name for name in names))
        self.assertTrue(all('123.45' not in name for name in names))

    def test_detail_rejects_wrong_model_and_mandatory_visible_total_change(self):
        original = offer_fixture()
        original['referenceId'] = 'quote1'
        detail = {'reservation': copy.deepcopy(original), 'searchParameters': {}}
        def markup():
            data = {'props': {'pageProps': {'reservation': detail}}}
            return '<script id="__NEXT_DATA__">' + json.dumps(data) + '</script>Kartınızdan çekilecek tutar' + ''.join(
                f'<span data-testid="{key}">123,45 TL</span>' for key in ['total-price', 'creditCard-price', 'daily-price', 'days-total-price'])
        with patch('rental_quotes.validate_parameters'):
            self.assertEqual(validate_detail(markup(), original, date(2026, 12, 9))[2], Decimal('123.45'))
            with self.assertRaisesRegex(ValueError, 'totals disagree'):
                validate_detail(markup().replace('123,45 TL', '124,45 TL', 1), original, date(2026, 12, 9))
            detail['reservation']['vehicle']['name'] = 'i10'
            with self.assertRaisesRegex(ValueError, 'Vehicle changed'):
                validate_detail(markup(), original, date(2026, 12, 9))

    def test_exact_target_and_platform_total_excludes_deposit(self):
        self.assertEqual(validate_offer(offer_fixture()), Decimal("123.45"))
        offer = offer_fixture()
        offer["vehicle"]["class"] = "economic"  # detail page's untranslated code
        self.assertEqual(validate_offer(offer), Decimal("123.45"))

    def test_other_office_or_model_rejected(self):
        for field in ("office", "vehicle"):
            offer = offer_fixture()
            if field == "office":
                offer["office"]["dropOff"]["referenceId"] = "999"
            else:
                offer["vehicle"]["name"] = "Different model"
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_offer(offer)

    def test_mismatched_dropoff_address_rejected(self):
        offer = offer_fixture()
        offer["office"]["dropOff"]["address"] = "Another office"
        with self.assertRaises(ValueError):
            validate_offer(offer)

    def test_ineligible_driver_or_order_state_rejected(self):
        for field, value in [("minDriverAge", 31), ("maxDriverAge", 29), ("orderId", "order")]:
            offer = offer_fixture()
            offer[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_offer(offer)

    def test_mismatched_price_or_currency_rejected(self):
        for field, value in [("chargePrice", 100), ("dailyPrice", 100), ("currency", "EUR"), ("totalPrice", 0)]:
            offer = offer_fixture()
            offer["price"][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_offer(offer)

    def test_selected_extra_or_conditional_discount_rejected(self):
        for field, value in [("extraServices", [{"name": "Extra driver"}]), ("campaign", {"id": 1})]:
            offer = offer_fixture()
            offer[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_offer(offer)

    def test_fee_breakdown_must_reconcile(self):
        offer = offer_fixture()
        offer["breakdowns"][1]["totalPrice"] = 1
        with self.assertRaises(ValueError):
            validate_offer(offer)

    def test_dates_age_and_freshness_are_confirmed_by_response(self):
        parameters = {"pickUpLocation": "istanbul-yenikapi", "dropOffLocation": "istanbul-yenikapi",
                      "pickUpDate": "2026-11-21 10:00:00", "dropOffDate": "2026-11-22 10:00:00",
                      "driverAge": 30, "currency": "TRY", "requestTime": "2026-11-20 18:00:00",
                      "isMonthly": False, "isPastTimeSearch": False}
        with patch("rental_quotes.now", return_value=datetime(2026, 11, 20, 18, 5, tzinfo=TSI)):
            validate_parameters(parameters, date(2026, 11, 20))
            for field, value in [("driverAge", 25), ("dropOffDate", "2026-11-24 10:00:00"),
                                 ("requestTime", "2026-11-19 18:00:00"), ("requestTime", "2026-11-20 17:00:00")]:
                invalid = dict(parameters, **{field: value})
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    validate_parameters(invalid, date(2026, 11, 20))


if __name__ == "__main__":
    unittest.main()
