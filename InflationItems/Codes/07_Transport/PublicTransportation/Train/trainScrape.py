"""Daily intercity train fares: published Trensaat prices or optional TCDD search.

No copied credentials or CAPTCHA solvers. Security verification means blocked,
not a successful collection with zero prices. See README.md for sampling limits.
"""
import argparse
import csv
from datetime import datetime, timedelta
from decimal import Decimal
import io
import importlib.util
import json
import os
from pathlib import Path
import re
import tempfile
import time
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
import requests

BASE_URL = "https://ebilet.tcddtasimacilik.gov.tr/"
STATIONS_URL = ("https://cdn-api-prod-ytp.tcddtasimacilik.gov.tr/"
                "datas/station-pairs-INTERNET.json?environment=dev&userId=1")
TZ = ZoneInfo("Europe/Istanbul")
CATEGORY_NUMBER, SUB_CATEGORY_NUMBER = "7", "0731102"
OUTPUT_DIR = (Path(__file__).resolve().parents[4] / "Datas" / "07_Transport"
              / "PublicTransportation" / "Train")
OUTPUT_COLUMNS = ["product_name", "price", "category_number", "sub_category_number"]
RESULT_SELECTOR = "#accordionSefer > .card"


class CollectionBlocked(RuntimeError):
    pass


def fetch_stations():
    response = requests.get(STATIONS_URL, timeout=25)
    response.raise_for_status()
    stations = response.json()
    if not isinstance(stations, list) or not stations:
        raise ValueError("Unexpected or empty station metadata")
    return stations


def build_routes(stations, selected=None, limit=40):
    """Retain the previous pair sample; optionally use explicit stable routes."""
    by_id = {s["id"]: s for s in stations if isinstance(s, dict) and s.get("name") and "id" in s}
    by_name = {s["name"]: s for s in by_id.values()}
    routes, seen = [], set()
    if selected:
        pairs = []
        for route in selected:
            names = route.split("|")
            if len(names) != 2 or any(name not in by_name for name in names):
                raise ValueError("Use --route 'EXACT DEPARTURE NAME|EXACT ARRIVAL NAME'")
            origin, destination = (by_name[name] for name in names)
            if destination["id"] not in (origin.get("pairs") or []):
                raise ValueError(f"Station pair is not in TCDD metadata: {route}")
            pairs.append((origin, destination))
    else:
        pairs = ((s, by_id[d]) for s in by_id.values()
                 for d in (s.get("pairs") or []) if d in by_id)
    for origin, destination in pairs:
        key = origin["id"], destination["id"]
        if key in seen or key[0] == key[1]:
            continue
        seen.add(key)
        routes.append(dict(departure_id=key[0], departure_name=origin["name"],
                           arrival_id=key[1], arrival_name=destination["name"]))
        if len(routes) >= limit:
            break
    if not routes:
        raise ValueError("No valid station pairs")
    return routes


