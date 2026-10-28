"""Private dormitory fee (university) - CPI 1120301.

Fee per person per month in dormitories of foundation (non-state)
universities, from the fee tables the universities publish
(accommodation_scraper/dormitories.py). Private dormitory businesses were
not used: the listing sites checked (yurtlarfiyatlar.com, yurtkampus.com,
kampusum.co) give prices only on request.

Fees published for a semester or an academic year are divided by the months
they cover (``months``): a semester counts as 4.5 months and an academic year
(fall and spring) as 9. The divisor is fixed, so it does not affect price
changes between runs. Patterns run on folded header text: lowercase, Turkish
accents removed.
"""
CODE = "1120301"
KIND = "dormitory"

SOURCES = [
    {
        # "2026 – 2027 Akademik Yılı, Güz Dönemi": "Yarıyıl ücreti (kişi başı, %10 KDV dahil)",
        # one table per campus.
        "university": "Bilkent Üniversitesi",
        "url": "https://yurtlar.bilkent.edu.tr/tr/ucretler/",
        "fee_column": r"yariyil ucreti", "table_labels": ["Merkez Kampüs Yurtları", "Doğu Kampüs Yurtları"],
        "skip_columns": r"yurt numarasi|kapasite",
        "basis": "semester", "months": 4.5,
    },
    {
        # "Aylık taksitli fiyat" over a 10-month stay (15 September - 15 July), VAT included.
        "university": "İstanbul Beykent Üniversitesi",
        "url": "https://www.beykent.edu.tr/ogrenci/beykent-te-yasam/ogrenci-yurtlari/ucretler",
        "fee_column": r"^aylik taksitli fiyat$", "dorm": "Ayazağa Öğrenci Yurdu", "skip_columns": r"10 aylik|pesin",
        "basis": "month", "months": 1,
    },
    {
        # "Belirtilen oda ücretleri Güz ve Bahar dönemlerini kapsamaktadır."
        "university": "Özyeğin Üniversitesi",
        "url": "https://www.ozyegin.edu.tr/tr/yurtlar/ucretler",
        "fee_column": r"guz ve bahar", "dorm_column": r"yurt/cinsiyet",
        "basis": "academic year", "months": 9,
    },
    {
        # "2026-2027 Oda Fiyatı (Kişi Başı)" for the academic year; the summer
        # daily rate is left out.
        "university": "Başkent Üniversitesi",
        "url": "https://yurt.baskent.edu.tr/kw/menu_icerik.php?birim=9991&menu_id=9",
        "fee_column": r"oda fiyati", "dorm": "Bağlıca Kampüsü Yurtları", "skip_columns": r"depozito",
        "skip_rows": r"gunluk", "basis": "academic year", "months": 9,
    },
]
