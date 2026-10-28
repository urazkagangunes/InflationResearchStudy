"""Enuygun - every hotel Enuygun offers in Diyarbakır, CPI 1120101.

Source: Enuygun's hotel search (scraper_common/hotels.py) for the city's
province region. Price basis, the same for every city: 2 adults, 1 night,
check-in 30 days after the run date, private room, total with taxes
included, TRY. One row per hotel: its cheapest acceptable offer.
"""
from scraper_common.hotels import collect_city

CITY = "Diyarbakır"
ENUYGUN_REGION_ID = 959     # Enuygun's province region for Diyarbakır


def collect(context):
    return collect_city(context, city=CITY, region_id=ENUYGUN_REGION_ID)
