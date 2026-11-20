"""Regression checks for reviewed transport-only classification overrides."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from price_csv import classify, is_unresolved_atv, transport_code_correction


class TransportClassification(unittest.TestCase):
    def test_fluid_changes_are_maintenance(self):
        for service in ['FREN HİDROLİĞİ DEĞİŞİMİ FİYATI (18\'\' E KADAR)**',
                        'FREN HİDROLİĞİ DEĞİŞİMİ FİYATI (18\'\' VE ÜZERİ, 4X4)**',
                        'YAĞ DEĞİŞİMİ + YAĞ FİLTRESİ İŞÇİLİĞİ FİYATI',
                        'ŞANZIMAN YAĞI DEĞİŞİMİ']:
            with self.subTest(service=service):
                self.assertEqual(classify({'product_name':'Euromaster | '+service},'Euromaster',7),723002)

    def test_standalone_parts_remain_installation(self):
        for service in ['YAĞ FİLTRESİ DEĞİŞİMİ', 'YAKIT FİLTRESİ DEĞİŞİMİ (DİZEL)',
                        'FREN BALATASI DEĞİŞİMİ', 'LASTİK SÖKME TAKMA (1 ADET)',
                        'LASTİK MENÜ 2 (LASTİK DEĞİŞİMİ + BALANS + ROT AYARI)']:
            self.assertEqual(classify({'product_name':'Euromaster | '+service},'Euromaster',7),723001)

    def test_generic_cloth_has_no_transport_leaf(self):
        for name in ['Lastikcim T-Rax Nano Teknoloji Mikrofiber Bez 30x30 cm 4 Adet | aksesuar | 252-SBT043',
                     'Lastikcim T-Rax Nano Teknoloji Mikrofiber Bez 30x30 cm 4 Adet | aksesuar']:
            self.assertEqual(classify({'product_name':name},'Lastikcim',7),0)

    def test_vehicle_specific_cleaners_remain_accessories(self):
        for name in ['Michelin Oto Yıkama ve Parlatma Süngeri', 'Carpex Yoğun Çizik Giderici Pasta',
                     'T-Rax Lastik Tamir Kiti', 'Gojo Antifirizli Cam Suyu',
                     'Turtle Wax Metalik PTFE Katkılı Boya Koruyucu & Sünger & Bez']:
            self.assertEqual(classify({'product_name':'Lastikcim '+name+' | aksesuar'},'Lastikcim',7),721302)

    def test_atv_guard_whole_words_and_marketplace_scope(self):
        for name in ['Arora Sonic 125 cc ATV Motosiklet','Kuba Hussar 220 Pro Atv',
                     'Example Quad Bike', 'Example quadricycle']:
            self.assertTrue(is_unresolved_atv(name))
            decision=transport_code_correction({'product_name':name},'Akakce')
            self.assertEqual(decision['code'],0)
            self.assertEqual(decision['rule'],'unverified_atv_leaf')
            self.assertIsNone(transport_code_correction({'product_name':name},'Honda'))
        for name in ['Kuba Scooter Motosiklet','Katvan 125 Motosiklet','Bisan Şehir Bisikleti']:
            self.assertFalse(is_unresolved_atv(name))
            self.assertIsNone(transport_code_correction({'product_name':name},'Akakce'))

    def test_existing_unknowns_remain_unknown(self):
        for source,name in [('Renault','Renault DUSTER | evolution Eco-G 120 hp'),
                            ('Euromaster','Euromaster | LASTİK OTELİ (4 LASTİK SEZONLUK)'),
                            ('Arabam','Used car with unspecified fuel')]:
            self.assertEqual(classify({'product_name':name},source,7),0)

    def test_category2_behavior_is_unchanged(self):
        expected={'raki':211001,'votka':211002,'whisky':211006,'sarap':212101,'bira':213001,
                  'sigara':230101,'viski':211006,'wine':212101,'beer':213001,'vodka':211002,'unknown':0}
        for category,code in expected.items():
            row={'product_name':'ATV | YAĞ DEĞİŞİMİ | 252-SBT043','category':category}
            for source in ['Akakce','Euromaster','Lastikcim','AnyOther']:
                self.assertEqual(classify(row,source,2),code)

    def test_tyres_wipers_and_motor_oil_unchanged(self):
        for category,code in [('lastik',721101),('silecek',721201),('motor_yagi',722401)]:
            self.assertEqual(classify({'product_name':'Lastikcim product | '+category},'Lastikcim',7),code)


if __name__=='__main__':
    unittest.main()
