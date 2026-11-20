"""Observe one fixed public rental prequote; never book or provide personal data.

Price is the platform's pre-driver-information total, not a verified final
payment/tax invoice. VAT is not itemised or expressly confirmed by this quote.
"""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import io
import json
from pathlib import Path
import re
import time
from urllib.parse import urlencode

import requests
from bs4 import BeautifulSoup

TSI = timezone(timedelta(hours=3))
HERE = Path(__file__).resolve().parent
API = "https://cr-search.enuygun.com/api/v1/search"
DETAIL = "https://www.enuygun.com/arac-kiralama/detay/"
TERMS = "https://cr-core.enuygun.com/api/v1/rental-conditions/"
LOCATION = "istanbul-yenikapi"
PROVIDER = "windy-car"
OFFICE_ID = "535"
FIELDS = ["product_name", "price", "category_number", "sub_category_number"]


def now():
    return datetime.now(TSI)


def amount(value, *, allow_zero=False):
    text = str(value)
    if not re.fullmatch(r"\d+(?:\.\d+)?", text):
        raise ValueError(f"Non-numeric quote amount: {value!r}")
    result = Decimal(text)
    if not result.is_finite() or result < 0 or (not allow_zero and result == 0):
        raise ValueError("Invalid quote amount")
    return result


