"""Turn menu items read from a source into classified result rows."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from .classification import classify, compile_names, compile_overrides, compile_sections
from .output import ResultRow
from .text import tidy


@dataclass(frozen=True)
class MenuItem:
    product: str
    section: str
    price: Decimal | None      # None: the source gave no usable TRY price
    is_bundle: bool = False
    unavailable: bool = False  # sold out or not orderable now


def menu_rows(context, brand: str, items: list[MenuItem], source_ref: str,
              section_codes: dict[str, str] | None = None, name_codes: dict[str, str] | None = None,
              extra_codes: set[str] = frozenset(), section_overrides: dict[str, str | None] | None = None
              ) -> tuple[list[ResultRow], dict[str, int]]:
    """Classify every item; return the rows kept and a count per reason.

    ``product_name`` is ``<brand> | <product> | <menu section> | <source>``.
    A product listed twice at different prices keeps both, numbered.
    """
    sections = compile_sections(section_codes)
    names = compile_names(name_codes, extra_codes)
    overrides = compile_overrides(section_overrides)
    rows: list[ResultRow] = []
    reasons: dict[str, int] = {}
    seen: dict[str, set[Decimal]] = {}
    for item in items:
        if item.price is None:
            result, code = "no_price", None
        elif item.unavailable:
            result, code = "unavailable", None
        else:
            match = classify(item.product, item.section, sections=sections, names=names, overrides=overrides,
                             is_bundle=item.is_bundle)
            result, code = match.reason, match.code
        reasons[result] = reasons.get(result, 0) + 1
        context.note(item=item.product, section=item.section, price=item.price, code=code or "", result=result)
        if code is None:
            continue
        base = " | ".join(part for part in (brand, tidy(item.product), tidy(item.section), source_ref) if part)
        prices = seen.setdefault(base, set())
        if item.price in prices:
            continue
        prices.add(item.price)
        name = base if len(prices) == 1 else f"{base} ({len(prices)})"
        rows.append(ResultRow(name, item.price, code))
    return rows, reasons


def summary(reasons: dict[str, int]) -> str:
    kept = sum(count for reason, count in reasons.items() if reason.startswith("matched"))
    left = ", ".join(f"{reason} {count}" for reason, count in sorted(reasons.items())
                     if not reason.startswith("matched"))
    return f"{kept} of {sum(reasons.values())} menu items priced" + (f"; left out: {left}" if left else "")
