"""Read HTML tables into rectangular grids of cell texts.

Fee tables on university pages merge cells (a dormitory name spanning
several room rows, a header spanning two columns). ``html_tables`` repeats a
merged cell's text in every row and column it covers, so each grid row lists
all of its values in column order.
"""
from __future__ import annotations

from bs4 import BeautifulSoup

from .text import tidy


def _span(cell, attribute: str) -> int:
    try:
        return max(1, min(int(str(cell.get(attribute, 1)).strip() or 1), 100))
    except ValueError:
        return 1


def html_tables(markup: str) -> list[list[list[str]]]:
    """Every ``<table>`` in ``markup`` as rows of cell texts, merged cells expanded.

    Rows without any cells (spacers) are dropped; rows shorter than the
    widest row are padded with empty strings.
    """
    soup = BeautifulSoup(markup, "html.parser")
    grids = []
    for table in soup.find_all("table"):
        grid: list[list[str]] = []
        pending: dict[int, tuple[int, str]] = {}   # column -> (rows still covered, text)
        for tr in table.find_all("tr"):
            if tr.find_parent("table") is not table:
                continue   # rows of a nested table belong to that table
            row: list[str] = []
            cells = iter(tr.find_all(["td", "th"], recursive=False))
            column = 0
            cell = next(cells, None)
            while cell is not None or column in pending:
                if column in pending:
                    remaining, text = pending[column]
                    row.append(text)
                    if remaining > 1:
                        pending[column] = (remaining - 1, text)
                    else:
                        del pending[column]
                    column += 1
                    continue
                text = tidy(cell.get_text(" ", strip=True))
                rowspan, colspan = _span(cell, "rowspan"), _span(cell, "colspan")
                for _ in range(colspan):
                    row.append(text)
                    if rowspan > 1:
                        pending[column] = (rowspan - 1, text)
                    column += 1
                cell = next(cells, None)
            if any(row):
                grid.append(row)
        width = max((len(row) for row in grid), default=0)
        grids.append([row + [""] * (width - len(row)) for row in grid])
    return grids
