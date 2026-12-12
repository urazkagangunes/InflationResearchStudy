"""Offline rental identity, fee and date regressions; synthetic prices only."""
import copy
import json
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
import sys
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rental_quotes import (TSI, candidates, load_catalog, product_name, validate_offer,
                           validate_parameters, product_row, validate_detail)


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


class PaginationTests(unittest.TestCase):
    @staticmethod
    def response(number, total=5, size=2):
        meta = {"page": number, "limit": size}
        offers = []
        for index in range((number - 1) * size, min(total, number * size)):
            offer = offer_fixture()
            offer["vehicle"]["name"] = f"Car {index}"
            offers.append(offer)
        response = MagicMock(status=200)
        response.request.post_data = json.dumps({"pagination": meta})
        data = {"requestId": f"search-{number}", "pagination": dict(meta, total=total),
                "reservations": offers, "searchParameters": {}}
        response.body.return_value = json.dumps({"status": "OK", "data": data}).encode()
        return response

    def load(self, first, *next_pages, wanted=None):
        page = MagicMock()
        handlers = []
        for response in next_pages:
            handler = MagicMock()
            handler.__enter__.return_value.value = response
            handlers.append(handler)
        page.expect_response.side_effect = handlers
        saved = []
        with patch("rental_quotes.validate_parameters"):
            catalog = load_catalog(page, first, {}, date(2026, 12, 12),
                                   lambda n, raw, payload: saved.append(n), wanted)
        self.assertEqual(saved, list(range(1, len(catalog.request_ids) + 1)))
        return catalog, [call.args[0] for call in page.get_by_test_id.call_args_list]

    def test_discovery_crosses_ten_and_handles_short_final_page(self):
        data, cards = self.load(*(self.response(n, 23, 10) for n in (1, 2, 3)))
        self.assertIsNone(data.error)
        self.assertEqual(len(data.offers), 23)
        self.assertEqual(len(candidates(data.offers)[0]), 23)
        self.assertEqual(cards, ["rentNow_button-9", "rentNow_button-19"])
        self.assertEqual(data.offers[22]["vehicle"]["name"], "Car 22")

    def test_lookup_stops_on_matching_page_and_checks_request(self):
        offer = offer_fixture()
        offer["vehicle"]["name"] = "Car 3"
        data, cards = self.load(self.response(1), self.response(2), wanted=product_name(offer))
        self.assertEqual(cards, ["rentNow_button-1"])
        self.assertEqual(candidates(data.offers)[0][product_name(offer)], 3)
        for request in ("search-1", "search-2"):
            self.assertEqual(data.detail_request(3, {"requestId": request}), request)
        with self.assertRaises(ValueError):
            data.detail_request(3, {"requestId": "unrelated"})

    def test_broken_pagination_keeps_only_confirmed_pages(self):
        for invalid in [self.response(1), self.response(3), self.response(2, total=6),
                        self.response(2, size=3), MagicMock(status=503)]:
            data, cards = self.load(self.response(1), invalid)
            self.assertTrue(data.error)
            self.assertEqual(len(data.offers), 2)
            self.assertEqual(cards, ["rentNow_button-1"])

    def test_empty_or_exact_page_does_not_scroll(self):
        for total in (0, 2):
            data, cards = self.load(self.response(1, total))
            self.assertEqual(cards, [])
            self.assertEqual(len(data.offers), total)
            self.assertIsNone(data.error)

    def test_changed_search_filters_cannot_supply_later_results(self):
        changed = self.response(2)
        changed.request.post_data = json.dumps({"filters": {}, "pagination": {"page": 2, "limit": 2}})
        data, _ = self.load(self.response(1), changed)
        self.assertIn("different search parameters", data.error)
        self.assertEqual(len(data.offers), 2)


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
        self.assertIn('Hyundai i20 veya benzeri; ekonomik; benzin; otomatik |', names[0])

    def test_absence_of_all_core_models_still_yields_valid_products(self):
        offers = []
        for brand, model, segment, fuel in [
                ('Hyundai', 'Bayon', 'Ekonomik', 'Benzin'),
                ('Citroen', 'C4 X', 'Orta', 'Benzin'),
                ('Peugeot', '3008', 'Üst', 'Hibrit'),
                ('Hyundai', 'Staria', 'Minibüs', 'Dizel')]:
            offer = offer_fixture()
            offer['vehicle'].update(brand=brand, name=model, fuel=fuel)
            offer['vehicle']['class'] = segment
            offers.append(offer)
        selected, rejected = candidates(offers)
        self.assertFalse(rejected)
        self.assertEqual(len(selected), 4)
        self.assertIn('3008 veya benzeri; üst; hibrit; otomatik', product_name(offers[2]))
        self.assertIn('Staria veya benzeri; minibüs; dizel; otomatik', product_name(offers[3]))
        reordered = candidates(offers[::-1])[0]
        self.assertEqual(reordered, {name: 3 - i for name, i in selected.items()})
        self.assertEqual(set(candidates(offers[1:])[0]), set(selected) - {product_name(offers[0])})

    def test_duplicate_and_ineligible_offers_do_not_displace_other_models(self):
        new = offer_fixture()
        new['vehicle'].update(brand='Kia', name='Xceed')
        wrong = offer_fixture()
        wrong['provider'] = 'another-company'
        selected, rejected = candidates([offer_fixture(), wrong, new, offer_fixture(), offer_fixture()])
        self.assertEqual(selected, {product_name(new): 2})
        self.assertEqual(len(rejected), 3)

    def test_changed_terms_and_transmission_keep_distinct_identities(self):
        manual, shorter, base = offer_fixture(), offer_fixture(), offer_fixture()
        manual['vehicle']['transmission'] = 'Manuel'
        shorter['limitedKm'] = 100
        self.assertEqual(len(candidates([base, manual, shorter])[0]), 3)
        formatted = offer_fixture()
        formatted['provision']['price'] = '1000.00'
        self.assertEqual(product_name(base), product_name(formatted))

    def test_unverified_class_and_split_payment_excluded(self):
        unknown, split = offer_fixture(), offer_fixture()
        unknown['vehicle']['class'] = 'Another class'
        split['price'].update(officePrice=23.45, chargePrice=100)
        self.assertFalse(candidates([unknown, split])[0])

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
            detail['reservation']['vehicle']['class'] = 'economic'
            validate_detail(markup(), original, date(2026, 12, 9))
            detail['reservation']['limitedKm'] = 300
            with self.assertRaisesRegex(ValueError, 'Rental terms changed'):
                validate_detail(markup(), original, date(2026, 12, 9))
            detail['reservation']['limitedKm'] = original['limitedKm']
            detail['reservation']['vehicle']['class'] = 'premium'
            with self.assertRaisesRegex(ValueError, 'Vehicle changed'):
                validate_detail(markup(), original, date(2026, 12, 9))
            detail['reservation']['vehicle']['class'] = 'economic'
            detail['reservation']['vehicle']['name'] = 'i10'
            with self.assertRaisesRegex(ValueError, 'Vehicle changed'):
                validate_detail(markup(), original, date(2026, 12, 9))

    def test_exact_target_and_platform_total_excludes_deposit(self):
        self.assertEqual(validate_offer(offer_fixture()), Decimal("123.45"))
        offer = offer_fixture()
        offer["vehicle"]["class"] = "economic"  # detail page's untranslated code
        self.assertEqual(validate_offer(offer), Decimal("123.45"))

    def test_other_office_or_missing_model_rejected(self):
        for field in ("office", "vehicle"):
            offer = offer_fixture()
            if field == "office":
                offer["office"]["dropOff"]["referenceId"] = "999"
            else:
                offer["vehicle"]["name"] = " "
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
