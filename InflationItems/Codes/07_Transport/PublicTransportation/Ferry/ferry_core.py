"""IDO first-column fares, with source context and conservative COICOP mapping."""
from __future__ import annotations

import csv
from decimal import Decimal
import io
import os
from pathlib import Path
import re
import tempfile

from bs4 import BeautifulSoup

FIELDS = ["product_name", "price", "category_number", "sub_category_number"]
FERRY_CODE = "0734001"
CLASSIFICATION_URL = "https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/2094/07_3_4_0"
ROUTES = {
    "Sirkeci - Harem Arabalı Vapur Ücret Tarifesi": "Sirkeci - Harem",
    "Eskihisar - Topçular Arabalı Vapur Ücret Tarifesi": "Eskihisar - Topçular",
}
PASSENGER_LABELS = {
    "Yolcu (Tam)", "Yolcu (Öğrenci)", "Yolcu (Sosyal, İndirimli 2)",
    "Yolcu Tam", "Yolcu İndirimli", "Kredi Kartı Temassız Geçiş",
}
# COICOP 07.3.4 includes accompanied private vehicles. Mixed commercial
# classes are deliberately not split into invented household observations.
PRIVATE_VEHICLES = {"Motosiklet", "Otomobil, Minivan", "Arazi Aracı (SUV, Off Road, Jip Vb)", "Bisiklet"}


def clean(value: str) -> str:
    return " ".join(value.split())


def money(value: str) -> str | None:
    value = clean(value).replace("TL", "").replace("₺", "").strip()
    if value in {"", "-"} or value.startswith("Ücretsiz"):
        return None
    if not re.fullmatch(r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?", value):
        raise ValueError(f"Unexpected fare amount: {value!r}")
    amount = Decimal(value.replace(".", "").replace(",", "."))
    if amount <= 0:
        return None
    return format(amount, ".2f")


def service_label(product_name: str) -> str:
    parts = [part.strip() for part in product_name.split("|")]
    if len(parts) >= 5 and parts[0] == "İDO" and parts[2] in {"Yaya yolcu", "Araç geçişi"}:
        return clean(parts[3])
    if len(parts) >= 3 and parts[0] in ROUTES:
        return clean(parts[1])
    return clean(product_name)


def classify(label: str, price: str) -> tuple[str, str]:
    if not price.strip():
        return "0", "no_observed_price"
    amount = Decimal(price)
    if not amount.is_finite() or amount <= 0:
        return "0", "no_positive_observed_price"
    label = clean(label)
    if label in PASSENGER_LABELS:
        return FERRY_CODE, "passenger_fare"
    if label in PRIVATE_VEHICLES:
        return FERRY_CODE, "accompanied_private_vehicle"
    if any(term in label.casefold() for term in ["panelvan", "minibüs", "midibüs", "otobüs", "kamyon", "çekici", "n1", "tır"]):
        return "0", "commercial_or_mixed_vehicle_class"
    return "0", "unreviewed_service_class"


def parse_fares(html: str) -> list[dict]:
    """Keep the established first positive fare column, not all payment variants."""
    soup = BeautifulSoup(html, "html.parser")
    expected = {(route, kind) for route in ROUTES.values() for kind in ("passenger", "vehicle")}
    seen = set()
    observations = []
    for table_number, table in enumerate(soup.find_all("table"), 1):
        heading = table.find_previous("h2")
        title = clean(heading.get_text(" ", strip=True)) if heading else ""
        if title not in ROUTES:
            raise ValueError(f"Unrecognised fare-table route: {title!r}")
        thead = table.find("thead")
        header_rows = thead.find_all("tr") if thead else []
        headers = header_rows[0].find_all("th") if header_rows else []
        if len(headers) < 2:
            raise ValueError("Missing fare column headers")
        first_header = clean(headers[0].get_text(" ", strip=True))
        if first_header in {"YOLCU TÜRÜ", "YAYA YOLCU"}:
            kind, service = "passenger", "Yaya yolcu"
        elif first_header == "ARAÇ SINIFLARI":
            kind, service = "vehicle", "Araç geçişi"
        else:
            raise ValueError(f"Unknown service table: {first_header!r}")
        route = ROUTES[title]
        key = (route, kind)
        if key in seen:
            raise ValueError(f"Duplicate fare table: {key}")
        seen.add(key)
        column = clean(headers[1].get_text(" ", strip=True))
        if len(header_rows) == 2:
            lower = header_rows[1].find_all("th")
            if not lower or clean(lower[0].get_text(" ", strip=True)) != "TEK YÖN":
                raise ValueError("Cannot identify the first vehicle fare's direction")
            column += " / " + clean(lower[0].get_text(" ", strip=True))
        elif len(header_rows) != 1:
            raise ValueError("Unexpected fare header depth")
        tbody = table.find("tbody")
        if not tbody:
            raise ValueError("Missing fare table body")
        positive = 0
        for row_number, tr in enumerate(tbody.find_all("tr"), 1):
            cells = tr.find_all("td", recursive=False)
            if len(cells) < 2:
                raise ValueError("Incomplete fare row")
            label = clean(cells[0].get_text(" ", strip=True))
            if not label:
                raise ValueError("Missing service label")
            price = money(cells[1].get_text(" ", strip=True))
            if price is None:
                continue
            code, reason = classify(label, price)
            if kind == "passenger" and reason != "passenger_fare":
                raise ValueError(f"Unexpected passenger-table label: {label!r}")
            name = f"İDO | {route} | {service} | {label} | {column}"
            observations.append({"product_name": name, "price": price, "category_number": "07",
                                 "sub_category_number": code, "classification_reason": reason,
                                 "route": route, "fare_column": column, "service_label": label,
                                 "table_number": table_number, "source_row_number": row_number,
                                 "legacy_name": clean(cells[0].get_text(strip=True))})
            positive += 1
        if not positive:
            raise ValueError(f"No positive fares in {key}")
    if seen != expected:
        raise ValueError(f"Missing/unexpected fare tables: {expected ^ seen}")
    names = [row["product_name"] for row in observations]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate route/service/payment observation")
    return observations


def csv_bytes(rows: list[dict]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8-sig")


def publish(path: Path, rows: list[dict]) -> None:
    if not rows:
        raise ValueError("Empty fare CSV rejected")
    content = csv_bytes(rows)
    if path.exists():
        if path.read_bytes() == content:
            return
        raise FileExistsError(f"Different existing dated CSV: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".ido-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(content)
        os.link(temporary, path)  # Atomic create, never replace a competing output.
    finally:
        Path(temporary).unlink(missing_ok=True)
