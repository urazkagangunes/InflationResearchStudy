"""Offline tests: fare context, classification, collision and history safety."""
from datetime import datetime, timedelta
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import ferry_core as core
import ferryScrape as scraper
import repair_ferry_history as history


def table(route, first, payment, rows, lower=""):
    head = f"<tr><th>{first}</th><th>{payment}</th><th>OTHER</th></tr>"
    if lower:
        head += f"<tr><th>{lower}</th><th>GİDİŞ-DÖNÜŞ</th></tr>"
    body = "".join(f"<tr><td>{name}</td><td>{price}</td><td>999,00 TL</td></tr>" for name, price in rows)
    return f"<h2>{route} Arabalı Vapur Ücret Tarifesi</h2><table><thead>{head}</thead><tbody>{body}</tbody></table>"


def fixture():
    return "".join([
        table("Sirkeci - Harem", "YOLCU TÜRÜ", "BİLET VEYA KREDİ KARTI", [("Yolcu (Tam)", "110,00 TL")]),
        table("Sirkeci - Harem", "ARAÇ SINIFLARI", "NAKİT VEYA KREDİ KARTI TEK YÖN", [("Bisiklet", "Ücretsiz (Yalnız Yolcu Ücretli)"), ("Motosiklet", "100,00 TL"), ("Otomobil, Minivan", "260,00 TL"), ("Panelvan", "350,00 TL")]),
        table("Eskihisar - Topçular", "YAYA YOLCU", "ÜCRET", [("Yolcu Tam", "93,50 TL")]),
        table("Eskihisar - Topçular", "ARAÇ SINIFLARI", "HGS - İDO ARABALI UYGULAMA - GİŞE", [("Motosiklet", "450,00 TL"), ("Kamyon, Otobüs (2,3,4 Aks)", "1.610,00 TL")], "TEK YÖN"),
    ])


