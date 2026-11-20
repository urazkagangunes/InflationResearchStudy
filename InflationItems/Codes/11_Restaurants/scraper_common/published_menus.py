"""Strict parsers for public university tariffs and a restaurant's beer menu.

The dated CSV is an observation of the menu published on the collection day;
it is not evidence of a transaction or of a price change on that date. Source
URLs and the source's update date (when available) go to the normal audit/log.
"""
from __future__ import annotations

from datetime import date
from decimal import Decimal
import re

from bs4 import BeautifulSoup

from .output import Outcome, ResultRow
from .tables import html_tables
from .text import fold, tidy

_PRICE = re.compile(r"(?:₺\s*)?([0-9]+(?:\.[0-9]{3})*(?:,[0-9]{1,2})?)\s*(?:TL|₺)?", re.I)


def menu_price(text: str) -> Decimal:
    """One Turkish-lira amount, never a range, a starting price, or two prices."""
    match = _PRICE.fullmatch(tidy(text))
    if match is None:
        raise ValueError(f"Expected one explicit TL price, got {text!r}")
    value = Decimal(match.group(1).replace(".", "").replace(",", "."))
    if value <= 0:
        raise ValueError(f"Non-positive menu price: {text!r}")
    return value


def _one_table(markup: str, *, width: int, header: str) -> list[list[str]]:
    matches = [grid for grid in html_tables(markup)
               if grid and len(grid[0]) == width
               and header in fold(" ".join(" ".join(row) for row in grid[:2]))]
    if len(matches) != 1:
        raise ValueError(f"Expected one {width}-column {header!r} price table, found {len(matches)}")
    return matches[0]


def parse_akdeniz(markup: str, observed: date) -> tuple[list[ResultRow], str]:
    text = fold(BeautifulSoup(markup, "html.parser").get_text(" ", strip=True))
    if "kantin fiyatlari" not in text:
        raise ValueError("The source is no longer identified as a canteen price list")
    updated = re.search(r"son guncelleme\s*:\s*(\d{1,2})\.(\d{1,2})\.(\d{4})", text)
    if updated is None:
        raise ValueError("Akdeniz source update date is missing")
    day, month, year = map(int, updated.groups())
    published = date(year, month, day)
    if published > observed:
        raise ValueError("Akdeniz source update date is in the future")
    table = _one_table(markup, width=2, header="urun adi")
    rows = []
    for name, amount in table:
        item = fold(name)
        code = "1112108" if item.startswith("tost ") else "1112120" if item == "cay" else None
        if code:
            rows.append(ResultRow(f"Akdeniz Üniversitesi Kantin | {name}", menu_price(amount), code))
    if not (2 <= len(rows) <= 40) or {row.sub_category_number for row in rows} != {"1112108", "1112120"}:
        raise ValueError("Expected both canteen toast and tea; no partial CSV written")
    return rows, published.isoformat()


def parse_bingol_simit(markup: str) -> list[ResultRow]:
    soup = BeautifulSoup(markup, "html.parser")
    headings = {fold(tag.get_text(" ", strip=True)) for tag in soup.find_all(["h1", "h2", "h3"])}
    if "kampus borek ve pide fiyat listesi" not in headings:
        raise ValueError("The Bingöl campus outlet heading changed")
    table = _one_table(markup, width=4, header="adana boregi")
    # Two side-by-side lists: the left pair is food, the right pair is drinks.
    # Only the standalone Simit row is in scope, not Poğaça or a bundled label.
    matched = [(row[0], row[1]) for row in table if fold(row[0]) == "simit"]
    if len(matched) != 1:
        raise ValueError(f"Expected one standalone campus simit price, found {len(matched)}")
    name, amount = matched[0]
    return [ResultRow(f"Bingöl Üniversitesi Kampüs Börek ve Pide | {name}", menu_price(amount), "1112113")]


def parse_publin_beers(markup: str) -> list[ResultRow]:
    soup = BeautifulSoup(markup, "html.parser")
    sections = [section for section in soup.select("section.menu-section")
                if section.find("h2") and fold(section.find("h2").get_text(" ", strip=True)) == "biralar"]
    if len(sections) != 1:
        raise ValueError(f"Expected one beer menu section, found {len(sections)}")
    items = sections[0].select("li.menu-item")
    if not (1 <= len(items) <= 100):
        raise ValueError("Beer menu is empty or its layout changed")
    rows = []
    for item in items:
        names, prices = item.select(".menu-item-name"), item.select(".menu-item-price")
        if len(names) != 1 or len(prices) != 1:
            raise ValueError("Beer item has an ambiguous name or price")
        name = tidy(names[0].get_text(" ", strip=True))
        if not name:
            raise ValueError("Empty beer name")
        if re.search(r"alkolsuz|non.?alcohol|alcohol.?free|\b0[.,]0\b", fold(name)):
            continue
        if not re.search(r"\b\d+(?:[.,]\d+)?\s*(?:cl|ml|lt|l)\b", fold(name)):
            raise ValueError(f"Beer serving size missing: {name!r}")
        rows.append(ResultRow(f"Publin | {name}", menu_price(prices[0].get_text(" ", strip=True)), "1111156"))
    if not rows:
        raise ValueError("No explicitly priced alcoholic beers remain")
    return rows


def published_outcome(context, rows: list[ResultRow], *, url: str, section: str,
                      source_updated: str = "not published") -> Outcome:
    provenance = (f"source={url}; observed={context.run_date.isoformat()}; "
                  f"source_updated={source_updated}; published menu price, not a transaction quote")
    for row in rows:
        context.note(section=section, item=row.product_name, price=str(row.price),
                     code=row.sub_category_number, result="included", published=provenance)
    return Outcome.from_rows(rows, f"{len(rows)} published menu prices; {provenance}", "No menu rows")
