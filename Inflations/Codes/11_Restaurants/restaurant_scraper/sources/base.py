"""Record type returned by the menu source parsers."""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any


@dataclass
class PriceRow:
    """One published menu item. ``details`` carries the source's own fields:
    restaurant, restaurant_id, product_id, product_name, category (the menu
    section), description, currency."""
    name: str
    price: Decimal
    source_url: str = ""
    details: dict[str, Any] = field(default_factory=dict)