class FerryTests(unittest.TestCase):
    def test_private_vehicles_are_part_of_passenger_ferry_class(self):
        for label in ["Motosiklet", "Otomobil, Minivan", "Arazi Aracı (SUV, Off Road, Jip Vb)"]:
            self.assertEqual(core.classify(label, "100")[0], "0734001")
        self.assertEqual(core.classify("Dorseli Çekiciler 4-5 Aks TIR", "100")[0], "0")
        self.assertEqual(core.classify("Otomobil, Minivan, Jip, Minibüs, Midibüs, Kamyonet (Aks aralığı 0 m - 3,20 m)", "100")[0], "0")

    def test_new_unreviewed_label_is_not_guessed(self):
        self.assertEqual(core.classify("Unreviewed service", "100"), ("0", "unreviewed_service_class"))

    def test_two_motorcycle_prices_keep_distinct_routes_and_payment(self):
        rows = core.parse_fares(fixture())
        motorcycles = [row for row in rows if row["service_label"] == "Motosiklet"]
        self.assertEqual(len(rows), 7)
        self.assertEqual([row["price"] for row in motorcycles], ["100.00", "450.00"])
        self.assertEqual(len({row["product_name"] for row in motorcycles}), 2)
        self.assertIn("TEK YÖN", motorcycles[1]["fare_column"])
        self.assertFalse(any(row["price"] == "999.00" for row in rows))

    def test_changed_route_or_header_and_bad_price_fail_closed(self):
        for html in [fixture().replace("Sirkeci - Harem", "Unknown - Route"),
                     fixture().replace("110,00 TL", "yaklaşık 110 TL"),
                     fixture().replace("YOLCU TÜRÜ", "OTHER TYPE")]:
            with self.assertRaises(ValueError):
                core.parse_fares(html)

    def test_duplicate_table_is_rejected(self):
        with self.assertRaises(ValueError):
            core.parse_fares(fixture() + table("Sirkeci - Harem", "YOLCU TÜRÜ", "BİLET VEYA KREDİ KARTI", [("Yolcu (Tam)", "110,00 TL")]))

    def test_same_day_publication_is_idempotent_but_cannot_overwrite(self):
        rows = core.parse_fares(fixture())
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "fare.csv"
            core.publish(path, rows)
            original = path.read_bytes()
            core.publish(path, rows)
            rows[0]["price"] = "120.00"
            with self.assertRaises(FileExistsError):
                core.publish(path, rows)
            self.assertEqual(path.read_bytes(), original)

    def test_midnight_rollover_writes_no_csv(self):
        started = datetime(2026, 11, 20, 23, 59, tzinfo=scraper.TSI)
        with tempfile.TemporaryDirectory() as temp, patch.object(scraper, "now", side_effect=[started, started + timedelta(minutes=2)]), patch.object(scraper, "fetch_html", return_value=(fixture(), {"http_status": 200})):
            result = scraper.collect(Path(temp) / "data", Path(temp) / "evidence")
            self.assertEqual(result["status"], "failed")
            self.assertFalse(list(Path(temp).rglob("*.csv")))

    def test_history_keeps_old_names_and_exact_price_strings(self):
        rows = [dict(zip(core.FIELDS, ["Panelvan", "350.0", "07", "0734001"])),
                dict(zip(core.FIELDS, ["Motosiklet", "100.00", "07", "0734001"]))]
        after, changes = history.repair_rows(rows, "2026-11-19")
        self.assertEqual([row["price"] for row in rows], [row["price"] for row in after])
        self.assertEqual([row["product_name"] for row in rows], [row["product_name"] for row in after])
        self.assertEqual(after[0]["sub_category_number"], "0")
        self.assertEqual(after[1]["sub_category_number"], "0734001")
        self.assertEqual(len(changes), 1)
        self.assertEqual(history.repair_rows(after, "2026-11-19")[1], [])

    def test_history_missing_prices_are_not_invented(self):
        row = dict(zip(core.FIELDS, ["Sirkeci - Harem Arabalı Vapur Ücret Tarifesi | Yolcu (Tam) | İDO ARABALI | unavailable", "", "07", "0734001"]))
        repaired, _ = history.repair_rows([row], "2026-10-06")
        self.assertEqual(repaired[0]["price"], "")
        self.assertEqual(repaired[0]["sub_category_number"], "0")

    def test_route_enrichment_requires_same_day_and_exact_full_vector(self):
        parsed = core.parse_fares(fixture())
        rows = [dict(zip(core.FIELDS, [r["legacy_name"], r["price"], "07", "0734001"])) for r in parsed]
        source = {"day": "2026-11-20", "rows": parsed}
        same, _ = history.repair_rows(rows, "2026-11-20", source)
        self.assertTrue(same[0]["product_name"].startswith("İDO | Sirkeci - Harem"))
        old, _ = history.repair_rows(rows, "2026-11-19", source)
        self.assertEqual(old[0]["product_name"], rows[0]["product_name"])
        rows[0]["price"] = "111.00"
        changed, _ = history.repair_rows(rows, "2026-11-20", source)
        self.assertEqual(changed[0]["product_name"], rows[0]["product_name"])

    def test_reviewed_apply_is_repeatable_and_price_preserving(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); data = root / "data"; data.mkdir()
            rows = [dict(zip(core.FIELDS, ["Panelvan", "350.0", "07", "0734001"]))]
            original = core.csv_bytes(rows)
            path = data / "ido_fares_2026-11-19.csv"; path.write_bytes(original)
            history.preview(data, root / "review")
            self.assertEqual(path.read_bytes(), original)
            history.apply_reviewed(data, root / "review")
            self.assertEqual(history.load_rows(path.read_bytes())[0]["price"], "350.0")
            self.assertEqual(history.apply_reviewed(data, root / "review")["files_written_this_call"], 0)


if __name__ == "__main__":
    unittest.main()
