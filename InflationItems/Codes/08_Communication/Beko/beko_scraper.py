"""
Beko (beko.com.tr) scraper.

beko.com.tr runs the same Arçelik Global SAP Commerce storefront as arcelik.com.tr (same robots.txt,
same card markup and prices, checked 2026-12-18 in a browser on /televizyon: 45 products). The
scraping code is shared: see ../Arcelik/arcelik_scraper.py for how it works (server-rendered
category pages ``/<slug>?page=N``, 1-based, 20 cards per page; the ``/ws/v2`` JSON API is
Akamai-blocked and robots-disallowed).

Default: the "televizyon" and "elektronik" top-menu branches plus televizyon-aksesuarlari.
``--all-categories``: every top-menu branch (white goods, built-in, small home appliances, ...).

Output: InflationItems/Datas/08_Communication/Beko/beko_YYYY-MM-DD.csv
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Arcelik"))
import arcelik_scraper  # noqa: E402  (../Arcelik/arcelik_scraper.py)

BEKO = arcelik_scraper.Site(
    store="Beko",
    base_url="https://www.beko.com.tr",
    roots=["televizyon", "elektronik"],
    extra_categories=["televizyon-aksesuarlari"],
    fallback_categories=["televizyon", "elektronik", "televizyon-aksesuarlari"],
)

if __name__ == "__main__":
    arcelik_scraper.run(BEKO)
