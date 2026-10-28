"""Ankara Üniversitesi dormitories - Public dormitory fee (university), CPI 1120398.

Fee per person per month in the dormitories of a state university, from the fee
table on its own website (scraper_common/dormitories.py). "Oda Tipi ... Aylık (Kişi Başı)". Guest rooms ("Misafir Oda Tipi") and
daily rates are not student dormitory fees.
Patterns run on folded header text: lowercase, Turkish accents removed.
"""
from scraper_common.dormitories import collect_university

OWNERSHIP = "public"
SOURCE = {
    "university": "Ankara Üniversitesi",
    "url": "https://sks.ankara.edu.tr/ogrenci-evleri-ucretleri/",
    "fee_column": "ucretleri",
    "dorm_column": "ogrenci evleri",
    "skip_rows": "misafir|gunluk",
    "basis": "month",
    "months": 1,
}


def collect(context):
    return collect_university(context, SOURCE, ownership=OWNERSHIP)
