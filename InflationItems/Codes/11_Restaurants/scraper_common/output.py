"""Result rows, provider outcomes, run dates and validated CSV export.

Every result CSV has exactly the README's four columns. ``category_number``
is always 11; ``sub_category_number`` is set per row, for the item priced.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import os
from pathlib import Path
import tempfile
from zoneinfo import ZoneInfo

FIELDNAMES = ("product_name", "price", "category_number", "sub_category_number")
CATEGORY_NUMBER = "11"
ISTANBUL = ZoneInfo("Europe/Istanbul")
_CENTS = Decimal("0.01")

SUCCESS, EMPTY, FAILED = "success", "empty", "failed"


@dataclass(frozen=True)
class ResultRow:
    product_name: str
    price: Decimal
    sub_category_number: str
    category_number: str = CATEGORY_NUMBER


@dataclass
class Outcome:
    """What one provider scraper reports for one run.

    ``success`` needs at least one row, ``empty`` means the source was read
    completely and nothing matched, ``failed`` means the result is unknown.
    """
    status: str
    rows: list[ResultRow] = field(default_factory=list)
    message: str = ""

    @classmethod
    def failed(cls, message: str) -> "Outcome":
        return cls(FAILED, [], message)

    @classmethod
    def from_rows(cls, rows: list[ResultRow], message: str, empty_message: str) -> "Outcome":
        return cls(SUCCESS, rows, message) if rows else cls(EMPTY, [], empty_message)


def capture_run_date(now: datetime | None = None) -> date:
    """The run's date in Europe/Istanbul; captured once per run."""
    moment = now if now is not None else datetime.now(ISTANBUL)
    if moment.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    return moment.astimezone(ISTANBUL).date()


def format_price(price: Decimal) -> str:
    return format(price.quantize(_CENTS, rounding=ROUND_HALF_UP), ".2f")


def validate_rows(rows: list[ResultRow], allowed_codes: set[str]) -> list[str]:
    """Return problems that make the rows unfit for the provider's CSV."""
    problems = []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, ResultRow):
            problems.append(f"row {index}: not a ResultRow")
            continue
        if not row.product_name.strip():
            problems.append(f"row {index}: empty product_name")
        try:
            if not (isinstance(row.price, Decimal) and row.price.is_finite()
                    and Decimal(format_price(row.price)) > 0):
                problems.append(f"row {index}: price must be a positive decimal, got {row.price!r}")
        except InvalidOperation:
            problems.append(f"row {index}: unusable price {row.price!r}")
        if row.category_number != CATEGORY_NUMBER:
            problems.append(f"row {index}: category_number {row.category_number!r} is not {CATEGORY_NUMBER!r}")
        if row.sub_category_number not in allowed_codes:
            problems.append(f"row {index}: sub_category_number {row.sub_category_number!r} is not allowed here")
    names = [row.product_name for row in rows if isinstance(row, ResultRow)]
    if len(set(names)) != len(names):
        problems.append("two rows share a product_name")
    return problems


def write_result_csv(path: Path, rows: list[ResultRow]) -> None:
    """Write the CSV atomically: an existing file is replaced only on success.

    UTF-8 without a byte-order mark, comma delimited, standard quoting.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", dir=path.parent,
                                         prefix=".result.", suffix=".tmp", delete=False) as handle:
            temporary = handle.name
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(FIELDNAMES)
            for row in rows:
                writer.writerow((row.product_name, format_price(row.price),
                                 row.category_number, row.sub_category_number))
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        temporary = None
    finally:
        if temporary is not None:
            try:
                os.unlink(temporary)
            except FileNotFoundError:
                pass
