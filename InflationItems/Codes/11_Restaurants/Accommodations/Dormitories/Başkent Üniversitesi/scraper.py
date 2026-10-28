"""Başkent Üniversitesi dormitories - Private dormitory fee (university), CPI 1120301.

Fee per person per month in the dormitories of a foundation (non-state) university, from the fee
table on its own website (scraper_common/dormitories.py). "2026-2027 Oda Fiyatı (Kişi Başı)" for the academic year (9 months); the
summer daily rate is left out.
Patterns run on folded header text: lowercase, Turkish accents removed.
"""
from scraper_common.dormitories import collect_university

OWNERSHIP = "private"
SOURCE = {
    "university": "Başkent Üniversitesi",
    "url": "https://yurt.baskent.edu.tr/kw/menu_icerik.php?birim=9991&menu_id=9",
    "fee_column": "oda fiyati",
    "dorm": "Bağlıca Kampüsü Yurtları",
    "skip_columns": "depozito",
    "skip_rows": "gunluk",
    "basis": "academic year",
    "months": 9,
}


def collect(context):
    return collect_university(context, SOURCE, ownership=OWNERSHIP)
