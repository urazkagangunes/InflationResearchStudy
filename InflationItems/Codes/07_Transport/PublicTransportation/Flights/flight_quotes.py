"""Observe ordinary live Enuygun next-day searches without booking or CAPTCHA bypass."""
from __future__ import annotations

import argparse
import csv
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlencode

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE.parents[3] / "Datas" / "07_Transport"
TSI = timezone(timedelta(hours=3))
FIELDS = ["product_name", "price", "category_number", "sub_category_number"]
SOURCES = {
    "domestic": ("0733101", "PublicTransportation/Flights/EnuygunDomestic", "enuygun_domestic_flights"),
    "international": ("0733201", "PublicTransportation/Flights/EnuygunInternational", "enuygun_international_flights"),
}


def parse_quotes(payload: dict, html: str, journey_day: date, route: dict, config: dict, observed: datetime) -> tuple[list[tuple[str, Decimal]], dict]:
    """Require live JSON, requested dates/airports and an enabled visible quote card."""
    if payload.get("currency") != "TRY" or payload.get("extra", {}).get("is_cache_result") is not False:
        raise ValueError("Flight search is cached or not denominated in TRY")
    created = datetime.fromisoformat(payload["created_at"])
    if created.tzinfo is None or abs((created - observed).total_seconds()) > 1800:
        raise ValueError("Flight result was not created within this live observation window")
    if payload.get("extra", {}).get("is_alternative_results") is not False:
        raise ValueError("Alternative-date/route results cannot enter this series")
    if payload.get("flights", {}).get("return"):
        raise ValueError("A one-way search unexpectedly returned return-flight fares")
    soup = BeautifulSoup(html, "html.parser")
    cards = {card["data-testid"].removeprefix("flight-card-departure-"): card for card in soup.select('[data-testid^="flight-card-departure-"]')}
    observations, details = [], []
    excluded = []
    seen = set()
    expected_direct = 0
    for flight in payload["flights"]["departure"]:
        segments = flight["segments"]
        if len(segments) != 1:
            continue
        expected_direct += 1
        segment = segments[0]
        infos = flight["infos"]
        if segment.get("is_train") or segment.get("is_virtual_interlining"):
            raise ValueError("Unexpected nonstandard direct flight")
        if segment["departure_datetime"]["date"] != journey_day.strftime("%d.%m.%Y"):
            raise ValueError("Flight date differs from the fixed next-day cohort")
        if segment["origin"] not in config["origin_airports"] or segment["destination"] not in route["destination_airports"]:
            raise ValueError("Flight airports differ from the configured route")
        if segment["cabin_class"] != "economy" or infos["cabin_class"] != "economy":
            excluded.append({"id": flight["id"], "reason": "non_economy_cabin"})
            continue
        if infos.get("is_cache") is not False or infos.get("is_extended_search_required"):
            excluded.append({"id": flight["id"], "reason": "cached_or_unverified_extended_search"})
            continue
        quote_id = flight["id"]
        if quote_id in seen:
            raise ValueError("Duplicate flight fare identifier")
        seen.add(quote_id)
        card = cards.get(quote_id)
        if card is None:
            raise ValueError(f"Direct quote was not rendered for selection: {quote_id}")
        select = card.select_one('[data-testid^="flight-select-button-departure-"]')
        if select is None or select.has_attr("disabled") or select.get("aria-disabled") == "true":
            raise ValueError(f"Flight quote cannot be selected: {quote_id}")
        price_node = card.select_one('[data-testid^="flight-price-departure-main-price-"]')
        if price_node is None or price_node.get("data-currency") != "TRY" or flight["price"]["currency"] != "TRY":
            raise ValueError("Missing TRY total price on flight card")
        price = Decimal(str(flight["price"]["total"]))
        if not price.is_finite() or price <= 0 or price != Decimal(price_node["data-price"]):
            raise ValueError("Flight API and displayed exact prices disagree")
        bags = flight.get("baggages", {}).get("items")
        if not isinstance(bags, list):
            raise ValueError("Flight baggage terms missing")
        bag_labels = [bag["display_text"] for bag in bags if bag.get("pax_type") == "adult" and bag.get("is_show")]
        baggage = "; ".join(bag_labels) if bag_labels else "dahil bagaj belirtilmedi"
        airline = payload["airlines"][segment["marketing_airline"]]["name"]
        depart_time = segment["departure_datetime"]["time"]
        name = f"Enuygun; {airline} {segment['flight_number']}; {segment['origin']} - {segment['destination']}; hareket +{(journey_day - observed.astimezone(TSI).date()).days} gün {depart_time}; 1 yetişkin tek yön direkt; ekonomi {segment['class']}; {baggage}; canlı arama toplamı"
        observations.append((name, price))
        details.append({"quote_id": quote_id, "origin": segment["origin"], "destination": segment["destination"], "departure": segment["departure_datetime"], "arrival": segment["arrival_datetime"], "cabin_class": segment["cabin_class"], "fare_class": segment["class"], "price_try": str(price), "baggage": bags, "enabled_select_button": True, "provider_reported_seat_count": segment.get("available_seats")})
    if not observations or len({name for name, _ in observations}) != len(observations):
        raise ValueError("Empty or ambiguous flight observation series")
    reported = payload.get("extra", {}).get("direct_flight_count")
    if reported is not None and reported != expected_direct:
        raise ValueError(f"Direct search results appear incomplete: expected {reported}, parsed {expected_direct}")
    return sorted(observations, key=lambda item: item[0]), {"quotes": details, "excluded_direct_quotes": excluded}


