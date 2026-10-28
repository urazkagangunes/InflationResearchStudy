"""İstanbul Teknik Üniversitesi dormitories - Public dormitory fee (university), CPI 1120398.

Fee per person per month in the dormitories of a state university, from the fee
table on its own website (scraper_common/dormitories.py). "2026 - 2027 Eğitim-Öğretim Yılı Yurt Aidat ve Teminat Bedelleri"; the
yearly commitment form says the fee is paid every month.
Patterns run on folded header text: lowercase, Turkish accents removed.
"""
from scraper_common.dormitories import collect_university

OWNERSHIP = "public"
SOURCE = {
    "university": "İstanbul Teknik Üniversitesi",
    "url": "https://yurtburs.itu.edu.tr/yurt/yurt-ucretleri",
    "fee_column": "yurt aidati",
    "dorm_column": "yurt adi",
    "skip_columns": "teminat",
    "basis": "month",
    "months": 1,
}


def collect(context):
    return collect_university(context, SOURCE, ownership=OWNERSHIP)
