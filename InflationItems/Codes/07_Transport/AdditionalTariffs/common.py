"""Small, auditable HTTP/CSV utilities for the additional transport tariffs."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import time
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

import requests

FIELDS = ["product_name", "price", "category_number", "sub_category_number"]
ISTANBUL = timezone(timedelta(hours=3))


def now():
    return datetime.now(ISTANBUL)


def clean(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()


def money(value, *, turkish=False):
    value = clean(value).replace("₺", "").replace("TL", "").strip()
    if turkish:
        value = value.replace(".", "").replace(",", ".")
    if not re.fullmatch(r"\d+(?:\.\d+)?", value):
        raise ValueError(f"Invalid price: {value!r}")
    try:
        number = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("Invalid numeric price") from exc
    if not number.is_finite() or number <= 0 or number > 100_000_000:
        raise ValueError(f"Price outside positive finite range: {value}")
    return number


def row(name, price, code):
    return dict(zip(FIELDS, [clean(name), format(price.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f"), "07", code]))


class EvidenceClient:
    """Save exact responses and a public request receipt; never retry bot challenges."""
    def __init__(self, folder):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.requests = []
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "InflationResearchStudy/1.0 (academic price observation)", "Accept-Language": "tr-TR,tr;q=0.9"})

    def fetch(self, url, *, name, method="GET", params=None, data=None, headers=None):
        if not url.startswith("https://"):
            raise ValueError("Only HTTPS provider sources are accepted")
        if self.requests:
            time.sleep(0.25)
        with self.session.request(method, url, params=params, data=data, headers=headers,
                                  timeout=(10, 35), stream=True) as response:
            content = bytearray()
            for chunk in response.iter_content(65536):
                content.extend(chunk)
                if len(content) > 8_000_000:
                    raise ValueError("Provider response exceeded the 8 MB limit")
            raw = bytes(content)
            path = self.folder / name
            path.write_bytes(raw)
            self.requests.append({"requested_at": now().isoformat(), "method": method,
                                  "url": response.url, "request_data": data,
                                  "status": response.status_code, "file": name,
                                  "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                                  "headers": {k: response.headers.get(k) for k in ("Date", "Last-Modified", "Content-Type")}})
            response.raise_for_status()
        return raw


def write_csv(path, rows):
    if not rows:
        raise ValueError("No valid rows; no CSV was written")
    names = set()
    for item in rows:
        if set(item) != set(FIELDS) or item["category_number"] != "07":
            raise ValueError("CSV schema/category mismatch")
        if not re.fullmatch(r"07\d{5}", item["sub_category_number"]):
            raise ValueError("Expected a seven-digit category 07 COICOP code")
        key = (item["product_name"], item["sub_category_number"])
        if not item["product_name"] or key in names:
            raise ValueError("Empty or duplicate product identity")
        money(item["price"])
        names.add(key)
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    content = buffer.getvalue().encode("utf-8-sig")
    path = Path(path)
    if path.exists() and path.read_bytes() != content:
        raise FileExistsError(f"Refusing to replace a different existing daily observation: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".csv.tmp")
    temporary.write_bytes(content)
    temporary.replace(path)
    return hashlib.sha256(content).hexdigest()


def save_receipt(path, result):
    Path(path).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
