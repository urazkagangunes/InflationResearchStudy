import csv
import os
import time
from datetime import datetime
from pathlib import Path

import requests

BASE_URL = "https://ebilet.tcddtasimacilik.gov.tr"
STATIONS_URL = (
    "https://cdn-api-prod-ytp.tcddtasimacilik.gov.tr/"
    "datas/station-pairs-INTERNET.json?environment=dev&userId=1"
)
SEARCH_URL = (
    "https://web-api-prod-ytp.tcddtasimacilik.gov.tr/"
    "tms/train/train-availability?environment=dev&userId=1"
)

CATEGORY_NUMBER = 7
SUB_CATEGORY_NUMBER = 1
MAX_ROUTES = 40  # Keep at 1 while testing.
REQUEST_TIMEOUT = 15
REQUEST_DELAY = 0.1

AUTH_TOKEN = os.getenv("TCDD_AUTHORIZATION_TOKEN", "").strip()
COOKIE = os.getenv("TCDD_COOKIE", "").strip()
XSRF_TOKEN = os.getenv("TCDD_XSRF_TOKEN", "").strip()
CAPTCHA_SESSION = os.getenv("TCDD_CAPTCHA_SESSION", "").strip()

INFLATION_ITEMS_DIR = Path(__file__).resolve().parents[4]
OUTPUT_DIR = (
    INFLATION_ITEMS_DIR / "Data" / "07_Transport"
    / "PublicTransportation" / "Train" / "Datas"
)
OUTPUT_COLUMNS = [
    "product_name", "price", "category_number", "sub_category_number"
]

session = requests.Session()
headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr",
    "Content-Type": "application/json",
    "Origin": BASE_URL,
    "Referer": BASE_URL + "/",
    "Connection": "keep-alive",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "sec-ch-ua": '"Chromium";v="154", "Google Chrome";v="154", "Not:A-Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/154.0.0.0 Safari/537.36"
    ),
    "unit-id": "3895",
}
if AUTH_TOKEN:
    headers["Authorization"] = AUTH_TOKEN
if COOKIE:
    headers["Cookie"] = COOKIE
if XSRF_TOKEN:
    headers["X-TMS-XSRF-TOKEN"] = XSRF_TOKEN
if CAPTCHA_SESSION:
    headers["captcha-session"] = CAPTCHA_SESSION
session.headers.update(headers)


def fetch_stations():
    print("Fetching TCDD station list...")
    try:
        response = session.get(STATIONS_URL, timeout=REQUEST_TIMEOUT)
        if response.status_code != 200:
            print(f"Station request failed: HTTP {response.status_code}")
            print("Response body:", response.text[:500])
            return []
        data = response.json()
        if isinstance(data, dict):
            data = (
                data.get("data")
                or data.get("stations")
                or data.get("stationList")
                or []
            )
        if not isinstance(data, list):
            print("Unexpected station-list response format.")
            return []
        print(f"Loaded {len(data)} stations.")
        return data
    except requests.Timeout:
        print("The station request timed out.")
    except requests.RequestException as error:
        print(f"Could not retrieve stations: {error}")
    except ValueError:
        print("The station endpoint did not return valid JSON.")
    return []


def build_routes(stations):
    station_by_id = {}
    station_data_by_id = {}
    for station in stations:
        if not isinstance(station, dict):
            continue
        station_id = station.get("id")
        station_name = station.get("name")
        if station_id is None or not station_name:
            continue
        station_by_id[station_id] = station_name
        station_data_by_id[station_id] = station

    routes = []
    seen_routes = set()
    for departure_id, departure_data in station_data_by_id.items():
        departure_name = departure_data.get("name")
        for arrival_id in departure_data.get("pairs") or []:
            if arrival_id not in station_by_id:
                continue
            route_key = (departure_id, arrival_id)
            if route_key in seen_routes:
                continue
            seen_routes.add(route_key)
            routes.append({
                "departure_id": departure_id,
                "departure_name": departure_name,
                "arrival_id": arrival_id,
                "arrival_name": station_by_id[arrival_id],
            })
    print(f"Found {len(routes)} valid route connections.")
    return routes


def extract_prices(train):
    fares = (
        train.get("trainAvailabilities")
        or train.get("fareList")
        or train.get("fares")
        or []
    )
    prices = []
    if isinstance(fares, list):
        for fare in fares:
            if not isinstance(fare, dict):
                continue
            for key in ("minPrice", "amount", "price"):
                value = fare.get(key)
                if value is None:
                    continue
                try:
                    price = float(value)
                    if price > 0:
                        prices.append(price)
                    break
                except (ValueError, TypeError):
                    continue
    if not prices:
        for key in ("minPrice", "amount", "price"):
            value = train.get(key)
            if value is None:
                continue
            try:
                price = float(value)
                if price > 0:
                    prices.append(price)
                break
            except (ValueError, TypeError):
                continue
    return prices


