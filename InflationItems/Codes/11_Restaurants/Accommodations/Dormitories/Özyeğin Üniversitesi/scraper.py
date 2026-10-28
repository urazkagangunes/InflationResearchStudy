"""Özyeğin Üniversitesi dormitories - Private dormitory fee (university), CPI 1120301.

Fee per person per month in the dormitories of a foundation (non-state) university, from the fee
table on its own website (scraper_common/dormitories.py). "Belirtilen oda ücretleri Güz ve Bahar dönemlerini kapsamaktadır." An
academic year counts as 9 months.
Patterns run on folded header text: lowercase, Turkish accents removed.
"""
from scraper_common.dormitories import collect_university

OWNERSHIP = "private"
SOURCE = {
    "university": "Özyeğin Üniversitesi",
    "url": "https://www.ozyegin.edu.tr/tr/yurtlar/ucretler",
    "fee_column": "guz ve bahar",
    "dorm_column": "yurt/cinsiyet",
    "basis": "academic year",
    "months": 9,
}


def collect(context):
    return collect_university(context, SOURCE, ownership=OWNERSHIP)
