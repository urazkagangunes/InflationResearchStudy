"""Standalone simit from the official SKS campus canteen/cafeteria listing."""
from scraper_common.published_menus import parse_bingol_simit, published_outcome

SOURCE_URL = ("https://sks.bingol.edu.tr/birimlerimize-bagli-tesisler-kantin-ve-kafeterya-fiyat-listeleri/"
              "kampus-borek-ve-pide-fiyat-listesi/")


def collect(context):
    rows = parse_bingol_simit(context.client.get(SOURCE_URL))
    return published_outcome(context, rows, url=SOURCE_URL, section="Kampüs Börek ve Pide — Simit")
