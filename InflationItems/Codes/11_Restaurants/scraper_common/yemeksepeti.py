"""Branch menus from Yemeksepeti (www.yemeksepeti.com), a Turkish food-delivery platform.

Used for chains whose own websites publish no prices or refuse access. A
public branch page (``/restaurant/<code>/<slug>``, allowed by robots.txt)
carries the whole menu in the page itself, as the state the page renders
from (``window.__PROVIDER_PROPS__`` -> ``apollo.initialState``). One page per
chain is read; no login, cookie or JavaScript is used.

Prices are the branch's regular menu prices for delivery, in TRY with VAT
included. Platform-wide vouchers are not applied; a discount that the
restaurant itself writes into the menu ("395 TL yerine 329 TL") is the menu
price.
"""
from __future__ import annotations

from decimal import Decimal
import json
import re
import time

from .http import FetchError, SourceBlockedError
from .menus import MenuItem, menu_rows, summary
from .output import EMPTY, Outcome
from .prices import parse_price
from .text import fold, tidy

_APOLLO = 'apollo:{"initialState":'
_VENDOR = "window.__PRELOADED_STATE__="
# JavaScript ``undefined`` where JSON needs a value.
_UNDEFINED = re.compile(r"([:\[,]\s*)undefined(?=\s*[,\]}])")
# Platform sections that repeat products from the restaurant's own sections.
_PLATFORM_SECTIONS = re.compile(r"populer|popular|yemeksepeti ozel|sana ozel|onerilen")


def _js_object(page: str, marker: str) -> dict:
    start = page.find(marker)
    if start < 0:
        raise ValueError(f"page has no {marker.split('=')[0].strip('{:')!r} data")
    text = _UNDEFINED.sub(r"\1null", page[start + len(marker):])
    value, _ = json.JSONDecoder().raw_decode(text)
    if not isinstance(value, dict):
        raise ValueError("unexpected page data")
    return value


def vendor_info(page: str) -> dict:
    return (_js_object(page, _VENDOR).get("vendor") or {}).get("data") or {}


def parse_menu(page: str) -> list[MenuItem]:
    """Every product with a price in the branch's menu sections."""
    state = _js_object(page, _APOLLO)
    items, seen = [], set()
    categories = [value for key, value in state.items() if key.startswith("RestaurantMenuCategory:")]
    # Restaurant sections first, so a product repeated in a platform section
    # keeps its own section.
    categories.sort(key=lambda c: bool(_PLATFORM_SECTIONS.search(fold(c.get("title")))))
    for category in categories:
        section = tidy(category.get("title"))
        for ref in category.get("products") or []:
            key = (ref or {}).get("__ref")
            product = state.get(key) or {}
            if not product or key in seen:
                continue
            seen.add(key)
            title = tidy(product.get("title"))
            variations = [state.get((v or {}).get("__ref")) or {} for v in product.get("variations") or []]
            for variation in variations or [{}]:
                label = tidy(variation.get("name") or variation.get("title") or "")
                name = f"{title} ({label})" if label and len(variations) > 1 else title
                price = parse_price(variation.get("price"))
                # Yemeksepeti's own "isBundle" flag also marks single plates
                # served with sides, so set menus are recognised by name and
                # section instead (classification.BUNDLE).
                items.append(MenuItem(name, section, price if isinstance(price, Decimal) else None,
                                      unavailable=bool(product.get("isSoldOut"))))
    return items


def _read(context, url: str, attempts: int, wait: float, sleep) -> tuple[dict, list[MenuItem]]:
    """The branch's data and menu. Yemeksepeti sometimes sends the page
    without its data ("loading": true) for the browser to fetch; that page
    is asked for again, ``wait`` seconds later, up to ``attempts`` times."""
    for attempt in range(1, attempts + 1):
        page = context.client.get(url)
        state = _js_object(page, _VENDOR).get("vendor") or {}
        if state.get("data") or not state.get("loading") or attempt == attempts:
            return state.get("data") or {}, parse_menu(page) if state.get("data") else []
        context.log(f"[yemeksepeti] {url}: page came without its menu data; asking again in {wait:.0f} s")
        sleep(wait)
    raise AssertionError("unreachable")


def collect_branch(context, *, brand: str, url: str, expect: str,
                   section_codes: dict[str, str] | None = None, name_codes: dict[str, str] | None = None,
                   extra_codes: set[str] = frozenset(), section_overrides: dict[str, str | None] | None = None,
                   attempts: int = 3, wait: float = 30.0,
                   sleep=time.sleep) -> Outcome:
    """Read one branch page and classify its menu.

    ``expect``: folded text the branch name must contain (the page could
    otherwise show a different restaurant after a redirect or a takeover).
    """
    ref = url.split("://", 1)[1].rstrip("/")
    try:
        vendor, items = _read(context, url, attempts, wait, sleep)
    except SourceBlockedError as error:
        return Outcome.failed(f"Yemeksepeti refused access, not retried: {error}")
    except (FetchError, ValueError, KeyError, TypeError) as error:
        return Outcome.failed(f"could not read {ref}: {type(error).__name__}: {error}")
    name = tidy(vendor.get("name"))
    if not vendor:
        return Outcome.failed(f"{ref}: the page came without its restaurant data {attempts} times "
                              "(or redirected to another page)")
    if expect not in fold(name):
        return Outcome.failed(f"{ref} shows {name or 'no restaurant'!r}, not {brand}")
    if vendor.get("is_active") is False:
        return Outcome.failed(f"{ref}: the branch is no longer active on Yemeksepeti")
    if not items:
        return Outcome.failed(f"{ref}: no menu found on the page")
    branch = tidy(" ".join(filter(None, [vendor.get("address"), (vendor.get("city") or {}).get("name")])))
    rows, reasons = menu_rows(context, brand, items, f"yemeksepeti.com branch {vendor.get('code') or ''}".strip(),
                             section_codes, name_codes, extra_codes, section_overrides)
    context.log(f"[{brand}] {branch or ref}: {summary(reasons)}")
    if not rows:
        return Outcome(EMPTY, [], f"no classifiable items ({summary(reasons)}) at {ref}")
    return Outcome.from_rows(rows, f"{summary(reasons)}; Yemeksepeti branch {ref}", "")
