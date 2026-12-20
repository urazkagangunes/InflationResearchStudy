"""
Arçelik (arcelik.com.tr) scraper, also used by Beko (../Beko/beko_scraper.py).

arcelik.com.tr and beko.com.tr run the same Arçelik Global SAP Commerce (Hybris) storefront. Its JSON
API (``/ws/v2/...``, OCC) answers 403 from Akamai to a plain request and robots.txt disallows it;
no other JSON listing endpoint was found (``/<slug>/results`` and ``/<slug>/productList`` give 404).
So this scraper parses the server-rendered category pages (HTML, last resort):

    GET https://www.arcelik.com.tr/<category-slug>?page=N        (N from 1; no parameter = page 1)

20 cards per page. Each product card is a ``div.prd-inner`` with ``data-product-code`` /
``data-product-hierarchy`` attributes, the name in ``.prd-name .t``, the shop price in ``.prd-price .prc``
and the Oliz (financing) price in ``.prc-third``. The page carries a hidden pagination span with
``numberOfPages`` and ``totalNumberOfResults``; the scraper reads every page up to ``numberOfPages``.
Pages are 1-based: ``?page=0`` and ``?page=1`` both return page 1 (checked live 2026-12-18).

A top-menu page (``/televizyon``, ``/elektronik``, ``/beyaz-esya``, ...) lists every product of its
branch (checked: /televizyon's 49 products include the 12 of /hotel-tv), so only top-level pages are
crawled. Default = the TÜİK 08 branches (``Site.roots``: televizyon, elektronik, plus
``televizyon-aksesuarlari``); cross-sell cards whose ``data-product-hierarchy`` starts in a non-08 branch
are dropped. ``--all-categories`` crawls every top-menu entry of the home page (white goods, built-in,
small appliances, heating / cooling, ...) and keeps everything.

Output: InflationItems/Datas/08_Communication/Arcelik/arcelik_YYYY-MM-DD.csv
"""

import argparse
import csv
import logging
import os
import re
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from html import unescape
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup
from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
PAGINATION_RE = re.compile(r'"numberOfPages"\s*:\s*"(\d+)".*?"totalNumberOfResults"\s*:\s*"(\d+)"', re.S)


@dataclass
class Site:
    store: str                      # folder / file name: Arcelik -> arcelik_YYYY-MM-DD.csv
    base_url: str
    roots: list                     # top-menu slugs scraped by default (TÜİK 08)
    extra_categories: list = field(default_factory=list)     # other slugs scraped by default
    fallback_categories: list = field(default_factory=list)  # used when the menu can't be read


ARCELIK = Site(
    store="Arcelik",
    base_url="https://www.arcelik.com.tr",
    roots=["televizyon", "elektronik"],
    extra_categories=["televizyon-aksesuarlari"],
    fallback_categories=["televizyon", "elektronik", "televizyon-aksesuarlari"],
)

# Top-level menu entries that are not division 08 (cross-sell cards from them are dropped).
SKIP_TOP = {"beyaz esya", "ankastre", "kucuk ev aletleri", "isitma sogutma", "su sebili su aritma",
            "su aritma cihazi", "evcil hayvan urunleri", "yedek parca ve aksesuar", "ek garanti"}

# The site's own category (hierarchy + slug, normalized) -> TÜİK item. First match wins; no match = name only.
# The name rule still wins when it says accessory / peripheral / not-in-basket (see Teknosa).
SITE_RULES = [(re.compile(p), code) for p, code in [
    (r" aksesuar| kilif| sarj| kablo| powerbank", tuik08.ACCESSORIES),
    (r" sabit telefon| telsiz| dect", tuik08.OTHER_DEVICES),
    (r" monitor| klavye| mouse| yazici| depolama| modem", tuik08.PERIPHERALS),
    (r" telefon| iphone| android", tuik08.MOBILE_PHONE),
    (r" laptop| notebook| bilgisayar| tablet| ipad| macbook", tuik08.COMPUTER),
    (r" akilli saat| giyilebilir| bileklik| watch", tuik08.OTHER_DEVICES),
    (r" kulaklik| hoparlor| ses| soundbar| muzik| projeksiyon| projektor| radyo", tuik08.AUDIO_VIDEO),
    (r" televizyon| tv | oled| qled| led ", tuik08.TELEVISION),
]]
# Only an explicit accessory / peripheral name beats the site category; "0" from the name rule usually
# means "unknown model name" (e.g. "Tecno Camon 50 Ultra" under Android Telefon Modelleri).
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "site_category", "regular_price", "oliz_price", "product_code", "url",
]

