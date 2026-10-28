"""Enuygun - every hotel Enuygun offers in Trabzon, CPI 1120101.

Source: Enuygun's hotel search (scraper_common/hotels.py) for the city's
province region. Price basis, the same for every city: 2 adults, 1 night,
check-in 30 days after the run date, private room, total with taxes
included, TRY. One row per hotel: its cheapest acceptable offer.
"""
from scraper_common.hotels import collect_city

CITY = "Trabzon"
ENUYGUN_REGION_ID = 3332     # Enuygun's province region for Trabzon


def collect(context):
    return collect_city(context, city=CITY, region_id=ENUYGUN_REGION_ID)
