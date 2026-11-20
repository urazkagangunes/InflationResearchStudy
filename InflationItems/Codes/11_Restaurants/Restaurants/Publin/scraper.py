"""Collect the official restaurant menu's explicitly sized alcoholic beers."""
from scraper_common.published_menus import parse_publin_beers, published_outcome

SOURCE_URL = "https://publin.com.tr/publin-menu/"


def collect(context):
    rows = parse_publin_beers(context.client.get(SOURCE_URL))
    return published_outcome(context, rows, url=SOURCE_URL, section="Biralar")
