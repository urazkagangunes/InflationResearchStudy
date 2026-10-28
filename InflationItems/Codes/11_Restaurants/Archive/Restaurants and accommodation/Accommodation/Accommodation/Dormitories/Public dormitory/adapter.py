"""Public dormitory fee (university) - CPI 1120398.

Monthly fee per person in dormitories of state universities, from the fee
tables the universities publish (accommodation_scraper/dormitories.py).

KYK (GSB) dormitories are not included: the ministry announces their fees by
dormitory type, but no official page lists that tariff (checked October
2026). Add it here as a source once one exists.

Each source names the fee column (``fee_column``), the dormitory-name column
(``dorm_column``) and columns to leave out of the room description
(``skip_columns``). Patterns run on folded header text: lowercase, Turkish
accents removed. ``months`` is how many months one published fee covers.
"""
CODE = "1120398"
KIND = "dormitory"

SOURCES = [
    {
        # "2026 - 2027 Eğitim-Öğretim Yılı Yurt Aidat ve Teminat Bedelleri"; the
        # yearly commitment form says the fee is paid every month.
        "university": "İstanbul Teknik Üniversitesi",
        "url": "https://yurtburs.itu.edu.tr/yurt/yurt-ucretleri",
        "fee_column": r"yurt aidati", "dorm_column": r"yurt adi", "skip_columns": r"teminat",
        "basis": "month", "months": 1,
    },
    {
        # "Oda Tipi ... Aylık (Kişi Başı)". Guest rooms ("Misafir Oda Tipi") and
        # daily rates are not student dormitory fees.
        "university": "Ankara Üniversitesi",
        "url": "https://sks.ankara.edu.tr/ogrenci-evleri-ucretleri/",
        "fee_column": r"ucretleri", "dorm_column": r"ogrenci evleri", "skip_rows": r"misafir|gunluk",
        "basis": "month", "months": 1,
    },
]
