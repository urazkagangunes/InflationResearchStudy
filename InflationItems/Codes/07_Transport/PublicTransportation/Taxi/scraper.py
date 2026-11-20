import requests
from bs4 import BeautifulSoup
import csv
import time
import datetime
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from route_output import bound_requests, parse_route_table, save, write_diagnostics

BASE_URL = "https://application2.ibb.gov.tr/tulasim/ucrettarife.aspx?ARACTUR=1"

session = bound_requests(requests.Session())
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ...",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
})

def get_hidden_fields(soup):
    return {tag["name"]: tag.get("value", "")
            for tag in soup.find_all("input", type="hidden")}

def fetch_page_with_vehicle_type(vehicle_type):
    if vehicle_type == "MİNİBÜS":
        resp = session.get(BASE_URL)
    else:
        resp = session.get(BASE_URL)
        soup = BeautifulSoup(resp.text, "html.parser")
        hidden = get_hidden_fields(soup)

        post_data = hidden.copy()
        post_data["__EVENTTARGET"] = "CarTypeSelect"
        post_data["__EVENTARGUMENT"] = ""
        post_data["CarTypeSelect"] = vehicle_type

        headers = {}
        if "__ASYNCPOST" in hidden:
            post_data["__ASYNCPOST"] = "true"
            headers["X-MicrosoftAjax"] = "Delta=true"

        resp = session.post(BASE_URL, data=post_data, headers=headers)

    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    hidden = get_hidden_fields(soup)
    return soup, hidden

def scrape_routes(soup, hidden, vehicle_type, unpublished_routes):

    dropdown = soup.find("select", {"name": lambda n: n and "UcretSelect" in n})
    if not dropdown:
        for s in soup.find_all("select"):
            if any(o.get("value", "").strip().isdigit() for o in s.find_all("option")):
                dropdown = s
                break
    if not dropdown:
        raise ValueError("Route dropdown not found.")
    dropdown_name = dropdown["name"]
    options = dropdown.find_all("option")

    submit_name = "Search"
    submit_value = "Arama"

    all_prices = []

    for opt in options:
        opt_val = opt.get("value", "").strip()
        opt_text = opt.get_text(strip=True)

        if not opt_val or opt_text.lower() in ["seçiniz", "seçiniz...", "lütfen seçiniz"]:
            continue

        print(f"  [{vehicle_type}] Processing route: {opt_text} (value={opt_val})")

        post_data = hidden.copy()
        post_data[dropdown_name] = opt_val
        post_data[submit_name] = submit_value
        post_data["__EVENTTARGET"] = ""
        post_data["__EVENTARGUMENT"] = ""

        headers = {}
        if "__ASYNCPOST" in hidden:
            post_data["__ASYNCPOST"] = "true"
            headers["X-MicrosoftAjax"] = "Delta=true"

        resp = session.post(BASE_URL, data=post_data, headers=headers)
        resp.raise_for_status()
        soup_resp = BeautifulSoup(resp.text, "html.parser")
        hidden = get_hidden_fields(soup_resp)

        table = soup_resp.find("table", {"id": lambda x: x and "GridView1" in x})
        if not table:
            tables = soup_resp.find_all("table")
            for t in tables:
                rows = t.find_all("tr")
                if len(rows) > 2 and all(len(row.find_all("td")) >= 2 for row in rows if row.find("td")):
                    table = t
                    break

        if not table:
            raise ValueError(f"No price table for {opt_text}; incomplete collection")

        all_prices.extend(parse_route_table(table, opt_text, "Taxi", unpublished_routes=unpublished_routes))

        time.sleep(0.5)

    return all_prices
all_rows = []
unpublished_routes = []

soup, hidden = fetch_page_with_vehicle_type("TAKSİ DOLMUŞ")
taxi_data = scrape_routes(soup, hidden, "TAKSİ DOLMUŞ", unpublished_routes)
all_rows.extend(taxi_data)

if not all_rows:
    write_diagnostics("Taxi", 0, unpublished_routes)
    raise ValueError("No prices collected")
save([dict(product_name=name, price=price) for name, price in all_rows], "Taxi",
     unpublished_routes=unpublished_routes)
if unpublished_routes:
    raise SystemExit(1)  # Valid published fares exist, but route coverage is partial.
