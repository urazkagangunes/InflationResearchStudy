"""Parsers for provider-published tariffs and public live cargo quotes.

No observed prices are embedded here. Annual tariff pages must explicitly name
the collection year; fuel dates must match today. Cargo requests reproduce the
public price calculator without submitting an order or personal information.
"""
from __future__ import annotations

import json
import re
import unicodedata
from decimal import Decimal, ROUND_HALF_UP

from bs4 import BeautifulSoup

from common import clean, money, row

PETROL_PRICES = "https://www.petrolofisi.com.tr/akaryakit-fiyatlari"
PETROL_HOME = "https://www.petrolofisi.com.tr/"
DRIVING = "https://www.isikpsikoteknik.com/kurs-ucretleri"
INSPECTION = "https://www.tuvturk.com.tr/hizmetlerimiz/muayene-hizmetleri/arac-muayene-fiyatlari"
CARGO_PAGE = "https://www.yurticikargo.com/tr/online-servisler/fiyat-hesapla"
CARGO_GEO = "https://www.yurticikargo.com/service/geodistricts"
CARGO_QUOTE = "https://www.yurticikargo.com/service/postpricing?language=tr"


def petrol_ofisi(client, day):
    home = BeautifulSoup(client.fetch(PETROL_HOME, name="homepage.html"), "html.parser")
    date_match = re.search(r"(\d{2}\.\d{2}\.\d{4})\s+akaryakıt litre fiyatlarını", home.get_text(" ", strip=True))
    if not date_match or date_match[1] != day.strftime("%d.%m.%Y"):
        raise ValueError("Petrol Ofisi's advertised fuel-price date is absent or not today")
    page = BeautifulSoup(client.fetch(PETROL_PRICES, name="prices.html"), "html.parser")
    table = page.select_one("table.table-prices")
    if not table:
        raise ValueError("Fuel table missing")
    headers = [clean(x.get_text()) for x in table.select("thead th")]
    required = {"V/Max Diesel": "0722101", "V/Max Kurşunsuz 95": "0722201"}
    if not set(required).issubset(headers):
        raise ValueError("Fuel table columns changed")
    rows = []
    provinces = set()
    for tr in table.select("tbody tr"):
        cells = tr.find_all("td", recursive=False)
        if len(cells) != len(headers):
            raise ValueError("Fuel table row width changed")
        city = clean(cells[0].get_text())
        if not city or city in provinces:
            raise ValueError("Fuel table has an empty or repeated city")
        provinces.add(city)
        for label, code in required.items():
            cell = cells[headers.index(label)]
            gross = cell.select_one("span.with-tax")
            net = cell.select_one("span.without-tax")
            if gross is None or net is None or "TL/LT" not in cell.get_text():
                raise ValueError("Fuel VAT/unit selectors changed")
            price, base = money(gross.get_text()), money(net.get_text())
            if abs(price - base * Decimal("1.20")) > Decimal("0.02"):
                raise ValueError("Fuel gross/net VAT consistency failed")
            rows.append(row(f"Petrol Ofisi | {city} | {label} | 1 litre | KDV dahil", price, code))
    if len(provinces) < 70 or len(provinces) > 100:
        raise ValueError(f"Unexpected province coverage: {len(provinces)}")
    return rows, {"source": PETROL_PRICES, "published_price_date": day.isoformat(),
                  "province_groups": len(provinces), "price_basis": "Provider advertised provincial price; TRY/litre, VAT included"}


def isik_driving(client, day):
    page = BeautifulSoup(client.fetch(DRIVING, name="course-prices.html"), "html.parser")
    text = page.get_text(" ", strip=True)
    year_phrase = f"{day.year} yılı KDV dahil güncel Kurs Ücretleridir"
    if year_phrase not in text:
        raise ValueError("Driving course's explicit current-year VAT-inclusive validity statement missing")
    table = next((x for x in page.select("table") if x.caption and "MOTORLU TAŞIT" in x.caption.get_text()), None)
    if table is None or str(day.year) not in table.caption.get_text():
        raise ValueError("Current-year driving-course table missing")
    expected = {"A1 Sınıfı", "A2 Sınıfı", "A Sınıfı", "B Sınıfı", "B Otomatik Sınıfı", "B Engelli Sınıfı"}
    rows = []
    observed = set()
    for tr in table.select("tbody tr"):
        cells = [clean(x.get_text()) for x in tr.find_all("td")]
        if len(cells) != 3:
            raise ValueError("Driving course row width changed")
        existing, requested, price = cells
        # Household initial motorcycle/car licences; no commercial licence,
        # penalty training, exam fee, card charge or estimated total expense.
        if not existing and requested in expected:
            observed.add(requested)
            rows.append(row(f"Işık Sürücü Kursu | Sivas | İlk ehliyet {requested} | Kurs ücreti | KDV dahil; sınav ve harçlar hariç", money(price, turkish=True), "0724302"))
    if observed != expected:
        raise ValueError(f"Initial licence course coverage changed: {observed}")
    return rows, {"source": DRIVING, "validity_year": day.year,
                  "price_basis": "Provider's current-year course-only fee; VAT included; exam, licence tax and card excluded", "locality": "Sivas"}


