"""Menu prices from Domino's Pizza Türkiye's own website (www.dominos.com.tr).

The site's sitemaps list every pizza (``sitemap-pizzalar.xml``) and side
product (``sitemap-yanurunler.xml``). Each product page states its price in
two places: a schema.org ``Offer`` and the page's own product data
(``__pizzaDetail_INITIAL_STATE__`` / ``__sideDetail_INITIAL_STATE__``). The
price is used only when both agree.

That price is for the product's default configuration (for pizzas the size
the site preselects, named in ``product_name``) at the site's national price
list (store code 44444, before an address is chosen). Other sizes are shown
only as surcharges and are not recorded. robots.txt allows these pages.
"""
from __future__ import annotations

from decimal import Decimal
import json
import re

from .classification import classify, compile_sections
from .http import FetchError, SourceBlockedError
from .menus import MenuItem, menu_rows, summary
from .output import Outcome
from .prices import parse_price
from .text import tidy

BASE = "https://www.dominos.com.tr"
SITEMAPS = {"Pizzalar": f"{BASE}/sitemap-pizzalar.xml", "Yan Ürünler": f"{BASE}/sitemap-yanurunler.xml"}
_LOC = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>")
_LD_JSON = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S)
_STATE = re.compile(r'<script[^>]*id="__(?:pizza|side)Detail_INITIAL_STATE__"[^>]*>(.*?)</script>', re.S)


def product_urls(sitemap: str) -> list[str]:
    return [url for url in _LOC.findall(sitemap) if url.startswith(BASE + "/") and url.rstrip("/").endswith("urun")]


def slug_text(url: str) -> str:
    """The product's name as written in its address: "coca-cola-330-ml" -> "coca cola 330 ml"."""
    return url[len(BASE) + 1:].split("/", 1)[0].replace("-", " ")


def parse_product(page: str, section: str) -> MenuItem:
    offers = []
    for block in _LD_JSON.findall(page):
        try:
            data = json.loads(block)
        except ValueError:
            continue
        if isinstance(data, dict) and data.get("@type") == "Product":
            offers.append(data.get("offers") or {})
    match = _STATE.search(page)
    if not offers or not match:
        raise ValueError("no product data on the page")
    product = (json.loads(match.group(1)).get("product") or {})
    offer = offers[0]
    title = tidy(product.get("title"))
    if not title:
        raise ValueError("product has no title")
    listed, stated = parse_price(product.get("price")), parse_price(offer.get("price"))
    price = listed if (offer.get("priceCurrency") == "TRY" and listed is not None and listed == stated) else None
    size = next((tidy(s.get("title")) for s in product.get("sizes") or [] if s.get("id") == product.get("sizeCode")), "")
    name = f"{title} ({size})" if size and size.casefold() not in title.casefold() else title
    unavailable = "InStock" not in str(offer.get("availability", "InStock"))
    return MenuItem(name, tidy(product.get("categoryCode")) or section, price, unavailable=unavailable)


def collect(context, *, brand: str = "Domino's", section_codes: dict[str, str] | None = None,
            quick_limit: int = 6) -> Outcome:
    """Every pizza, and every side product whose name classifies (drinks, desserts)."""
    sections = compile_sections(section_codes)
    targets: list[tuple[str, str]] = []
    try:
        for section, sitemap_url in SITEMAPS.items():
            for url in product_urls(context.client.get(sitemap_url)):
                # Skip pages of products that cannot be classified anyway
                # (fries, chicken, sauces); the page name is checked again below.
                if classify(slug_text(url), section, sections=sections).code or section == "Pizzalar":
                    targets.append((section, url))
    except SourceBlockedError as error:
        return Outcome.failed(f"dominos.com.tr refused access, not retried: {error}")
    except FetchError as error:
        return Outcome.failed(f"product list unavailable: {error}")
    if not targets:
        return Outcome.failed("the sitemaps list no products")
    if context.quick:
        targets = targets[:quick_limit]

    items: list[MenuItem] = []
    problems: list[str] = []
    delisted = 0
    for index, (section, url) in enumerate(targets, 1):
        try:
            items.append(parse_product(context.client.get(url), section))
        except SourceBlockedError as error:
            return Outcome.failed(f"dominos.com.tr refused access after {index - 1} products, not retried: {error}")
        except FetchError as error:
            if error.status_code in (404, 410):
                # The sitemap still lists products that are no longer sold.
                delisted += 1
                context.note(item=slug_text(url), section=section, result="delisted")
                continue
            problems.append(f"{url}: {error}")
            context.log(f"[{brand}] {url}: {error}")
        except (ValueError, KeyError, TypeError) as error:
            problems.append(f"{url}: {type(error).__name__}: {error}")
            context.log(f"[{brand}] {url}: {error}")
        if index % 20 == 0:
            context.log(f"[{brand}] {index}/{len(targets)} product pages read")
    if problems:
        # A partial menu would change the mix of items between runs.
        return Outcome.failed(f"{len(problems)} of {len(targets)} product pages unreadable: {problems[0]}")
    unpriced = sum(1 for item in items if item.price is None)
    rows, reasons = menu_rows(context, brand, items, "dominos.com.tr", section_codes)
    context.log(f"[{brand}] {summary(reasons)}")
    note = (f"; {unpriced} without matching prices" if unpriced else "") + (
        f"; {delisted} listed products no longer on the site" if delisted else "")
    return Outcome.from_rows(rows, f"{summary(reasons)} from dominos.com.tr{note}",
                             f"no classifiable products ({summary(reasons)})")
