"""Strict parsing of one positive price from machine fields or display labels."""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import math
import re
from typing import Any

from .text import tidy

# A token is one contiguous amount, possibly with conventional 3-digit space
# grouping. This deliberately does not merge independent numbers such as 100 20.
_NUMBER = re.compile(r"(?<![\w.,])[-+]?\d+(?:[.,]\d+)*(?:[   ]\d{3})*(?:[.,]\d+)*(?![\w.,])")


def _positive(value: Decimal) -> Decimal | None:
    return value if value.is_finite() and value > 0 else None


def _parse_token(token: str) -> Decimal | None:
    if token.startswith("-"):
        return None
    token = token.lstrip("+")
    # Validate space grouping before removing it.
    if " " in token:
        if not re.fullmatch(r"\d{1,3}(?: \d{3})+(?:[.,]\d{1,2})?", token):
            return None
        token = token.replace(" ", "")
    if "," in token and "." in token:
        # The last separator is decimal; the other must be valid grouping.
        decimal_sep = "," if token.rfind(",") > token.rfind(".") else "."
        group_sep = "." if decimal_sep == "," else ","
        integer, fraction = token.rsplit(decimal_sep, 1)
        if len(fraction) not in (1, 2) or not fraction.isdigit():
            return None
        if not re.fullmatch(r"\d{1,3}(?:" + re.escape(group_sep) + r"\d{3})+", integer):
            return None
        token = integer.replace(group_sep, "") + "." + fraction
    elif "," in token or "." in token:
        separator = "," if "," in token else "."
        parts = token.split(separator)
        if len(parts) == 2 and len(parts[1]) in (1, 2):
            token = parts[0] + "." + parts[1]
        elif 1 <= len(parts[0]) <= 3 and all(len(part) == 3 for part in parts[1:]):
            token = "".join(parts)
        else:
            return None
    try:
        return _positive(Decimal(token))
    except InvalidOperation:
        return None


def parse_price(value: Any) -> Decimal | None:
    """Parse a single positive amount; return None for absent/ambiguous values.

    Numeric JSON values retain their decimal meaning. Display strings support
    Turkish grouping (``1.234,56 TL``), plain decimals (``1234.56``), and English
    grouping (``1,234.56``). Two amounts in one label are intentionally rejected;
    callers must select the current-price element first. Percentages are never
    accepted as amounts. A price followed by a separate discount is accepted.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, Decimal):
        return _positive(value)
    if isinstance(value, (int, float)):
        if isinstance(value, float) and not math.isfinite(value):
            return None
        try:
            return _positive(Decimal(str(value)))
        except InvalidOperation:
            return None
    if not isinstance(value, str):
        return None
    label = tidy(value).replace("−", "-")
    if not label:
        return None
    candidates = []
    for match in _NUMBER.finditer(label):
        before = label[: match.start()].rstrip()
        after = label[match.end() :].lstrip()
        if before.endswith("%") or after.startswith("%") or re.search(r"yüzde\s*$", before, re.I):
            continue
        candidates.append(match.group())
    if len(candidates) != 1:
        return None
    return _parse_token(candidates[0])