log = logging.getLogger("arcelik")


def output_file(store):
    # Klasör yolu (önceki scraper'larla aynı mantık): <repo>/InflationItems/Datas/08_Communication/<Store>/
    here = os.path.abspath(__file__)
    base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(here))))
    data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", store)
    return data_dir, os.path.join(data_dir, f"{store.lower()}_{datetime.now().strftime('%Y-%m-%d')}.csv")


def fetch(session, url, referer=None):
    """Returns the HTML of one page, '' for a 404, or None after all retries fail."""
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(url, headers={"Referer": referer} if referer else None, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r):
                if blockwait.wait(f"{url}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                return None
            if r.status_code == 404:
                return ""
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except Exception as e:  # curl_cffi errors
            log.warning("%s attempt %d/%d failed: %s", url, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def norm(text):
    return tuik08._norm(text)


def slug_of(href):
    path = urlparse(href or "").path.strip("/")
    return path if path and "/" not in path else ""


def parse_tl(text):
    """'56.399 TL' -> 56399.0, '1.299,90 TL' -> 1299.9"""
    s = re.sub(r"[^0-9.,]", "", text or "")
    if not s:
        return None
    s = s.replace(".", "").replace(",", ".") if "," in s else s.replace(".", "")
    try:
        return round(float(s), 2)
    except ValueError:
        return None


def parse_cards(html, base_url):
    """Product dicts of one category page."""
    soup = BeautifulSoup(html, "html.parser")
    cards = []
    for card in soup.select("div.prd-inner"):
        code_node = card.select_one("[data-product-code]")
        code = code_node.get("data-product-code", "") if code_node else ""
        hierarchy = ""
        for node in card.select("[data-product-hierarchy]"):
            hierarchy = (node.get("data-product-hierarchy") or "").strip()
            if hierarchy:
                break
        link = card.select_one(".prd-detail a[href]") or card.select_one("a.js-prd-url[href]")
        if link is None:
            link = next((x for x in card.select("a[href]") if not x["href"].lower().endswith(".pdf")), None)
        name_node = card.select_one(".prd-name .t") or card.select_one(".prd-name") or card.select_one("h2")
        name = name_node.get_text(" ", strip=True) if name_node else ""
        if not name and link is not None:
            name = (link.get("aria-label") or "").replace("ürün detaylarını incele", "").strip()
        prices = [p for p in (parse_tl(x.get_text()) for x in card.select(".prd-price .prc")) if p]
        oliz = next((p for p in (parse_tl(x.get_text()) for x in card.select(".prc-third")) if p), None)
        cards.append({
            "name": re.sub(r"\s+", " ", name),
            "code": code,
            "hierarchy": hierarchy,
            "url": urljoin(base_url, link["href"]) if link is not None else "",
            "price": prices[0] if prices else None,
            "regular_price": max(prices) if prices else None,
            "oliz_price": oliz if oliz and (not prices or oliz != prices[0]) else None,
        })
    return cards


def classify(name, hierarchy, slug):
    hint = f"{hierarchy.replace('/', ' ')} {slug.replace('-', ' ')}"
    text = norm(hint)
    site = None
    for rule, code in SITE_RULES:
        if rule.search(text):
            site = code
            break
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def off_scope(hierarchy):
    top = re.split(r"\s*/\s*|\s*>\s*", hierarchy or "")[0]
    return norm(top).strip() in SKIP_TOP


def root_categories(html):
    """[(slug, label, [child slugs])] of every top-menu entry (the whole site)."""
    soup = BeautifulSoup(html, "html.parser")
    out, seen = [], set()
    for lv1 in soup.select("li.lv1-li"):
        a = lv1.find("a", href=True)
        root = slug_of(a["href"]) if a else ""
        label = a.get_text(" ", strip=True) if a else ""
        if not root or root in seen or not label:  # no label = brand-logo menu (Beko: /grundig gives 500)
            continue
        seen.add(root)
        kids = [slug_of(x["href"]) for x in lv1.select("ul.lv-2 a[href], ul.lv-3 a[href]")]
        out.append((root, label, [k for k in kids if k and k != root]))
    return out


def page_info(html):
    """(numberOfPages, totalNumberOfResults) from the hidden pagination span, or (None, None)."""
    m = PAGINATION_RE.search(unescape(html or ""))
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def crawl_category(session, base, slug, label, args, rows, seen, failed, scope_filter):
    """All pages of one category into rows. Returns (cards seen, site total or None, dropped)."""
    dropped, cards_seen, total, pages = 0, 0, None, None
    page = 1
    while True:
        url = f"{base}/{slug}" + (f"?page={page}" if page > 1 else "")
        html = fetch(session, url, referer=f"{base}/{slug}" if page > 1 else base + "/")
        if html is None:
            failed.append(f"{slug} page {page}")
            break
        if page == 1:
            pages, total = page_info(html)
        cards = parse_cards(html, base)
        if not cards:
            if page == 1:
                log.info("%s: no product cards", slug)
            break
        cards_seen += len(cards)
        added = 0
        for c in cards:
            key = c["code"] or c["url"]
            if key in seen or not c["name"] or c["price"] is None:
                continue
            if scope_filter and off_scope(c["hierarchy"]):
                dropped += 1
                continue
            seen.add(key)
            rows.append(tuik08.with_category(
                c["name"], c["price"], classify(c["name"], c["hierarchy"], slug),
                category=label,
                site_category=c["hierarchy"],
                regular_price=c["regular_price"],
                oliz_price=c["oliz_price"],
                product_code=c["code"],
                url=c["url"],
            ))
            added += 1
        log.info("%s page %d/%s: %d cards, %d new (total %d)", slug, page, pages or "?", len(cards), added, len(rows))
        if args.limit and len(rows) >= args.limit:
            break
        if (pages and page >= pages) or (args.max_pages and page >= args.max_pages) or (not pages and not added):
            break
        page += 1
        blockwait.pause(*PAGE_DELAY)
    return cards_seen, total, dropped


def run(site, argv=None):
    parser = argparse.ArgumentParser(description=f"{site.store} scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=0,
                        help="Pages per category, 0 = all pages the site reports (default)")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this category slug, e.g. televizyon (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every top-menu category of the site (white goods, built-in, ... too), not only TÜİK 08")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    base = site.base_url
    home = fetch(session, base + "/")  # home page first (cookies), and the category menu
    blockwait.pause(*PAGE_DELAY)

    # A top-menu page lists every product of its branch (checked: /televizyon has the 49 TVs incl. the
    # 12 /hotel-tv ones), so only the top-level pages are crawled; a child page is used only when the
    # top-level page itself shows no product cards.
    roots = root_categories(home or "")
    if args.category:
        categories = [(s, s, []) for s in args.category]
    elif args.all_categories:
        categories = roots
    else:
        categories = [r for r in roots if r[0] in site.roots] + [(s, s, []) for s in site.extra_categories]
    if not categories:
        log.warning("category menu not found on the home page, using the fallback list")
        categories = [(s, s, []) for s in site.fallback_categories]
    log.info("%d categories: %s", len(categories), ", ".join(c[0] for c in categories))
    scope_filter = not (args.all_categories or args.category)

    rows, seen, failed, dropped, totals = [], set(), [], 0, {}
    for slug, label, kids in categories:
        n, total, d = crawl_category(session, base, slug, label, args, rows, seen, failed, scope_filter)
        dropped += d
        totals[slug] = total
        if not n:
            for kid in kids:
                if args.limit and len(rows) >= args.limit:
                    break
                blockwait.pause(*PAGE_DELAY)
                _, totals[kid], d = crawl_category(session, base, kid, label, args, rows, seen, failed, scope_filter)
                dropped += d
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break
        blockwait.pause(*PAGE_DELAY)

    log.info("site counters: %s", ", ".join(f"{k}={v}" for k, v in totals.items()))
    if failed:
        log.warning("failed requests: %s", ", ".join(failed))
    if dropped:
        log.info("dropped %d cross-sell cards outside division 08", dropped)
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    data_dir, out = output_file(site.store)
    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products to %s; %s", len(rows), out, blockwait.summary())


if __name__ == "__main__":
    run(ARCELIK)
