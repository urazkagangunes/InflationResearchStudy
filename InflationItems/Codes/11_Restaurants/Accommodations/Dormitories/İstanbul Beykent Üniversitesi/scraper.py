"""İstanbul Beykent Üniversitesi dormitories - Private dormitory fee (university), CPI 1120301.

Fee per person per month in the dormitories of a foundation (non-state) university, from the fee
table on its own website (scraper_common/dormitories.py). "Aylık taksitli fiyat" over a 10-month stay (15 September - 15 July), VAT included.
Patterns run on folded header text: lowercase, Turkish accents removed.
"""
from scraper_common.dormitories import collect_university

OWNERSHIP = "private"
SOURCE = {
    "university": "İstanbul Beykent Üniversitesi",
    "url": "https://www.beykent.edu.tr/ogrenci/beykent-te-yasam/ogrenci-yurtlari/ucretler",
    "fee_column": "^aylik taksitli fiyat$",
    "dorm": "Ayazağa Öğrenci Yurdu",
    "skip_columns": "10 aylik|pesin",
    "basis": "month",
    "months": 1,
}


def collect(context):
    return collect_university(context, SOURCE, ownership=OWNERSHIP)
