"""Hotel accommodation fee - CPI 1120101.

Price per night of a private hotel room for two adults, from Enuygun's hotel
search (accommodation_scraper/enuygun.py). Stay length, occupancy and
check-in date are set in accommodation_scraper/config.py. Each hotel
contributes its cheapest acceptable offer. Hotels, motels, pensions and
apart-hotels count. Hostels, campsites, villas and bungalows, and shared or
dormitory rooms, do not. Patterns run on folded text: lowercase, Turkish
accents removed.
"""
CODE = "1120101"
KIND = "hotel"

# (city as written in product_name, Enuygun region id). The ids are Enuygun's
# province-level regions, found with its location search
# (www.enuygun.com/otel/autocomplete?term=ankara).
CITIES = [
    ("İstanbul", 1531), ("Ankara", 374), ("İzmir", 1557), ("Antalya", 462), ("Bursa", 6079),
    ("Muğla", 4245), ("Trabzon", 3332), ("Gaziantep", 1324), ("Nevşehir", 4292), ("Konya", 7981),
]

# Room type and board text of an offer.
ROOM_EXCLUDE = [r"paylasim|shared|dormitory|\bdorm\b|yatakhane|karma (?:oda|yatak)|ranza|bunk|farkli misafir"]
# Enuygun's property types ("Otel", "Pansiyon", "Apart Otel", ...).
PROPERTY_EXCLUDE = [r"hostel|\bkamp|camping|glamping|villa|bungalov|bungalow|cadir|\btent\b|karavan|tiny house"]
# Hotel names.
NAME_EXCLUDE = [r"\bhostel"]