def parse_price(value):
    token = re.sub(r"\s+", "", value).replace("₺", "").replace("TL", "")
    if not re.fullmatch(r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?", token):
        raise ValueError(f"Unrecognized displayed fare: {value!r}")
    result = Decimal(token.replace(".", "").replace(",", "."))
    if not result.is_finite() or result <= 0:
        raise ValueError("A fare must be positive")
    return result.quantize(Decimal("0.01"))


def parse_results(html, route, travel_date):
    """Require matching result identity/date before using a displayed fare."""
    soup, fares = BeautifulSoup(html, "html.parser"), []
    expected_date = travel_date.strftime("%d.%m.%Y")
    for card in soup.select(RESULT_SELECTOR):
        header = card.select_one(".card-header")
        price = header.select_one(".price") if header else None
        if price is None:
            continue
        origin = header.select_one(".textStationName .left")
        destination = header.select_one(".textStationName .right")
        dates = header.select(".textDateArea .textRecipe")
        if origin is None or destination is None or not dates:
            raise ValueError("TCDD result layout changed; cannot verify route/date")
        def clean(node):
            return " ".join(node.get_text(" ", strip=True).split())
        if (clean(origin) != route["departure_name"] or
                clean(destination) != route["arrival_name"] or
                clean(dates[0]) != expected_date):
            raise ValueError("TCDD result route/date does not match this search")
        fares.append(parse_price(clean(price)))
    return fares


def search_route(page, route, travel_date, deadline):
    page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
    for input_id, prefix, name_key, id_key in (
        ("fromTrainInput", "gidis", "departure_name", "departure_id"),
        ("toTrainInput", "donus", "arrival_name", "arrival_id"),
    ):
        field = page.locator("#" + input_id)
        field.click()
        field.fill(route[name_key])
        page.locator(f"#{prefix}-{route[id_key]}").click()
    page.get_by_role("button", name="Yarın", exact=True).click()
    page.locator("#searchSeferButton").click()
    challenge_seen = False
    stop = min(deadline, time.monotonic() + 35)
    while time.monotonic() < stop:
        page.wait_for_timeout(750)
        challenge = page.get_by_text("Güvenlik Doğrulaması", exact=True)
        if challenge.count() and challenge.first.is_visible():
            challenge_seen = True
            continue  # Allow the site's own check to finish; never click it.
        if page.locator(RESULT_SELECTOR + " .card-header .price").count():
            fares = parse_results(page.content(), route, travel_date)
            if not fares:
                raise ValueError("Result cards contain no verifiable fares")
            return fares
        for message in ("Aradığınız kriterlere uygun sefer bulunamadı", "Sefer bulunamadı"):
            notice = page.get_by_text(message, exact=False)
            if notice.count() and notice.first.is_visible():
                return []
    if challenge_seen:
        raise CollectionBlocked("TCDD requires interactive security verification; unattended fares unavailable")
    raise TimeoutError("TCDD returned neither verifiable fares nor an explicit no-service result")


def save_results(rows, output_dir, collection_date, prefix="tcdd_trains"):
    if not rows:
        return None
    target = Path(output_dir) / f"{prefix}_{collection_date.isoformat()}.csv"
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    content = buffer.getvalue().encode("utf-8-sig")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, suffix=".tmp", delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(content)
    try:
        try:
            os.link(temporary, target)  # Atomic publication without overwriting another run.
        except FileExistsError:
            if target.read_bytes() != content:
                raise FileExistsError(f"Different daily CSV already exists: {target}")
    finally:
        temporary.unlink(missing_ok=True)
    return target


def write_status(path, report):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporary, path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=["trensaat", "tcdd"], default="trensaat")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    parser.add_argument("--diagnostics-dir", type=Path,
                        default=Path(tempfile.gettempdir()) / "inflation-train")
    parser.add_argument("--route", action="append", help="Exact station names separated by |; repeat for more routes")
    parser.add_argument("--max-routes", type=int, default=40)
    parser.add_argument("--budget-seconds", type=int, default=240)
    args = parser.parse_args(argv)
    if args.max_routes < 1 or args.budget_seconds < 45:
        parser.error("--max-routes must be positive and --budget-seconds at least 45")
    started = datetime.now(TZ)
    collection_date = started.date()
    if args.source == "trensaat":
        return run_trensaat(args, started)
    travel_date = collection_date + timedelta(days=1)
    report = dict(status="failed", source=BASE_URL, collected_at=started.isoformat(),
                  collection_date=collection_date.isoformat(), travel_date=travel_date.isoformat(),
                  fare_basis="Minimum displayed base fare, one adult, next-day departures; extras/discounts excluded",
                  routes=[], rows=0, output=None)
    rows, exit_code = [], 1
    deadline = time.monotonic() + args.budget_seconds
    try:
        routes = build_routes(fetch_stations(), args.route, args.max_routes)
        report["routes_requested"] = len(routes)
        from playwright.sync_api import sync_playwright
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            try:
                page = browser.new_page(locale="tr-TR", timezone_id="Europe/Istanbul",
                                        viewport={"width":1280, "height":900})
                page.set_default_timeout(20000)
                for route in routes:
                    if time.monotonic() >= deadline:
                        raise TimeoutError("Train collection time budget exhausted")
                    if datetime.now(TZ).date() != collection_date:
                        raise ValueError("Collection crossed midnight; refusing to mix collection dates")
                    entry = dict(route=route, status="failed")
                    report["routes"].append(entry)
                    print(f"Searching {route['departure_name']} -> {route['arrival_name']}", flush=True)
                    fares = search_route(page, route, travel_date, deadline)
                    entry.update(status="success" if fares else "no_service", departures_with_fares=len(fares))
                    if fares:
                        price = format(min(fares), ".2f")
                        entry["minimum_base_fare"] = price
                        rows.append(dict(product_name=f"Train ticket: {route['departure_name']} -> {route['arrival_name']}",
                                         price=price, category_number=CATEGORY_NUMBER,
                                         sub_category_number=SUB_CATEGORY_NUMBER))
                    if route is not routes[-1]:
                        page.wait_for_timeout(2000)
                report["status"] = "success" if rows else "empty"
                exit_code = 0 if rows else 1
            finally:
                browser.close()
    except CollectionBlocked as exc:
        report.update(status="blocked", message=str(exc))
        if report["routes"]:
            report["routes"][-1]["status"] = "blocked"
        exit_code = 2
    except Exception as exc:
        report.update(status="partial" if rows else "failed",
                      message=f"{type(exc).__name__}: {str(exc)[:1000]}")
        exit_code = 1
    try:
        if rows:
            target = save_results(rows, args.output_dir, collection_date)
            report.update(rows=len(rows), output=str(target))
    except Exception as exc:
        report.update(status="failed", message=f"CSV publication failed: {exc}")
        exit_code = 1
    report["finished_at"] = datetime.now(TZ).isoformat()
    write_status(args.diagnostics_dir / "train_status.json", report)
    print(json.dumps(report, ensure_ascii=False), flush=True)
    return exit_code


def run_trensaat(args, started):
    # Also works when the server adapter imports this entrypoint by file path.
    spec = importlib.util.spec_from_file_location("train_trensaat", Path(__file__).with_name("trensaat.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    try:
        rows, report, exit_code = module.collect(args, started, TZ)
        if rows:
            target = save_results(rows, args.output_dir, started.date(), prefix="trensaat")
            report.update(rows=len(rows), output=str(target))
    except Exception as exc:
        report = dict(status="failed", source="Trensaat", collection_date=started.date().isoformat(),
                      collected_at=started.isoformat(), rows=0, output=None,
                      message=f"{type(exc).__name__}: {exc}", limitations=module.LIMITATION)
        exit_code = 1
    report["finished_at"] = datetime.now(TZ).isoformat()
    write_status(args.diagnostics_dir / "train_status.json", report)
    print(json.dumps(report, ensure_ascii=False), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
