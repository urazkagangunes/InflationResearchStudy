"""Result rows, per-category outcomes, run dates and validated CSV export."""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import os
from pathlib import Path
import tempfile
from zoneinfo import ZoneInfo

from .hierarchy import Category, safe_name

FIELDNAMES = ("product_name", "price", "category_number", "sub_category_number")
ISTANBUL = ZoneInfo("Europe/Istanbul")
_CENTS = Decimal("0.01")

SUCCESS, EMPTY, FAILED = "success", "empty", "failed"


@dataclass(frozen=True)
class ResultRow:
    product_name: str
    price: Decimal
    category_number: str
    sub_category_number: str

    @classmethod
    def for_category(cls, category: Category, product_name: str, price: Decimal) -> "ResultRow":
        """Category fields always come from CPI_category_11.csv, never from the source."""
        return cls(product_name, price, category.category_number, category.code)


@dataclass
class CategoryOutcome:
    """What one scraper reports for one terminal category.

    ``success`` needs at least one row, ``empty`` means the sources were read
    completely and nothing matched, ``failed`` means the result is unknown.
    """
    status: str
    rows: list[ResultRow] = field(default_factory=list)
    message: str = ""

    @classmethod
    def failed(cls, message: str) -> "CategoryOutcome":
        return cls(FAILED, [], message)


def capture_run_date(now: datetime | None = None) -> date:
    """The run's date in Europe/Istanbul; captured once per run."""
    moment = now if now is not None else datetime.now(ISTANBUL)
    if moment.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    return moment.astimezone(ISTANBUL).date()


def result_path(category: Category, data_root: Path, run_date: date) -> Path:
    return category.folder(data_root) / f"{safe_name(category.short_name)}-{run_date:%Y-%m-%d}.csv"


def format_price(price: Decimal) -> str:
    return format(price.quantize(_CENTS, rounding=ROUND_HALF_UP), ".2f")


def validate_rows(rows: list[ResultRow], category: Category) -> list[str]:
    """Return problems that make the rows unfit for this category's CSV."""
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
        if row.category_number != category.category_number:
            problems.append(f"row {index}: category_number {row.category_number!r} is not "
                            f"{category.category_number!r}")
        if row.sub_category_number != category.code:
            problems.append(f"row {index}: sub_category_number {row.sub_category_number!r} is not {category.code!r}")
    return problems


def write_result_csv(path: Path, rows: list[ResultRow]) -> None:
    """Write the CSV atomically: an existing file is replaced only on success.

    UTF-8 without a byte-order mark, comma delimited, standard quoting.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", dir=path.parent,
                                         prefix="." + path.stem[:40] + ".", suffix=".tmp",
                                         delete=False) as handle:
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