def validate_parameters(parameters, day):
    expected = {"pickUpLocation": LOCATION, "dropOffLocation": LOCATION,
                "pickUpDate": f"{day + timedelta(days=1)} 10:00:00",
                "dropOffDate": f"{day + timedelta(days=2)} 10:00:00", "driverAge": 30}
    if any(parameters.get(k) != v for k, v in expected.items()):
        raise ValueError("Provider did not echo the requested place, dates or driver age")
    if parameters.get("isMonthly") or parameters.get("isPastTimeSearch") or parameters.get("currency") != "TRY":
        raise ValueError("Unexpected rental search basis")
    stamp = datetime.strptime(parameters["requestTime"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=TSI)
    if stamp.date() != day or abs((now() - stamp).total_seconds()) > 900:
        raise ValueError("Rental response is not a fresh same-day search")


def target(offer):
    vehicle = offer.get("vehicle", {})
    return (offer.get("provider") == PROVIDER and vehicle.get("brand") == "Hyundai"
            and vehicle.get("name") == "i20" and vehicle.get("class") in {"Ekonomik", "economic"}
            and vehicle.get("fuel") == "Benzin" and vehicle.get("transmission") == "Otomatik")


def validate_offer(offer):
    if not target(offer) or offer.get("days") != 1:
        raise ValueError("The fixed economy vehicle/one-day offer changed")
    if offer.get("orderId") is not None or offer.get("status") != "INIT":
        raise ValueError("Expected an unbooked public prequote")
    if offer["location"]["slug"] != LOCATION or offer["dropOffLocation"]["slug"] != LOCATION:
        raise ValueError("The pickup/dropoff location changed")
    pickup, dropoff = offer["office"]["pickUp"], offer["office"]["dropOff"]
    if str(pickup["referenceId"]) != OFFICE_ID or str(dropoff["referenceId"]) != OFFICE_ID:
        raise ValueError("Fixed WindyCar Yenikapi office changed")
    if not pickup.get("address") or pickup["address"] != dropoff.get("address"):
        raise ValueError("Pickup and return offices differ")
    if offer["delivery"]["slug"] != "officeDelivery" or offer["dropOffDelivery"]["slug"] != "officeDelivery":
        raise ValueError("Offer is no longer collection and return at the office")
    if offer.get("minDriverAge", 999) > 30 or (offer.get("maxDriverAge") is not None and offer["maxDriverAge"] < 30):
        raise ValueError("Thirty-year-old driver no longer eligible")
    if offer.get("campaign") or offer.get("providerDiscount"):
        raise ValueError("Conditional campaign quote is not in this fixed basket")
    price = offer["price"]
    if price["currency"] != "TRY" or price.get("discountTotalPrice") or price.get("discountPrice"):
        raise ValueError("Unexpected currency or discount")
    total = amount(price["totalPrice"])
    if total != amount(price["chargePrice"]) + amount(price["officePrice"], allow_zero=True):
        raise ValueError("Charge-now plus office-payment amounts do not equal the quote total")
    if amount(price["dailyPrice"]) != total:
        raise ValueError("Daily and one-day totals differ")
    if amount(price.get("extraServicesServicePrice", 0), allow_zero=True) != 0 or offer.get("extraServices"):
        raise ValueError("Extra service was selected unexpectedly")
    breakdown = offer.get("breakdowns", [])
    if sum((amount(x["totalPrice"], allow_zero=True) for x in breakdown), Decimal(0)) != total:
        raise ValueError("Price breakdown does not reconcile with quote total")
    for x in breakdown:
        if x["currency"] != "TRY" or (x["type"] in {"drop", "extraServices"} and amount(x["totalPrice"], allow_zero=True) != 0):
            raise ValueError("One-way/extra service fee or non-TRY component appeared")
    if offer["provision"]["currency"] != "TRY":
        raise ValueError("Deposit currency changed")
    amount(offer["provision"]["price"])
    if not offer.get("limitedKm") or not offer.get("minDriverLicenceYear"):
        raise ValueError("Mileage or licence-age conditions missing")
    return total


def collect(output_root, evidence_root):
    day = now().date()
    folder = evidence_root / str(day) / "EnuygunWindyCar"
    folder.mkdir(parents=True, exist_ok=True)
    receipt = {"started_at": now().isoformat(), "observation_date": str(day), "requests": [],
               "price_basis": "public platform prequote before driver information/payment; tax component not separately disclosed or expressly confirmed",
               "vat_verified": False, "final_payment_quote": False,
               "limitations": "One fixed provider, office and vehicle class. No optional services, extra driver, fuel consumption or tolls. Deposit is a separate refundable/security amount. Provider eligibility/credit checks still apply. Not a completed transaction or guaranteed vehicle model."}
    session = requests.Session()
    session.headers.update({"User-Agent": "InflationResearchStudy/1.0 (academic price observation)",
                            "Origin": "https://www.enuygun.com", "Referer": "https://www.enuygun.com/"})

    def fetch(url, name, *, method="GET", payload=None):
        if receipt["requests"]:
            time.sleep(0.4)
        with session.request(method, url, json=payload, timeout=(10, 45), stream=True) as response:
            raw = bytearray()
            for chunk in response.iter_content(65536):
                raw.extend(chunk)
                if len(raw) > 5_000_000:
                    raise ValueError("Rental response exceeded 5 MB")
            content = bytes(raw)
            (folder / name).write_bytes(content)
            receipt["requests"].append({"url": response.url, "method": method, "payload": payload,
                                         "status": response.status_code, "file": name,
                                         "observed_at": now().isoformat(), "sha256": hashlib.sha256(content).hexdigest()})
            response.raise_for_status()
            return content

    try:
        payload = {"pickUpDate": str(day + timedelta(days=1)), "pickUpTime": "10:00",
                   "dropOffDate": str(day + timedelta(days=2)), "dropOffTime": "10:00",
                   "pickUpLocation": LOCATION, "dropOffLocation": LOCATION, "driverAge": "30",
                   "filters": {"sort": "recommended", "company": [PROVIDER]}, "campaigns": [],
                   "order": {}, "pagination": {"page": 1, "limit": 10}}
        # Let the ordinary public form supply its normal anonymous search
        # context. Direct API requests yield IDs the detail page does not accept.
        # No stealth plugins, challenge solvers, imported sessions or proxies.
        from playwright.sync_api import sync_playwright
        search_url = "https://www.enuygun.com/arac-kiralama/arama/?" + urlencode({
            key: value for key, value in payload.items()
            if key not in {"filters", "campaigns", "order", "pagination"}})
        with sync_playwright() as browser_api:
            browser = browser_api.chromium.launch(headless=True)
            try:
                page = browser.new_page(locale="tr-TR", timezone_id="Europe/Istanbul")
                with page.expect_response(lambda r: r.url.split("?")[0] == API, timeout=65000):
                    response = page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
                    if response is None or response.status >= 400:
                        raise ValueError("Rental search page unavailable; no challenge bypass attempted")
                with page.expect_response(lambda r: r.url.split("?")[0] == API, timeout=45000) as result:
                    page.get_by_test_id("car-rental-filter-windy-car-label").click(timeout=20000)
                response = result.value
                raw = response.body()
                if len(raw) > 5_000_000 or response.status != 200:
                    raise ValueError("Rental search response unavailable or too large")
                actual_payload = json.loads(response.request.post_data)
                if any(actual_payload.get(key) != value for key, value in payload.items()):
                    raise ValueError("Public rental form sent different search parameters")
                (folder / "search.json").write_bytes(raw)
                receipt["requests"].append({"url": API, "method": "POST", "payload": actual_payload,
                    "status": response.status, "file": "search.json", "observed_at": now().isoformat(),
                    "sha256": hashlib.sha256(raw).hexdigest(), "via": "unmodified public browser form", "search_url": search_url})
                search = json.loads(raw, parse_float=Decimal)
                offers = search.get("data", {}).get("reservations", [])
                matches = [index for index, offer in enumerate(offers) if target(offer)]
                if len(matches) != 1:
                    raise ValueError("Exactly one fixed Hyundai i20 quote is required before opening its details")
                # This only opens the quote/optional-service information page.
                # Stop before driver data, payment, order or allocation actions.
                page.get_by_test_id(f"rentNow_button-{matches[0]}").click(timeout=20000)
                page.wait_for_function("location.pathname.includes('/detay/') || document.body.innerText.includes('Seçimimle devam et')", timeout=15000)
                if "/detay/" not in page.url:
                    page.get_by_text("Seçimimle devam et", exact=True).click(timeout=15000)
                page.wait_for_url("**/detay/**", timeout=30000)
                page.wait_for_selector('[data-testid="reservation-row"]', timeout=20000)
                detail_markup = page.content().encode("utf-8")
                detail_url = page.url
                (folder / "detail.html").write_bytes(detail_markup)
                receipt["requests"].append({"url": detail_url, "method": "GET", "file": "detail.html",
                    "observed_at": now().isoformat(), "sha256": hashlib.sha256(detail_markup).hexdigest(),
                    "via": "rendered public quote detail; stopped before driver information"})
            finally:
                browser.close()
        if search.get("status") != "OK":
            raise ValueError("Rental search returned an error")
        data = search["data"]
        validate_parameters(data["searchParameters"], day)
        # One fixed office/provider currently has fewer than ten models. Do not
        # silently treat a partial first page as complete if this changes.
        if data["pagination"]["total"] > len(data["reservations"]):
            raise ValueError("Fixed-office result is now paginated; review the basket")
        candidates = [offer for offer in data["reservations"] if target(offer)]
        if len(candidates) != 1:
            raise ValueError(f"Expected exactly one fixed Hyundai i20 offer, got {len(candidates)}")
        original = candidates[0]
        search_total = validate_offer(original)
        soup = BeautifulSoup(detail_markup, "html.parser")
        script = soup.select_one("script#__NEXT_DATA__")
        if script is None:
            raise ValueError("Public rental detail data missing")
        props = json.loads(script.string, parse_float=Decimal)["props"]["pageProps"]
        if props.get("book") is not None or props.get("allocate") is not None:
            raise ValueError("Unexpected booking/allocation state")
        detail = props["reservation"]
        if not isinstance(detail, dict):
            raise ValueError("The public detail page did not accept this search quote")
        validate_parameters(detail["searchParameters"], day)
        offer = detail["reservation"]
        if offer["referenceId"] != original["referenceId"]:
            raise ValueError("Detail response refers to a different car offer")
        total = validate_offer(offer)
        if total != search_total:
            raise ValueError("Search price changed at the detail step; rerun for one consistent observation")
        if "Kartınızdan çekilecek tutar" not in soup.get_text(" ", strip=True):
            raise ValueError("Detail page no longer identifies the prepayment total")
        terms_url = TERMS + data["requestId"] + "/" + original["referenceId"]
        terms = json.loads(fetch(terms_url, "conditions.json"))
        if terms.get("status") != "OK" or not terms.get("data"):
            raise ValueError("Current provider rental conditions could not be retrieved")
        if now().date() != day:
            raise ValueError("Istanbul date changed during the run")
        deposit = amount(offer["provision"]["price"])
        service = amount(offer["price"].get("service", 0), allow_zero=True)
        name = (f"Enuygun / Windy Car | İstanbul Yenikapı aynı ofisten alım-iade | Hyundai i20 veya benzeri; ekonomik; benzin; otomatik | "
                f"{payload['pickUpDate']} 10:00 - {payload['dropOffDate']} 10:00; 1 gün; sürücü 30 yaş; ek sürücü yok | "
                f"{offer['limitedKm']} km; en az {offer['minDriverLicenceYear']} yıl ehliyet; depozito {deposit} TL hariç | "
                "Ek hizmet seçilmemiş ön teklif toplamı; KDV ayrımı açıklanmıyor")
        product = dict(zip(FIELDS, [name, str(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), "07", "0724401"]))
        buffer = io.StringIO(newline="")
        writer = csv.DictWriter(buffer, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerow(product)
        content = buffer.getvalue().encode("utf-8-sig")
        path = output_root / "VehicleRental" / "EnuygunWindyCar" / f"enuygun_windycar_{day}.csv"
        if path.exists() and path.read_bytes() != content:
            raise FileExistsError("Refusing to replace a different same-day rental observation")
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix(".csv.tmp")
        temporary.write_bytes(content)
        temporary.replace(path)
        receipt.update(status="ok", rows=1, output=str(path), output_sha256=hashlib.sha256(content).hexdigest(),
                       total_try=str(total), service_fee_try=str(service), deposit_try=str(deposit),
                       provider_internal_cache=detail["searchParameters"].get("cache"),
                       quote_search_parameters=detail["searchParameters"], vehicle=offer["vehicle"],
                       office=offer["office"], conditions=offer["details"], breakdowns=offer["breakdowns"])
        print(f"EnuygunWindyCar: OK 1 prequote row -> {path}; VAT not separately confirmed", flush=True)
        return 0
    except Exception as exc:
        receipt.update(status="failed", error=f"{type(exc).__name__}: {exc}")
        print(f"EnuygunWindyCar: FAILED {receipt['error']}", flush=True)
        return 1
    finally:
        receipt["finished_at"] = now().isoformat()
        (folder / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2, default=str), "utf-8")
        session.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=["enuygun_windycar"], default="enuygun_windycar")
    parser.add_argument("--output-root", type=Path, default=HERE.parents[2] / "Datas" / "07_Transport", help="Category 07 output root")
    parser.add_argument("--evidence-root", type=Path, required=True)
    args = parser.parse_args()
    return collect(args.output_root, args.evidence_root)


if __name__ == "__main__":
    raise SystemExit(main())