def search_route(route, departure_date):
    departure_name = route["departure_name"]
    arrival_name = route["arrival_name"]
    print(f"Searching: {departure_name} -> {arrival_name}")

    payload = {
        "searchRoutes": [{
            "departureStationId": route["departure_id"],
            "departureStationName": departure_name,
            "arrivalStationId": route["arrival_id"],
            "arrivalStationName": arrival_name,
            "departureDate": departure_date,
        }],
        "passengerTypeCounts": [{"id": 0, "count": 1}],
        "searchReservation": False,
        "blTrainTypes": ["TURISTIK_TREN"],
    }

    try:
        response = session.post(
            SEARCH_URL, json=payload, timeout=REQUEST_TIMEOUT
        )
        if response.status_code in (401, 403):
            print(f"API rejected the request: HTTP {response.status_code}.")
            print("Response body:", response.text[:500])
            print("Response content type:", response.headers.get("Content-Type"))
            print("Stopping to avoid unnecessary requests.")
            return None
        if response.status_code == 429:
            print("HTTP 429: rate limited. Stopping the scraper.")
            print("Response body:", response.text[:500])
            return None
        if response.status_code != 200:
            print(f"Train-search request failed: HTTP {response.status_code}.")
            print("Response body:", response.text[:500])
            return []

        try:
            data = response.json()
        except ValueError:
            print("Train-search endpoint returned invalid JSON.")
            print("Response body:", response.text[:500])
            return []

        if not isinstance(data, dict):
            print("Unexpected train-search response format.")
            return []

        train_list = (
            data.get("trainLegs")
            or data.get("trains")
            or data.get("seferListesi")
        )
        if train_list is None and isinstance(data.get("data"), dict):
            nested = data["data"]
            train_list = (
                nested.get("trainLegs")
                or nested.get("trains")
                or nested.get("seferListesi")
            )
        if not isinstance(train_list, list) or not train_list:
            print("No trains or fares returned for this route.")
            print("Response keys:", list(data.keys())[:30])
            return []

        all_prices = []
        for train in train_list:
            if isinstance(train, dict):
                all_prices.extend(extract_prices(train))
        if not all_prices:
            print("Train data returned, but no recognized prices found.")
            if isinstance(train_list[0], dict):
                print("First train keys:", list(train_list[0].keys())[:30])
            return []

        minimum_price = min(all_prices)
        result = {
            "product_name": f"Train ticket: {departure_name} -> {arrival_name}",
            "price": round(minimum_price, 2),
            "category_number": CATEGORY_NUMBER,
            "sub_category_number": SUB_CATEGORY_NUMBER,
        }
        print(f"Minimum price: {minimum_price:.2f} TL")
        return [result]
    except requests.Timeout:
        print("Train-search request timed out.")
        return []
    except requests.RequestException as error:
        print(f"Train-search request failed: {error}")
        return []


def save_results(results):
    if not results:
        print("No prices collected; no CSV was written.")
        return
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = OUTPUT_DIR / f"tcdd_trains_{timestamp}.csv"
    with filename.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved {len(results)} records.")
    print(f"Output file: {filename}")


def main():
    print("=" * 55)
    print("TCDD TRAIN TICKET PRICE SCRAPER")
    print("=" * 55)

    missing = []
    if not AUTH_TOKEN:
        missing.append("Authorization")
    if not XSRF_TOKEN:
        missing.append("XSRF")
    if not COOKIE:
        missing.append("Cookie")
    if not CAPTCHA_SESSION:
        missing.append("captcha-session")
    if missing:
        print("Missing environment variables:", ", ".join(missing))
        print("Set them in this PowerShell session, then rerun.")
        return

    stations = fetch_stations()
    if not stations:
        print("No stations loaded. Cannot continue.")
        return

    routes = build_routes(stations)
    if not routes:
        print("No valid station pairs were found.")
        return
    if MAX_ROUTES is not None and MAX_ROUTES > 0:
        routes = routes[:MAX_ROUTES]
    print(f"Routes selected for testing: {len(routes)}")

    departure_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    results = []
    for index, route in enumerate(routes, start=1):
        print(f"\nRoute {index}/{len(routes)}")
        route_results = search_route(route, departure_date)
        if route_results is None:
            print("Scraping stopped because access was rejected.")
            break
        results.extend(route_results)
        if index < len(routes):
            time.sleep(REQUEST_DELAY)

    save_results(results)
    print("Scraping process finished.")


if __name__ == "__main__":
    main()