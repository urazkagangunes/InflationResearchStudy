"""Published prices from Akdeniz University's own campus canteen list."""
from scraper_common.published_menus import parse_akdeniz, published_outcome

SOURCE_URL = "https://sosyaltesis.akdeniz.edu.tr/tr/fiyat_listesi-16159"


def collect(context):
    rows, updated = parse_akdeniz(context.client.get(SOURCE_URL), context.run_date)
    return published_outcome(context, rows, url=SOURCE_URL, section="Kantin Fiyatları", source_updated=updated)
