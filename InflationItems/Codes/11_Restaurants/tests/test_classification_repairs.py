"""Regression tests for real menu collisions and lossless bounded repair."""
import csv
from decimal import Decimal
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import repair_classification as repair
from scraper_common.classification import classify, compile_overrides
from scraper_common.menus import MenuItem, menu_rows
from scraper_common.output import FIELDNAMES


def csv_bytes(rows, bom=False):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\r\n")
    writer.writerow(FIELDNAMES)
    writer.writerows(rows)
    return (b"\xef\xbb\xbf" if bom else b"") + buffer.getvalue().encode("utf-8")


def row(product, code, price="105.00", brand="Domino's", source="dominos.com.tr"):
    return [f"{brand} | {product} | Yan Ürünler | {source}", price, "11", code]


class ClassificationRepairTests(unittest.TestCase):
    def test_named_ice_creams_are_not_sandwich_meals_or_cocoa_drinks(self):
        for product in ("Algida Magnum Sandwich (Adet)", "Algida Max Classics Kakao (Adet)"):
            with self.subTest(product=product):
                result = classify(product, "Yan Ürünler")
                self.assertEqual((result.code, result.reason), ("1111144", "matched_named_ice_cream"))
        self.assertEqual(classify("Ice cream sandwich").code, "1111144")

    def test_regular_sandwich_drink_and_cig_kofte_still_classify(self):
        for product, code in (("Tavuklu Sandviç", "1111135"), ("Kakao", "1111152"),
                              ("Mantı", "1111131"), ("Çiğ Köfte", "1111207"),
                              ("Iced Latte", "1111153")):
            with self.subTest(product=product):
                self.assertEqual(classify(product).code, code)

    def test_uncooked_meal_excluded_before_section_or_name_override(self):
        for product in ("Mantı (Pişirilmemiş)", "Evde Pişirmelik Mantı", "Uncooked ravioli"):
            with self.subTest(product=product):
                match = classify(product, "Mantılar")
                self.assertEqual((match.code, match.reason), (None, "raw_food"))

    def test_test_donation_pizza_excluded_even_with_pizza_section_override(self):
        with patch("scraper_common.classification.restaurant_codes", return_value={"1111231"}):
            forced = compile_overrides({r"pizzalar": "1111231"})
        for product in ("testbağışpizzası (Orta Boy)", "Bağış Pizzası", "Test Pizza"):
            with self.subTest(product=product):
                result = classify(product, "Pizzalar", overrides=forced)
                self.assertEqual((result.code, result.reason), (None, "non_consumption"))
        self.assertEqual(classify("Pizza Margarita").code, "1111231")

    def test_ice_cream_bundle_not_silently_counted_as_single_dessert(self):
        result = classify("Algida Magnum Sandwich + Coca-Cola")
        self.assertIsNone(result.code)
        self.assertEqual(result.reason, "bundle")

    def test_future_audit_records_exclusion_and_reclassification_reasons(self):
        class Context:
            events = []
            def note(self, **event):
                self.events.append(event)
        context = Context()
        with patch("scraper_common.classification.restaurant_codes", return_value={"1111144"}), \
                patch("scraper_common.classification.terminal_codes", return_value={"1111144": "Desserts"}):
            rows, reasons = menu_rows(context, "test", [
                MenuItem("Algida Max Classics Kakao (Adet)", "", Decimal("60")),
                MenuItem("Mantı (Pişirilmemiş)", "", Decimal("560")),
                MenuItem("testbağışpizzası (Orta Boy)", "", Decimal("150")),
            ], "source")
        self.assertEqual([r.sub_category_number for r in rows], ["1111144"])
        self.assertEqual(reasons, {"matched_named_ice_cream": 1, "raw_food": 1, "non_consumption": 1})
        self.assertEqual(len(context.events), 3)

    def test_repair_retains_names_prices_order_bom_and_excluded_full_rows(self):
        original = [row("Algida Magnum Sandwich (Adet)", "1111135", "105.000"),
                    row("Coca-Cola 330 ML", "1111153", "130.00"),
                    row("Mantı (Pişirilmemiş)", "1111131", "560.00", "Aşkana Mantı", "yemeksepeti.com branch siu3"),
                    row("testbağışpizzası (Orta Boy)", "1111231", "150.00"),
                    row("Algida Max Classics Kakao (Adet)", "1111152", "60.00")]
        after, events = repair.repair_csv_bytes(csv_bytes(original, bom=True))
        self.assertTrue(after.startswith(b"\xef\xbb\xbf"))
        read = list(csv.reader(io.StringIO(after.decode("utf-8-sig"))))[1:]
        expected = [original[0][:3] + ["1111144"], original[1], original[4][:3] + ["1111144"]]
        self.assertEqual(read, expected)
        self.assertEqual([e["action"] for e in events], ["recode", "exclude", "exclude", "recode"])
        self.assertEqual(events[1]["original_row"]["price"], "560.00")
        self.assertEqual(repair.repair_csv_bytes(after), (after, []))

    def test_project_service_mapping_and_non_target_rows_are_byte_identical(self):
        raw = csv_bytes([row("Simit", "1112113", "50.00", "Simit Sarayı", "yemeksepeti.com branch has6"),
                         row("Latte", "1111152", "60.00"),
                         row("Uncooked new item", "1111131", "10.00")])
        self.assertEqual(repair.repair_csv_bytes(raw), (raw, []))

    def test_invalid_csv_fails_without_returning_partial_repair(self):
        with self.assertRaises(ValueError):
            repair.repair_csv_bytes(csv_bytes([row("Algida Magnum Sandwich (Adet)", "1111135"),
                                               row("Something", "1111131", "NaN")]))

    def test_cli_preview_apply_backup_receipt_and_idempotence(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "11_Restaurants"
            path = root / "Restaurants/Domino's/Domino's_2026-11-20.csv"
            path.parent.mkdir(parents=True)
            before = csv_bytes([row("Algida Magnum Sandwich (Adet)", "1111135"),
                                row("testbağışpizzası (Orta Boy)", "1111231", "150.00")])
            path.write_bytes(before)
            preview = Path(temp) / "preview.json"
            repair.main(["--data-root", str(root), "--receipt", str(preview)])
            self.assertEqual(path.read_bytes(), before)
            audit = Path(temp) / "audit.json"
            backup = Path(temp) / "backups"
            repair.main(["--data-root", str(root), "--receipt", str(audit), "--backup-root", str(backup), "--apply"])
            self.assertEqual((backup / path.relative_to(root)).read_bytes(), before)
            saved = json.loads(audit.read_text(encoding="utf-8"))
            self.assertEqual(saved["status"], "applied")
            self.assertEqual(saved["files"][0]["observation_date"], "2026-11-20")
            self.assertEqual(saved["files"][0]["events"][1]["original_row"]["price"], "150.00")
            second = Path(temp) / "second.json"
            repair.main(["--data-root", str(root), "--receipt", str(second)])
            self.assertEqual(json.loads(second.read_text())["changed_csv_files"], 0)

    def test_failed_replace_leaves_original_and_audit_backup(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "11_Restaurants"
            path = root / "Restaurants/Domino's/Domino's_2026-11-20.csv"
            path.parent.mkdir(parents=True)
            before = csv_bytes([row("Algida Magnum Sandwich (Adet)", "1111135")])
            path.write_bytes(before)
            audit, backup = Path(temp) / "audit.json", Path(temp) / "backups"
            actual = repair.atomic_write
            def fail_csv(target, raw):
                if target == path:
                    raise OSError("simulated write failure")
                actual(target, raw)
            with patch.object(repair, "atomic_write", side_effect=fail_csv), self.assertRaises(OSError):
                repair.main(["--data-root", str(root), "--receipt", str(audit), "--backup-root", str(backup), "--apply"])
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual((backup / path.relative_to(root)).read_bytes(), before)
            self.assertEqual(json.loads(audit.read_text(encoding="utf-8"))["status"], "failed")


if __name__ == "__main__":
    unittest.main()
