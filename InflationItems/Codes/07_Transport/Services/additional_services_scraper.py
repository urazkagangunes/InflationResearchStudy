"""Collect published provider tariffs; no estimated, cached or fabricated quotes."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import time

import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE.parents[2] / "Datas" / "07_Transport"
TSI = timezone(timedelta(hours=3))
FIELDS = ["product_name", "price", "category_number", "sub_category_number"]
SOURCES = {
    "ikea": ("https://www.ikea.com.tr/nakliye-hizmeti", "Services/IKEA", "ikea_delivery", "0749201"),
    "etas": ("https://www.etasnakliyat.com/nakliyat-fiyatlari/", "Services/EtasNakliyat", "etas_moving", "0749101"),
    "metro": ("https://online.metroturizm.com.tr/BuyTicket.aspx", "PublicTransportation/IntercityBus/MetroTurizm", "metro_bus", "0732104"),
}


def money(value: str) -> Decimal:
    cleaned = re.sub(r"[^0-9,.]", "", value)
    if not cleaned:
        raise ValueError(f"Missing numeric amount: {value!r}")
    return Decimal(cleaned.replace(".", "").replace(",", "."))


def text(soup: BeautifulSoup) -> str:
    return re.sub(r"\s+", " ", soup.get_text(" ", strip=True))


def parse_ikea(html: str) -> tuple[list[tuple[str, Decimal]], dict]:
    """Price a fixed TRY10,000 ordinary furniture basket from live tariff rules."""
    soup = BeautifulSoup(html, "html.parser")
    content = text(soup)
    # Anchor on prose unique to the tariff, avoiding navigation and special sofa fees.
    start = content.index("Mağazaya yakın bölgelerde toplam ürün bedelinin")
    end = content.index("Koltuk ve Kanepelere Özel", start)
    main = content[start:end]
    # The website's marked-up 'minimum' currently becomes 'm inimum'.
    rule_re = r"toplam ürün bedelinin\s*%(\d+(?:[,.]\d+)?)\s*.*?m\s*inimum nakliye bedeli\s*([\d.,]+)\s*TL"
    rules = re.findall(rule_re, main, re.I)
    pickup_start = content.index("Toplam ürün bedelinin", content.index("Koltuk ve kanepelere özel nakliye hizmeti fiyatları"))
    pickup_end = content.index("Hizmet Detayları", pickup_start)
    pickup = re.findall(rule_re, content[pickup_start:pickup_end], re.I)
    if len(rules) != 4 or len(pickup) != 2:
        raise ValueError(f"IKEA tariff changed: expected 4 store + 2 pickup rules; found {len(rules)}+{len(pickup)}")
    labels = [
        "Mağaza; şehir içi; mağazaya yakın (70 km'ye kadar)",
        "Mağaza; şehir içi; mağazaya uzak (70 km ve üstü)",
        "Mağaza; şehir dışı; 150 km'ye kadar",
        "Mağaza; şehir dışı; 150 km ve üstü",
        "Sipariş ve teslim noktası; şehir içi",
        "Sipariş ve teslim noktası; şehir dışı",
    ]
    basket = Decimal("10000")
    rows, evidence = [], []
    for label, (percent_text, minimum_text) in zip(labels, rules + pickup):
        percent = Decimal(percent_text.replace(",", "."))
        minimum = money(minimum_text)
        if not (0 < percent < 100 and 0 < minimum < 100000):
            raise ValueError("Implausible IKEA tariff rule")
        price = max(basket * percent / 100, minimum)
        name = f"IKEA nakliye; {label}; normal mobilya sepeti 10000 TL; yayımlanan tarife"
        rows.append((name, price))
        evidence.append({"condition": label, "basket_try": str(basket), "percentage": str(percent), "minimum_try": str(minimum), "delivery_try": str(price)})
    return rows, {"price_basis": "published_provider_tariff_calculated_for_fixed_basket", "rules": evidence, "limitations": "Ordinary eligible furniture only; excludes glass/fragile/clearance packaging fees and special sofa tariff. No purchase or quote request is made. Tariff update date is not published."}


def parse_etas(html: str) -> tuple[list[tuple[str, Decimal]], dict]:
    """Collect one unambiguous provider tariff series, never estimator/range values."""
    soup = BeautifulSoup(html, "html.parser")
    content = text(soup)
    # The district table includes different service definitions. Keep only the
    # explicit full apartment packages, not piece goods or external lift rental.
    tables = [t for t in soup.select("table") if "Daire toplama+sökme+kurma+taşıma fiyatı" in text(t)]
    if len(tables) != 1:
        raise ValueError("ETAŞ apartment package table missing or ambiguous")
    rows = []
    for tr in tables[0].select("tr"):
        cells = tr.find_all(["th", "td"])
        if len(cells) != 2:
            raise ValueError("ETAŞ package table shape changed")
        label, price_text = (text(cell) for cell in cells)
        if not re.fullmatch(r"[123]\+1 Daire toplama\+sökme\+kurma\+taşıma fiyatı", label):
            raise ValueError(f"Unexpected moving package: {label}")
        if "₺" not in price_text or re.search(r"\d\s*[–-]\s*\d", price_text):
            raise ValueError("ETAŞ price is not a single published TL amount")
        rows.append((f"ETAŞ Nakliyat; İstanbul içi; {label}; yayımlanan paket fiyatı; kesin keşif teklifi değil", money(price_text)))
    if len(rows) != 3:
        raise ValueError(f"Expected 3 apartment packages; found {len(rows)}")
    dates = re.findall(r"Güncellenme Tarihi\s*:\s*(\d{2}/\d{2}/\d{4})", content)
    return rows, {"price_basis": "published_provider_package_tariff", "page_reported_update_dates": dates, "limitations": "Published Istanbul apartment packages, not a new binding quote. Detailed scope, VAT and quote availability are not verified. Adjacent district table has a separate publication date; none is asserted for these three packages. Excludes website percentage discount requiring contact, calculator estimates, district-specific and lift-only charges."}


PARSERS = {"ikea": parse_ikea, "etas": parse_etas}


def parse_metro_trips(html: str, journey_date: str, departure: str, destination: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    date_field = soup.select_one("#hdnDateConfirm")
    if date_field is None or date_field.get("value") != journey_date:
        raise ValueError("Metro search did not confirm the requested journey date")
    keys = ["SEFERDATE", "SEFERNO", "COMPANYCODE", "SIRANO1", "SIRANO2", "BUSTYPE", "BUSDESCRIPTIONID", "BEGINID", "ENDID", "BEGINARAYOLID", "ENDARAYOLID", "GUZERGAH", "STOPHOUR", "ENDHOUR", "INTPRICE", "INDIRIMLIFIYAT", "FIYAT", "CARDPRICE", "SATILABLE"]
    trips = []
    seen = {}
    for tr in soup.select("tr[id^=gridLine]"):
        cells = tr.find_all("td", recursive=False)
        if len(cells) == 1 and cells[0].has_attr("colspan"):
            continue
        if len(cells) != 11:
            raise ValueError("Metro journey table shape changed")
        call = cells[1].get("onclick", "")
        if not call.startswith("Step3("):
            continue
        values = re.findall(r"'([^']*)'", call)
        if len(values) != len(keys):
            raise ValueError("Metro journey parameters changed")
        trip = dict(zip(keys, values))
        # The site also appends departures on the following midnight. Never
        # mistake them for the requested day, or alternative nearby stops.
        if trip["SEFERDATE"] != journey_date or trip["SATILABLE"] != "22":
            continue
        if text(cells[2]) != departure or text(cells[4]) != destination:
            continue
        if not re.fullmatch(r"\d{2}:\d{2}", trip["STOPHOUR"]):
            raise ValueError("Invalid Metro departure time")
        identity = (trip["SEFERNO"], trip["STOPHOUR"], trip["BEGINID"], trip["ENDID"])
        if identity in seen:
            if seen[identity] != trip:
                raise ValueError("Conflicting repeated Metro journey")
            continue
        seen[identity] = trip
        trips.append(trip)
    return sorted(trips, key=lambda item: (item["STOPHOUR"], item["SEFERNO"]))


def parse_available_metro_seats(html: str) -> list[Decimal]:
    soup = BeautifulSoup(html, "html.parser")
    if "Koltuğunuzu Seçin" not in text(soup):
        raise ValueError("Metro seat map missing")
    prices = []
    for seat in soup.select(".seatNormal[onclick]"):
        match = re.fullmatch(r"selectSeat\(\d+,\d+,false,([0-9]+(?:\.[0-9]+)?)\)", seat["onclick"].strip())
        if not match:
            raise ValueError("Metro available-seat price format changed")
        amount = Decimal(match.group(1))
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Invalid Metro available-seat fare")
        prices.append(amount)
    return prices


def fetch_metro(ev: Path, observed: datetime, config_path: Path | None = None) -> tuple[list[tuple[str, Decimal]], dict]:
    config_path = config_path or HERE.parent / "PublicTransportation" / "IntercityBus" / "quote_config.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if config["journey_offset_days"] != 1 or config["adult_count"] != 1:
        raise ValueError("This series is defined for tomorrow and one adult")
    cohort = config["metro_bus"]
    day = observed.date() + timedelta(days=1)
    formatted_day = day.strftime("%d.%m.%Y")
    session = requests.Session()
    response = session.get(SOURCES["metro"][0], timeout=(15, 45))
    response.raise_for_status()
    (ev / "booking_form.html").write_bytes(response.content)
    observations, journey_evidence, route_coverage = [], [], []
    for destination in cohort["destinations"]:
        code = destination["code"]
        query = {"affiliateCode": "", "Page": "getTrips", "isacikbilet": "false", "bothway": "false", "departure": cohort["departure"], "destination": code, "date": formatted_day, "returndate": (day + timedelta(days=1)).strftime("%d.%m.%Y")}
        result = session.get("https://online.metroturizm.com.tr/AjaxHelper.aspx", params=query, timeout=(15, 45))
        (ev / f"{code}_trips.html").write_bytes(result.content)
        result.raise_for_status()
        trips = parse_metro_trips(result.text, formatted_day, cohort["departure"], code)
        candidates = [item for item in trips if cohort["earliest_departure"] <= item["STOPHOUR"] < cohort["latest_departure"]]
        collected = 0
        checked = []
        for trip in candidates[:cohort["max_seat_maps_per_route"]]:
            time.sleep(0.4)
            query = {key: value for key, value in trip.items() if key != "SATILABLE"}
            query.update({"Page": "getBusSchema", "isReturn": "false", "isBothWay": "false", "From": cohort["departure"], "Destination": code})
            seats = session.get("https://online.metroturizm.com.tr/AjaxHelper.aspx", params=query, timeout=(15, 45))
            (ev / f"{code}_{trip['SEFERNO']}_seats.html").write_bytes(seats.content)
            seats.raise_for_status()
            seat_prices = parse_available_metro_seats(seats.text)
            checked.append({"trip_number": trip["SEFERNO"], "departure_time": trip["STOPHOUR"],
                            "available_seats": len(seat_prices), "response_file": f"{code}_{trip['SEFERNO']}_seats.html",
                            "sha256": hashlib.sha256(seats.content).hexdigest()})
            if not seat_prices:
                continue
            fare = min(seat_prices)
            name = f"Metro Turizm; {cohort['departure_label']} - {destination['label']}; hareket +{(day - observed.date()).days} gün {trip['STOPHOUR']}; 1 yetişkin tek yön; {trip['BUSTYPE']}; sefer {trip['SEFERNO']}; uygun boş koltuk fiyatı"
            observations.append((name, fare))
            chosen = {"route": f"{cohort['departure']} - {code}", "journey_date": day.isoformat(), "departure_time": trip["STOPHOUR"], "trip_number": trip["SEFERNO"], "bus_class": trip["BUSTYPE"], "available_seats": len(seat_prices), "lowest_available_seat_price_try": str(fare), "trip_response_sha256": hashlib.sha256(result.content).hexdigest(), "seat_response_sha256": hashlib.sha256(seats.content).hexdigest()}
            journey_evidence.append(chosen)
            collected += 1
        route_coverage.append({"destination": code, "candidate_departures": len(candidates),
                               "seat_maps_checked": len(checked), "published_departures": collected,
                               "capped": len(candidates) > cohort["max_seat_maps_per_route"], "checks": checked})
        if not collected:
            raise ValueError(f"No verified available Metro departure in cohort: {code} {day.isoformat()}; checked at most {cohort['max_seat_maps_per_route']} seat maps")
    return observations, {"price_basis": "live_next_day_bus_search_and_available_seat_map", "cohort": config,
        "journeys": journey_evidence, "route_coverage": route_coverage,
        "sample_version": "2026-12-09", "partial": any(r["capped"] for r in route_coverage),
        "limitations": "Each available next-day departure, chronologically up to the configured seat-map budget per route. Cheapest selectable regular adult seat per departure, no membership discount or seat reservation. Time, class and trip number remain distinct identities. Availability can change before checkout."}


def collect(source: str, output_root: Path, evidence_root: Path, observed: datetime, config_path: Path | None = None) -> dict:
    url, folder, prefix, code = SOURCES[source]
    ev = evidence_root / source
    ev.mkdir(parents=True, exist_ok=True)
    meta = {"source": source, "url": url, "observed_at": observed.isoformat(), "category_number": "07", "sub_category_number": code, "status": "failed"}
    try:
        if source == "metro":
            rows, detail = fetch_metro(ev, observed, config_path)
        else:
            response = requests.get(url, timeout=(15, 45), headers={"User-Agent": "InflationResearchStudy/1.0 (+daily public tariff collection)"})
            meta.update({"http_status": response.status_code, "resolved_url": response.url, "sha256": hashlib.sha256(response.content).hexdigest()})
            (ev / "response.html").write_bytes(response.content)
            response.raise_for_status()
            html = response.content.decode(response.encoding or "utf-8")
            rows, detail = PARSERS[source](html)
        if not rows or len({name for name, _ in rows}) != len(rows):
            raise ValueError("Empty or duplicate observations")
        if any(not amount.is_finite() or amount <= 0 for _, amount in rows):
            raise ValueError("Invalid price")
        target = output_root / folder / f"{prefix}_{observed.date().isoformat()}.csv"
        if datetime.now(TSI).date() != observed.date():
            raise ValueError("Collection crossed Istanbul midnight; rerun with the new observation date")
        target.parent.mkdir(parents=True, exist_ok=True)
        handle = io.StringIO(newline="")
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for name, amount in rows:
            writer.writerow(dict(zip(FIELDS, [name, f"{amount:.2f}", "07", code])))
        payload = handle.getvalue().encode("utf-8-sig")
        if target.exists():
            if target.read_bytes() != payload:
                raise FileExistsError(f"Refusing to overwrite a different same-day observation: {target}")
        else:
            pending = target.with_suffix(".csv.tmp")
            pending.write_bytes(payload)
            os.replace(pending, target)
        meta.update(detail)
        meta.update({"status": "partial" if detail.get("partial") else "ok", "rows": len(rows), "csv": str(target), "csv_sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
    except Exception as exc:
        meta["error"] = f"{type(exc).__name__}: {exc}"
    (ev / "result.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return meta


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", nargs="+", choices=["ikea", "etas"], default=["ikea", "etas"])
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT, help="Root of category07 Datas")
    parser.add_argument("--evidence-root", type=Path, default=Path.cwd() / "additional-services-evidence")
    args = parser.parse_args()
    observed = datetime.now(TSI)
    results = [collect(key, args.output_root, args.evidence_root, observed) for key in args.source]
    for result in results:
        print(json.dumps(result, ensure_ascii=False))
    return 0 if all(result["status"] == "ok" for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
