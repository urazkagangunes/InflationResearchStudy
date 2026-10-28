"""Domino's - menu prices from Domino's Pizza Türkiye's own website.

Default menu category: Pizza (limited-service restaurants), 1111231. Every
pizza in the site's pizza sitemap is priced at its preselected size;
drinks, ayran, coffee and desserts from the side-product sitemap get their own
codes. Sides without a target code (fries, chicken, bread, sauces) are not
read. See scraper_common/dominos.py for the source and price checks.
"""
from scraper_common import dominos

SECTION_CODES = {
    r"pizzalar": "1111231",
}


def collect(context):
    return dominos.collect(context, brand="Domino's", section_codes=SECTION_CODES)