def search_route(browser, route: dict, config: dict, journey_day: date, observed: datetime, evidence: Path) -> tuple[list[tuple[str, Decimal]], dict]:
    evidence.mkdir(parents=True, exist_ok=True)
    query = urlencode({"gidis": journey_day.strftime("%d.%m.%Y"), "yetiskin": 1, "sinif": "ekonomi", "currency": "TRY"})
    url = f"https://www.enuygun.com/ucak-bileti/arama/{route['slug']}/?{query}"
    context = browser.new_context(locale="tr-TR", timezone_id="Europe/Istanbul")
    page = context.new_page()
    responses = []

    def capture(response):
        if "/ucak-bileti/arama/async-result?" in response.url and response.status == 200:
            try:
                body = response.json()
                if isinstance(body, dict) and isinstance(body.get("flights"), dict):
                    responses.append(body)
            except Exception:
                pass

    page.on("response", capture)
    try:
        response = page.goto(url, wait_until="domcontentloaded", timeout=45000)
        if response is None or response.status != 200:
            raise ValueError(f"Flight search HTTP status: {None if response is None else response.status}")
        # Normal public-site navigation only. No profile stealth, proxy, CAPTCHA
        # solver or manually replayed protection/session token is used.
        page.locator('[data-testid^="flight-card-departure-"]').first.wait_for(timeout=45000)
        direct_filter = page.get_by_test_id("filter-checkbox-input-stop_counts-0")
        if direct_filter.count():
            direct_filter.check(timeout=15000)
        # Let the normal site finish rendering. Scroll to reveal its result list;
        # incomplete lists are rejected below rather than silently undercounted.
        previous = -1
        stable = 0
        for _ in range(20):
            page.wait_for_timeout(500)
            show_all = page.get_by_test_id("load-more-oneway-button")
            if show_all.count() and show_all.is_visible() and show_all.is_enabled():
                show_all.click(timeout=10000)
                stable = 0
                continue
            count = page.locator('[data-testid^="flight-card-departure-"]').count()
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            if count == previous:
                stable += 1
            else:
                stable = 0
            previous = count
            if responses and stable >= 4:
                break
        html = page.content()
        (evidence / "search.html").write_text(html, encoding="utf-8")
        (evidence / "search_responses.json").write_text(json.dumps(responses, ensure_ascii=False, indent=2), encoding="utf-8")
        live_responses = [body for body in responses if body.get("extra", {}).get("is_cache_result") is False]
        if not live_responses:
            raise ValueError("No live search response was observed")
        # Toggling the direct-flight display filter returns a cached view of the
        # just-completed search. Use that run's original uncached quote response
        # and independently require every direct quote/price in the filtered UI.
        payload = live_responses[-1]
        rows, details = parse_quotes(payload, html, journey_day, route, config, observed)
        visible_text = page.locator("body").inner_text()
        if not re.search(r"\b1\s+Yolcu\s*/\s*Ekonomi\b", visible_text) or "Tek yön" not in visible_text:
            raise ValueError("Visible search conditions do not confirm one passenger, economy and one-way")
        for quote in details["quotes"]:
            button = page.get_by_test_id("flight-select-button-departure-" + quote["quote_id"])
            if button.count() != 1 or not button.is_visible() or not button.is_enabled():
                raise ValueError(f"Retained flight is not visibly selectable: {quote['quote_id']}")
            quote["visible_select_button"] = True
        return rows, {"url": url, "resolved_url": page.url, "source_created_at": payload["created_at"], "is_cache_result": payload["extra"]["is_cache_result"], "rows": len(rows), "search_html_sha256": hashlib.sha256(html.encode("utf-8")).hexdigest(), **details}
    except Exception:
        (evidence / "failure.html").write_text(page.content(), encoding="utf-8")
        raise
    finally:
        context.close()


