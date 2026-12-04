"""University dormitory fees from the universities' own fee tables.

Each source is an official page with an HTML table of fees per dormitory and
room type, described in the provider's scraper.py (``SOURCE``). One generic
reader handles the tables; the source names the fee column, the column with
the dormitory name and the columns to leave out of the room description.

Every fee is converted to TRY per person per month: the published fee divided
by the months it covers (``months``). A fee given for a whole room with a
per-person breakdown, such as "13.680 TL (4.560+4.560+4.560)", uses the
breakdown.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
import re

from bs4 import BeautifulSoup

from .classification import DORMITORY_CODES
from .http import FetchError, SourceBlockedError
from .output import EMPTY, Outcome, ResultRow
from .prices import parse_price
from .tables import html_tables
from .text import fold, tidy

CENT = Decimal("0.01")
_YEAR_PAIR = re.compile(r"\b(20\d\d)\s*[-–—/]\s*(20\d\d)\b")
_BREAKDOWN = re.compile(r"\(\s*([\d.,]+(?:\s*\+\s*[\d.,]+)+)\s*\)")


@dataclass(frozen=True)
class DormSource:
    university: str
    url: str
    fee_column: str                 # pattern for the fee column header (folded text)
    basis: str                      # what one fee covers: "month", "semester", "academic year"
    months: Decimal                 # months covered by one fee
    dorm_column: str | None = None  # pattern for the dormitory-name column header
    dorm: str = ""                  # dormitory name when the table has no such column
    table_labels: tuple[str, ...] = ()   # dormitory names for successive fee tables (campuses)
    skip_columns: str | None = None      # header pattern of columns left out of the room description
    skip_rows: str | None = None         # "dormitory room" pattern of rows that are not student fees

    @classmethod
    def from_adapter(cls, raw: dict) -> "DormSource":
        source = cls(**{**raw, "months": Decimal(str(raw["months"])),
                        "table_labels": tuple(raw.get("table_labels", ()))})
        if source.months <= 0 or not source.url.startswith("https://"):
            raise ValueError(f"invalid dormitory source {source.university}: months and https URL required")
        if not source.dorm_column and not source.dorm and not source.table_labels:
            raise ValueError(f"{source.university}: give dorm_column, dorm or table_labels")
        return source

    @property
    def ref(self) -> str:
        return self.url.split("://", 1)[1].rstrip("/")


@dataclass(frozen=True)
class DormFee:
    dorm: str
    room: str
    fee: Decimal          # per person, for ``basis`` as published
    fee_text: str         # the table cell, for the audit


def fee_amount(text: str) -> Decimal | None:
    """One TRY amount from a fee cell: "4.290 TL", "₺43.200", "375.000.-TL", "161.200TL"."""
    main = _BREAKDOWN.sub(" ", text).replace(".-", " ")
    main = re.sub(r"(\d)\s*(TL|₺)", r"\1 \2", main)
    main = re.sub(r"(₺)\s*(\d)", r"\1 \2", main)
    return parse_price(main)


def per_person_breakdown(text: str) -> Decimal | None:
    """The per-person share of "13.680 TL (4.560+4.560+4.560)", or None."""
    match = _BREAKDOWN.search(text)
    if not match:
        return None
    parts = [parse_price(part) for part in match.group(1).split("+")]
    if len(parts) < 2 or any(part is None for part in parts):
        return None
    return sum(parts) / len(parts)


def academic_year(page: str) -> str | None:
    """Latest academic year named on the page ("2026-2027", "2026 – 2027")."""
    soup = BeautifulSoup(page, "html.parser")
    for tag in soup(["script", "style", "noscript", "template"]):
        tag.decompose()
    years = [int(a) for a, b in _YEAR_PAIR.findall(soup.get_text(" ")) if int(b) == int(a) + 1]
    return f"{max(years)}-{max(years) + 1}" if years else None


def current_academic_start(run_date: date) -> int:
    """First calendar year of the academic year in progress (it starts in September)."""
    return run_date.year if run_date.month >= 9 else run_date.year - 1


def _header(grid: list[list[str]], pattern: str) -> tuple[int, int] | None:
    for row_index, row in enumerate(grid[:4]):
        for column, cell in enumerate(row):
            if re.search(pattern, fold(cell)):
                return row_index, column
    return None


def parse_fees(source: DormSource, page: str) -> list[DormFee]:
    """Every per-person fee in the source's fee tables, as published."""
    fees: list[DormFee] = []
    matched = 0
    for grid in html_tables(page):
        found = _header(grid, source.fee_column)
        if found is None:
            continue
        header_row, fee_col = found
        header = grid[header_row]
        table_label = source.table_labels[matched] if matched < len(source.table_labels) else ""
        matched += 1
        dorm_col = None
        if source.dorm_column:
            dorm_col = next((i for i, cell in enumerate(header) if re.search(source.dorm_column, fold(cell))), None)
            if dorm_col is None:
                raise ValueError(f"{source.university}: no column matching {source.dorm_column!r}")
        label_cols = [i for i, cell in enumerate(header)
                      if i not in (fee_col, dorm_col)
                      and not (source.skip_columns and re.search(source.skip_columns, fold(cell)))]
        section, carried = "", {}
        for row in grid[header_row + 1:]:
            if fold(row[fee_col]) == fold(header[fee_col]):
                continue   # repeated header
            amount = fee_amount(row[fee_col])
            if amount is None:
                texts = list(dict.fromkeys(cell for cell in row if cell))
                if len(texts) == 1:
                    section = texts[0]   # a heading row such as "ODA TİPİ 1 KİŞİLİK"
                continue
            parts = [section]
            for column in label_cols:
                if row[column]:
                    carried[column] = row[column]
                parts.append(carried.get(column, ""))
            room = " ".join(dict.fromkeys(part for part in parts if part))
            dorm = (row[dorm_col] if dorm_col is not None else "") or table_label or source.dorm
            if not room or (source.skip_rows and re.search(source.skip_rows, fold(f"{dorm} {room}"))):
                continue
            fee = per_person_breakdown(row[fee_col]) or amount
            fees.append(DormFee(tidy(dorm), tidy(room), fee, row[fee_col]))
    return fees


