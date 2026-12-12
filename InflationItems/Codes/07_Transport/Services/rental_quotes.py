"""Observe available WindyCar models at one fixed office, without booking.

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
CORE_MODELS = (("Hyundai", "i20"), ("Hyundai", "i10"), ("Renault", "Clio"))
# Search uses Turkish class labels, detail pages use the corresponding slugs.
CLASSES = {"economic": "ekonomik", "intermediate": "orta", "premium": "üst",
           "suv": "suv", "van": "minibüs", "luxury": "lüks"}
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


def vehicle_key(offer):
    """Use the quoted class, never infer it from the example model or body style."""
    vehicle = offer.get("vehicle", {})
    fields = [vehicle.get(k) for k in ("brand", "name", "class", "fuel", "transmission")]
    if any(not isinstance(v, str) or not v.strip() or v.strip().lower() in {"-", "unknown", "null"}
           or re.search(r"[|\r\n;]", v) for v in fields):
        raise ValueError("Missing or ambiguous rental vehicle attributes")
    brand, name, segment, fuel, gearbox = (" ".join(v.split()) for v in fields)

    def lower(s):
        return s.translate(str.maketrans("Iİ", "ıi")).lower()

    segment = CLASSES.get(segment, lower(segment))
    if segment not in CLASSES.values():
        raise ValueError(f"Unverified rental class: {segment}")
    return brand, name, segment, lower(fuel), lower(gearbox)


def target(offer, model=None):
    if offer.get("provider") != PROVIDER:
        return False
    try:
        key = vehicle_key(offer)
    except ValueError:
        return False
    return model is None or key[:2] == model


def validate_offer(offer):
    if not target(offer) or offer.get("days") != 1:
        raise ValueError("Invalid provider, vehicle or rental duration")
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
    if amount(price["officePrice"], allow_zero=True):
        raise ValueError("Separate office payment cannot be verified from the displayed card total")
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


def validate_detail(markup, original, day):
    """Reconcile the actual visible quote with the matching unbooked offer."""
    soup = BeautifulSoup(markup, "html.parser")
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
    if offer["referenceId"] != original["referenceId"] or offer["office"] != original["office"]:
        raise ValueError("Detail response refers to a different offer or office")
    # Only the translated class label may differ. Keep the provider model ID.
    def identity(o):
        return {k: v for k, v in o["vehicle"].items() if k != "class"}

    if vehicle_key(offer) != vehicle_key(original) or identity(offer) != identity(original):
        raise ValueError("Vehicle changed between search and detail")
    if product_name(offer) != product_name(original):
        raise ValueError("Rental terms changed between search and detail")
    total = validate_offer(offer)
    if total != validate_offer(original):
        raise ValueError("Search price changed at detail; a consistent new observation is required")
    if "Kartınızdan çekilecek tutar" not in soup.get_text(" ", strip=True):
        raise ValueError("Detail page no longer identifies the prepayment total")
    visible = {}
    for key, expected in {"total-price": total, "creditCard-price": amount(offer["price"]["chargePrice"]),
                          "daily-price": total, "days-total-price": total}.items():
        nodes = soup.select(f'[data-testid="{key}"]')
        if len(nodes) != 1:
            raise ValueError(f"Visible rental amount missing/ambiguous: {key}")
        label = re.sub(r"\s+", "", nodes[0].get_text()).removesuffix("TL")
        if not re.fullmatch(r"\d{1,3}(?:\.\d{3})*,\d{2}", label):
            raise ValueError(f"Visible rental amount format changed: {key}")
        value = Decimal(label.replace(".", "").replace(",", "."))
        if value != expected:
            raise ValueError(f"Visible and structured rental totals disagree: {key}")
        visible[key] = str(value)
    return detail, offer, total, visible


def product_name(offer):
    deposit = format(amount(offer["provision"]["price"]).normalize(), "f")
    brand, model, segment, fuel, gearbox = vehicle_key(offer)
    return (f"Enuygun / Windy Car | İstanbul Yenikapı aynı ofisten alım-iade | {brand} {model} veya benzeri; {segment}; {fuel}; {gearbox} | "
            f"+1 gün 10:00 - +2 gün 10:00; 1 gün; sürücü 30 yaş; ek sürücü yok | "
            f"{offer['limitedKm']} km; en az {offer['minDriverLicenceYear']} yıl ehliyet; depozito {deposit} TL hariç | "
            "Ek hizmet seçilmemiş ön teklif toplamı; KDV ayrımı açıklanmıyor")


def product_row(offer, total):
    name = product_name(offer)
    return dict(zip(FIELDS, [name, str(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), "07", "0724401"]))


def candidates(offers):
    """Index unambiguous products by stable name, independent of card order."""
    selected, rejected, ambiguous = {}, [], set()
    for index, offer in enumerate(offers):
        try:
            validate_offer(offer)
            key = product_name(offer)
            if key in selected or key in ambiguous:
                ambiguous.add(key)
                selected.pop(key, None)
                raise ValueError("Multiple offers with the same rental identity")
            selected[key] = index
        except (KeyError, ValueError, TypeError, AttributeError) as exc:
            rejected.append(dict(index=index, error=str(exc)))
    return selected, rejected


class SearchCatalog:
    """Keep the displayed order as the site appends each page of cards."""

    def __init__(self):
        self.offers = []
        self.request_ids = []
        self.total = self.page_size = None
        self.error = None

    def append(self, data, pagination):
        meta = data["pagination"]
        number, size, total = (meta[k] for k in ("page", "limit", "total"))
        if (any(type(n) is not int for n in (number, size, total)) or size <= 0
                or total < 0 or number != len(self.request_ids) + 1
                or pagination != {"page": number, "limit": size}):
            raise ValueError("Out-of-order or invalid search page")
        if self.request_ids and (total != self.total or size != self.page_size or len(self.offers) >= total):
            raise ValueError("Rental inventory or page size changed while scrolling")
        batch = data["reservations"]
        if not isinstance(batch, list) or len(batch) != min(size, total - len(self.offers)):
            raise ValueError("Unexpected number of offers on search page")
        if not data.get("requestId"):
            raise ValueError("Missing rental search identifier")
        self.total, self.page_size = total, size
        self.request_ids.append(data["requestId"])
        self.offers.extend(batch)

    def detail_request(self, index, detail):
        # The site can retain the first request ID on a later card's detail.
        # Its own offer reference must still match exactly (validate_detail).
        page = index // self.page_size
        request_id = detail.get("requestId")
        if request_id not in (self.request_ids[0], self.request_ids[page]):
            raise ValueError("Detail is not from the selected rental search")
        return request_id


def search_response(response):
    return response.url.split("?")[0] == API and response.request.method == "POST"


def load_catalog(page, response, expected, day, save_page, wanted=None):
    """Discover the whole inventory once. Fresh lookups stop at the target card."""
    catalog = SearchCatalog()
    while True:
        try:
            if catalog.request_ids:
                # Enuygun loads the next batch when its last card scrolls into view.
                last = page.get_by_test_id(f"rentNow_button-{len(catalog.offers) - 1}")
                with page.expect_response(search_response, timeout=45000) as result:
                    last.scroll_into_view_if_needed(timeout=20000)
                response = result.value
            raw = response.body()
            if len(raw) > 5_000_000 or response.status != 200:
                raise ValueError("Rental search response unavailable or too large")
            payload = json.loads(response.request.post_data)
            if {k: v for k, v in payload.items() if k != "pagination"} != expected:
                raise ValueError("Public rental form sent different search parameters")
            search = json.loads(raw, parse_float=Decimal)
            if search.get("status") != "OK":
                raise ValueError("Rental search returned an error")
            data = search["data"]
            validate_parameters(data["searchParameters"], day)
            catalog.append(data, payload["pagination"])
        except Exception as exc:
            if not catalog.request_ids or wanted is not None:
                raise
            # Preserve only verified earlier pages and flag incomplete discovery.
            catalog.error = f"{type(exc).__name__}: {exc}"
            return catalog
        save_page(len(catalog.request_ids), raw, payload)
        if len(catalog.offers) == catalog.total:
            return catalog
        if wanted is not None and wanted in candidates(data["reservations"])[0]:
            return catalog


def collect(output_root, evidence_root):
    day = now().date()
    folder = evidence_root / str(day) / "EnuygunWindyCar"
    folder.mkdir(parents=True, exist_ok=True)
    receipt = {"started_at": now().isoformat(), "observation_date": str(day), "requests": [],
               "sample_version": "2026-12-12", "core_models": CORE_MODELS, "offers": [], "failures": [],
               "price_basis": "public platform prequote before driver information/payment; tax component not separately disclosed or expressly confirmed",
               "vat_verified": False, "final_payment_quote": False,
               "limitations": "Available verified vehicles at one office. No optional services, extra driver, fuel consumption or tolls. Deposit is separate. Example models are not guaranteed."}
    session = requests.Session()
    session.headers.update({"User-Agent": "InflationResearchStudy/1.0 (academic price observation)",
                            "Origin": "https://www.enuygun.com", "Referer": "https://www.enuygun.com/"})

    def record(content, name, **metadata):
        (folder / name).write_bytes(content)
        receipt["requests"].append(dict(metadata, file=name, observed_at=now().isoformat(),
                                         sha256=hashlib.sha256(content).hexdigest()))

    def conditions(url, name):
        time.sleep(0.4)
        with session.get(url, timeout=(10, 45), stream=True) as response:
            raw = bytearray()
            for chunk in response.iter_content(65536):
                raw.extend(chunk)
                if len(raw) > 5_000_000:
                    raise ValueError("Rental response exceeded 5 MB")
            record(bytes(raw), name, url=response.url, method="GET", status=response.status_code)
            response.raise_for_status()
            data = json.loads(raw)
            if data.get("status") != "OK" or not data.get("data"):
                raise ValueError("Current provider rental conditions unavailable")

    try:
        payload = {"pickUpDate": str(day + timedelta(days=1)), "pickUpTime": "10:00",
                   "dropOffDate": str(day + timedelta(days=2)), "dropOffTime": "10:00",
                   "pickUpLocation": LOCATION, "dropOffLocation": LOCATION, "driverAge": "30",
                   "filters": {"sort": "recommended", "company": [PROVIDER]}, "campaigns": [],
                   "order": {}}
        search_url = "https://www.enuygun.com/arac-kiralama/arama/?" + urlencode({
            k: v for k, v in payload.items() if k not in {"filters", "campaigns", "order"}})
        from playwright.sync_api import TimeoutError as BrowserTimeout, sync_playwright
        products = []

        def search_office(page, key, wanted=None):
            def save_page(number, raw, actual):
                suffix = "" if number == 1 else f"-page-{number:03d}"
                record(raw, f"{key}-search{suffix}.json", url=API, method="POST", payload=actual,
                       status=200, via="unmodified public browser form", search_url=search_url)

            with page.expect_response(search_response, timeout=65000):
                response = page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
                if response is None or response.status >= 400:
                    raise ValueError("Rental search page unavailable")
            company = page.get_by_test_id("car-rental-filter-windy-car-label").or_(
                page.get_by_test_id("car-rental-filter-windy-car-row"))
            with page.expect_response(search_response, timeout=45000) as result:
                company.click(timeout=20000)
            return load_catalog(page, result.value, payload, day, save_page, wanted)

        with sync_playwright() as browser_api:
            browser = browser_api.chromium.launch(headless=True)
            try:
                # One normal search discovers the day's basket. Re-select each
                # offer by its exact identity, even if the UI changes its order.
                for attempt in range(2):
                    page = browser.new_page(locale="tr-TR", timezone_id="Europe/Istanbul")
                    try:
                        first = search_office(page, "quote-001")
                        break
                    except BrowserTimeout:
                        page.close()
                        if attempt:
                            raise
                        receipt["discovery_timeout_retried"] = True
                        time.sleep(2)
                selected, rejected = candidates(first.offers)
                receipt["discovered_products"] = list(selected)
                receipt["rejected_candidates"] = rejected
                receipt["catalog_total"] = first.total
                receipt["catalog_seen"] = len(first.offers)
                receipt["catalog_pages"] = len(first.request_ids)
                if first.error:
                    receipt["failures"].append(dict(page=len(first.request_ids) + 1, error=first.error))
                for number, name in enumerate(selected, 1):
                    key = f"quote-{number:03d}"
                    try:
                        if number == 1:
                            data = first
                        else:
                            page = browser.new_page(locale="tr-TR", timezone_id="Europe/Istanbul")
                            data = search_office(page, key, name)
                        offers = data.offers
                        index = candidates(offers)[0].get(name)
                        if index is None:
                            raise ValueError("Original vehicle and terms no longer uniquely available")
                        original = offers[index]
                        reference = first.offers[selected[name]]["vehicle"].get("referenceId")
                        if not reference or original["vehicle"].get("referenceId") != reference:
                            raise ValueError("Vehicle reference changed since discovery")
                        page.get_by_test_id(f"rentNow_button-{index}").click(timeout=20000)
                        page.wait_for_function("location.pathname.includes('/detay/') || document.body.innerText.includes('Seçimimle devam et')", timeout=15000)
                        if "/detay/" not in page.url:
                            page.get_by_text("Seçimimle devam et", exact=True).click(timeout=15000)
                        page.wait_for_url("**/detay/**", timeout=30000)
                        page.wait_for_selector('[data-testid="reservation-row"]', timeout=20000)
                        markup = page.content().encode("utf-8")
                        record(markup, key + "-detail.html", url=page.url, method="GET",
                               via="rendered public quote detail before driver information")
                        detail, offer, total, visible = validate_detail(markup, original, day)
                        request_id = data.detail_request(index, detail)
                        conditions(TERMS + request_id + "/" + original["referenceId"], key + "-conditions.json")
                        row = product_row(offer, total)
                        receipt["offers"].append(dict(model="-".join(vehicle_key(offer)[:2]), evidence_key=key,
                            product_name=name, search_index=index, search_page=index // data.page_size + 1,
                            total_try=str(total),
                            service_fee_try=str(amount(offer["price"].get("service", 0), allow_zero=True)),
                            deposit_try=str(amount(offer["provision"]["price"])), visible_totals=visible,
                            provider_internal_cache=detail["searchParameters"].get("cache"),
                            quote_search_parameters=detail["searchParameters"], vehicle=offer["vehicle"],
                            office=offer["office"], conditions=offer["details"], breakdowns=offer["breakdowns"]))
                        products.append(row)
                    except Exception as exc:
                        receipt["failures"].append(dict(product_name=name, evidence_key=key, error=f"{type(exc).__name__}: {exc}"))
                    finally:
                        page.close()
            finally:
                browser.close()
        verified = {vehicle_key(o) for o in receipt["offers"]}
        receipt["missing_core_models"] = [list(m) for m in CORE_MODELS
                                          if (*m, "ekonomik", "benzin", "otomatik") not in verified]
        if not products:
            raise ValueError("No verified rental prequotes; see search and per-offer diagnostics")
        if now().date() != day:
            raise ValueError("Istanbul date changed during collection")
        if len({p["product_name"] for p in products}) != len(products):
            raise ValueError("Duplicate rental product identity")
        buffer = io.StringIO(newline="")
        writer = csv.DictWriter(buffer, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(products)
        content = buffer.getvalue().encode("utf-8-sig")
        path = output_root / "Services" / "EnuygunWindyCar" / f"enuygun_windycar_{day}.csv"
        if path.exists() and path.read_bytes() != content:
            raise FileExistsError("Refusing to replace a different same-day rental observation")
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix(".csv.tmp")
        temporary.write_bytes(content)
        temporary.replace(path)
        partial = bool(receipt["failures"] or rejected or receipt["missing_core_models"])
        receipt.update(status="partial" if partial else "ok", rows=len(products), output=str(path),
                       output_sha256=hashlib.sha256(content).hexdigest())
        print(f"EnuygunWindyCar: {receipt['status']} {len(products)}/{len(selected)} prequotes -> {path}", flush=True)
        return 1 if partial else 0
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