def write_observations(target: Path, rows: list, code: str, observed: datetime) -> None:
    if datetime.now(TSI).date() != observed.date():
        raise ValueError("Flight collection crossed Istanbul midnight; rerun for the new observation date")
    if not rows or len({row[0] for row in rows}) != len(rows):
        raise ValueError("Flight output is empty or duplicated")
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=FIELDS)
    writer.writeheader()
    for name, amount in sorted(rows):
        writer.writerow(dict(zip(FIELDS, [name, f"{amount:.2f}", "07", code])))
    data = buffer.getvalue().encode("utf-8-sig")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_bytes() != data:
            raise FileExistsError(f"Refusing to overwrite a different same-day observation: {target}")
    else:
        temporary = target.with_suffix(".csv.tmp")
        temporary.write_bytes(data)
        os.replace(temporary, target)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", nargs="+", choices=list(SOURCES), default=list(SOURCES))
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT, help="Category07 Datas root")
    parser.add_argument("--evidence-root", type=Path, default=Path.cwd() / "flight-quotes-evidence")
    args = parser.parse_args()
    observed = datetime.now(TSI)
    journey_day = observed.date() + timedelta(days=1)
    config = json.loads((HERE / "flight_quote_config.json").read_text(encoding="utf-8"))
    if (config["journey_offset_days"], config["adults"], config["cabin_class"], config["direct_only"], config["currency"]) != (1, 1, "economy", True, "TRY"):
        raise ValueError("This series is defined as tomorrow, one adult, economy, direct, TRY")
    results = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            for source in args.source:
                ev = args.evidence_root / source
                ev.mkdir(parents=True, exist_ok=True)
                code, folder, prefix = SOURCES[source]
                meta = {"source": f"enuygun_{source}", "observed_at": observed.isoformat(), "journey_date": journey_day.isoformat(), "sub_category_number": code, "status": "failed", "cohort": config}
                try:
                    rows, routes = [], []
                    for route in config["routes"][source]:
                        route_rows, detail = search_route(browser, route, config, journey_day, observed, ev / route["slug"])
                        rows.extend(route_rows)
                        routes.append(detail)
                    target = args.output_root / folder / f"{prefix}_{observed.date().isoformat()}.csv"
                    write_observations(target, rows, code, observed)
                    meta.update({"status": "ok", "rows": len(rows), "csv": str(target), "csv_sha256": hashlib.sha256(target.read_bytes()).hexdigest(), "routes": routes, "limitations": "Live listed one-adult total from ordinary search, confirmed selectable in UI; no booking or checkout was made. Final payable price and availability may change. Provider seat count 0 is not treated as sold out because the site displays these selectable fares; no claim of an exact remaining seat count is made. Baggage and booking class are retained per fare."})
                except Exception as exc:
                    meta["error"] = f"{type(exc).__name__}: {exc}"
                (ev / "result.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
                print(json.dumps({key: value for key, value in meta.items() if key not in ["routes", "cohort"]}, ensure_ascii=False), flush=True)
                results.append(meta)
        finally:
            browser.close()
    return 0 if all(result["status"] == "ok" for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