def next_payloads(page):
    """Read inert Next.js page data with JSON only; never evaluate JavaScript."""
    payloads = []
    for script in page.find_all("script"):
        text = script.get_text()
        if not text.startswith("self.__next_f.push("):
            continue
        outer = json.loads(text[len("self.__next_f.push("):-1])
        if len(outer) < 2 or not isinstance(outer[1], str):
            continue
        for line in outer[1].splitlines():
            match = re.match(r"^[0-9a-f]+:(\[.*)$", line)
            if match:
                try:
                    payloads.append(json.loads(match[1]))
                except json.JSONDecodeError:
                    continue
    return payloads


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def tuv_turk(client, day):
    page = BeautifulSoup(client.fetch(INSPECTION, name="inspection-prices.html"), "html.parser")
    payloads = next_payloads(page)
    panels = [obj for obj in walk(payloads) if obj.get("key") == "inspection" and obj.get("childs")]
    if len(panels) != 1:
        raise ValueError("TÜVTÜRK inspection data panel missing or ambiguous")
    panel = panels[0]
    titles = [x.get("text") for x in panel.get("componentDetails", []) if x.get("key") == "title"]
    if titles != [f"{day.year} Araç Muayene Fiyatları"]:
        raise ValueError(f"TÜVTÜRK tariff is not explicitly for this year: {titles}")
    serialized = json.dumps(panel, ensure_ascii=False)
    if "fiyatlara KDV dahildir" not in serialized:
        raise ValueError("TÜVTÜRK VAT-inclusive statement missing")
    table = next(x for x in panel["childs"] if x.get("key") == "table")
    title_group = next(x for x in table["childs"] if x.get("key") == "titles")
    column_names = []
    for title in title_group["childs"]:
        column_names.append(next(x.get("text") for x in title["componentDetails"] if x.get("key") == "title"))
    if len(column_names) != 4 or not all(column_names[1:]):
        raise ValueError("TÜVTÜRK vehicle columns changed")
    content_group = next(x for x in table["childs"] if x.get("key") == "contents")
    rows, services = [], set()
    for entry in content_group["childs"]:
        cells = [x.get("text") for x in entry["componentDetails"] if x.get("key") == "Column"]
        if len(cells) != len(column_names):
            raise ValueError("TÜVTÜRK table width changed")
        service = cells[0]
        if service not in {"Araç Muayenesi", "Egzoz Gazı Emisyon Ölçümü"}:
            continue
        services.add(service)
        for group, price in zip(column_names[1:], cells[1:]):
            if price == "-":
                continue
            rows.append(row(f"TÜVTÜRK | {service} | {group} | KDV dahil; gecikme ve kart hizmet bedeli hariç", money(price, turkish=True), "0724304"))
    if services != {"Araç Muayenesi", "Egzoz Gazı Emisyon Ölçümü"} or len(rows) < 4:
        raise ValueError("Incomplete inspection/emission tariff")
    return rows, {"source": INSPECTION, "validity_year": day.year,
                  "price_basis": "Published annual inspection/emission tariff; VAT included; no overdue or bank-card service surcharge", "vehicle_groups": column_names[1:]}


def normalized(value):
    value = value.replace("ı", "i").replace("İ", "I").casefold()
    return "".join(c for c in unicodedata.normalize("NFKD", value) if not unicodedata.combining(c))


