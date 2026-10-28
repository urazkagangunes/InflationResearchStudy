"""Bilkent Üniversitesi dormitories - Private dormitory fee (university), CPI 1120301.

Fee per person per month in the dormitories of a foundation (non-state) university, from the fee
table on its own website (scraper_common/dormitories.py). "2026 – 2027 Akademik Yılı, Güz Dönemi": "Yarıyıl ücreti (kişi başı, %10 KDV
dahil)", one table per campus. A semester counts as 4.5 months.
Patterns run on folded header text: lowercase, Turkish accents removed.
"""
from scraper_common.dormitories import collect_university

OWNERSHIP = "private"
SOURCE = {
    "university": "Bilkent Üniversitesi",
    "url": "https://yurtlar.bilkent.edu.tr/tr/ucretler/",
    "fee_column": "yariyil ucreti",
    "table_labels": ["Merkez Kampüs Yurtları", "Doğu Kampüs Yurtları"],
    "skip_columns": "yurt numarasi|kapasite",
    "basis": "semester",
    "months": 4.5,
}


def collect(context):
    return collect_university(context, SOURCE, ownership=OWNERSHIP)