def monthly(fee: Decimal, source: DormSource) -> Decimal:
    return (fee / source.months).quantize(CENT)


def _tl(amount: Decimal) -> str:
    whole = amount.quantize(Decimal("1")) if amount == amount.to_integral() else amount.quantize(CENT)
    text = f"{whole:,}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{text} TL"


def label(source: DormSource, fee: DormFee, year: str) -> str:
    if source.months == 1 and source.basis == "month":
        basis = "monthly fee per person"
    else:
        basis = (f"per {source.basis} ÷ {source.months.normalize():f} months, per person")
    return f"{source.university} | {fee.dorm} | {fee.room} | {basis} | current academic year | {source.ref}"


def collect_university(context, source: dict, *, ownership: str) -> Outcome:
    """Every current per-person monthly fee on one university's fee page.

    ``ownership``: "public" (state university) or "private" (foundation
    university); it picks the dormitory code from the classification.
    A fee table for an earlier academic year is not used: the run reports
    the provider as empty until the university updates its page.
    """
    code = DORMITORY_CODES[ownership]
    dorm = DormSource.from_adapter(source)
    try:
        page = context.client.get(dorm.url)
        fees = parse_fees(dorm, page)
    except SourceBlockedError as error:
        return Outcome.failed(f"{dorm.ref} refused access, not retried: {error}")
    except (FetchError, ValueError, KeyError, TypeError, AttributeError) as error:
        return Outcome.failed(f"could not read {dorm.ref}: {type(error).__name__}: {error}")
    if not fees:
        return Outcome.failed(f"no fee table found on {dorm.ref} (has the page layout changed?)")
    year = academic_year(page)
    current = current_academic_start(context.run_date)
    usable = year is not None and int(year[:4]) in (current, current + 1)
    rows: list[ResultRow] = []
    seen: dict[str, set[Decimal]] = {}
    for fee in fees:
        price = monthly(fee.fee, dorm)
        context.note(item=f"{fee.dorm} | {fee.room}", price=price, code=code,
                     result="kept" if usable else "outdated_table", published=f"{year}; {fee.fee_text}")
        if not usable:
            continue
        text = label(dorm, fee, year)
        prices = seen.setdefault(text, set())
        if price in prices:
            continue
        prices.add(price)
        rows.append(ResultRow(text if len(prices) == 1 else f"{text} (row {len(prices)})", price, code))
    if not usable:
        return Outcome(EMPTY, [], f"fee table on {dorm.ref} is for {year or 'an unstated year'}, "
                                  f"not {current}-{current + 1}; not used")
    context.log(f"[{dorm.university}] {len(rows)} fees ({year})")
    return Outcome.from_rows(rows, f"{len(rows)} fees for {year}, per person per month", "")