def yurtici_cargo(client, day):
    page = BeautifulSoup(client.fetch(CARGO_PAGE, name="calculator.html"), "html.parser")
    text = page.get_text(" ", strip=True)
    if "posta hizmet bedeli (%2,35) dahildir" not in text or "KDV" not in text:
        raise ValueError("Cargo calculator's tax/postal contribution statement changed")
    places = [("Ankara", "Çankaya"), ("İstanbul", "Kadıköy"), ("İzmir", "Konak")]
    resolved = []
    for index, (city, county) in enumerate(places):
        raw = client.fetch(CARGO_GEO, name=f"district-{index}.json", params={"address": f"{city} {county}", "count": 20, "excludeCyprus": "true", "language": "tr"})
        matches = [x for x in json.loads(raw) if normalized(x.get("CityName", "")) == normalized(city) and normalized(x.get("CountyName", "")) == normalized(county)]
        ids = {(x["CityId"], x["CountyId"]) for x in matches}
        if len(ids) != 1:
            raise ValueError(f"Cargo city/county lookup ambiguous for {city}/{county}")
        resolved.append((*next(iter(ids)), f"{city}/{county}"))
    rows, quotes = [], []
    # A small stable consumer parcel basket. Dimensions are fixed at 10 cm per
    # edge (1/3 desi), so actual weight determines chargeable weight.
    for origin_index, destination_index in [(0, 1), (1, 2), (2, 0)]:
        origin, destination = resolved[origin_index], resolved[destination_index]
        for weight in (1, 5):
            model = {"SourceCityId": origin[0], "SourceCountyId": origin[1], "DestinationCityId": destination[0], "DestinationCountyId": destination[1], "TotalKgds": weight, "ShipmentType": 2, "TotalCount": 1}
            package = {"Width": 10, "Height": 10, "Length": 10, "Weight": weight, "Desi": "0.3333333333333333", "Kg": weight, "Kgds": weight, "Count": 1}
            model.update({f"CampaignPackageRequest[0][{k}]": v for k, v in package.items()})
            name = f"quote-{origin_index}-{destination_index}-{weight}kg.json"
            reply = json.loads(client.fetch(CARGO_QUOTE, name=name, method="POST", data=model,
                                           headers={"Referer": CARGO_PAGE, "X-Requested-With": "XMLHttpRequest"}), parse_float=Decimal)
            if not isinstance(reply, list):
                raise ValueError(f"Cargo quote returned an error: {reply}")
            offers = [x for x in reply if x.get("IsValid") is True and x.get("ProductName") == "STANDART"]
            if len(offers) != 1:
                raise ValueError("A single valid STANDART cargo offer was not returned")
            offer = offers[0]
            selected = [x for x in offer["ComplementaryProducts"] if x.get("IsSelected") is True]
            service_names = [x["Name"] for x in selected]
            if len(selected) != 2 or set(service_names) != {"ADRES ALIM", "ADRES TESLİM"}:
                raise ValueError(f"Cargo default service selection changed: {service_names}")
            subtotal = money(offer["ProductPrice"]) + sum((money(x["Price"]) for x in selected), Decimal(0))
            if subtotal != money(offer["TotalPrice"]):
                raise ValueError("Cargo subtotal does not match selected services")
            vat = money(offer["ProductVat"]) + sum((money(x["Vat"]) for x in selected), Decimal(0))
            rate = Decimal(str(offer["TaxRate"]))
            if not 0 < rate < 1 or abs(vat - subtotal * rate) > Decimal("0.01"):
                raise ValueError("Cargo VAT consistency failed")
            # Same sum as the provider's productTotalCalculate(); list price,
            # not the discounted internet/campaign alternative.
            total = (subtotal + vat).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            rows.append(row(f"Yurtiçi Kargo | STANDART | {origin[2]} -> {destination[2]} | 1 paket {weight} kg 10x10x10 cm | Adresten alım ve adrese teslim | Liste fiyatı; KDV ve posta hizmet bedeli dahil", total, "0741201"))
            quotes.append({"response_file": name, "origin": origin[2], "destination": destination[2], "weight_kg": weight, "dimensions_cm": [10, 10, 10], "selected_services": service_names, "subtotal_try": str(subtotal), "vat_try": str(vat), "total_try": str(total)})
    return rows, {"source": CARGO_PAGE, "quote_observation_date": day.isoformat(), "quotes": quotes,
                  "price_basis": "Live public calculator STANDART list price; pickup and delivery, VAT and postal contribution included; no internet campaign discount"}


SOURCES = {
    "PetrolOfisi": ("petrolofisi", petrol_ofisi),
    "IsikSurucu": ("isik_surucu", isik_driving),
    "TUVTURK": ("tuvturk", tuv_turk),
    "YurticiKargo": ("yurtici_kargo", yurtici_cargo),
}
