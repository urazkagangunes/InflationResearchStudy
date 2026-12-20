"""
Teknosa (teknosa.com) scraper — SAP Commerce OCC search API.

teknosa.com runs SAP Commerce (Hybris). The catalogue is the OCC product search:

    GET /occ/v2/teknosa/products/search?query=<filters>&pageSize=N&currentPage=N&fields=...

- Default response is XML; `fields=products(...),pagination` trims it to the fields used here.
- `pageSize` is capped at 15000 (asking 20000 returns pageSize=15000).
- `query=` is empty for the whole catalogue; filters chain with `:`:
  `:relevance:category:116:category:116004` (category), `:relevance:price:500 - 1000 TL arası`
  (price bucket), `:relevance:brand:2328`, `:relevance:seller:teknosa`, attributes ...
  A facet value's `<query><query><value>` is already the next `query` (URL-decoded here with
  `unquote_plus`).

Do NOT page through the whole ~370k result set: the live index re-ranks between requests and page
slices overlap (25 pages of 15000 returned only 286k-303k unique codes; price/newProduct sorts
also overlap). Instead the scraper walks the facet tree: a query with > 15000 results is split by
its facets (the facet counts cover the parent total) and a leaf with <= 15000 results is fetched
in ONE request (`currentPage=0`, no page-slice drift). Rows are still de-duplicated by
`product_code`. When facet counts fall short of the parent total the shortfall is logged; a node
that no facet splits is paged as a fallback.

Works from a fresh session without cookies/browser; curl_cffi with a Chrome fingerprint passes
Cloudflare. Requests are paced with `blockwait.pause` and 403/429/503 wait with `blockwait.py`
(the OCC endpoint does answer 429 when hit rapidly, so requests stay strictly sequential).

`--all-categories` scans the whole catalogue; otherwise the device-level `CATEGORIES` are scanned
(TÜİK 08 subset; `--max-pages` limits each category to 20 products/page). `--max-minutes` stops
between requests and keeps what was collected.

Output: InflationItems/Datas/08_Communication/Teknosa/teknosa_YYYY-MM-DD.csv

Columns: product_name, price, category_number, sub_category_number, product_code
`price` is the REGULAR price: `loyaltyPrice.generalPrice.value` when a TeknoClub (loyalty) price
exists, otherwise the displayed price (`visiblePrice.priceValue`, fallback `price.value`).
"""

import argparse
import csv
import logging
import os
import re
import sys
import time
from datetime import datetime
import xml.etree.ElementTree as ET
from urllib.parse import unquote_plus

from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://www.teknosa.com"
OCC_SEARCH_URL = BASE_URL + "/occ/v2/teknosa/products/search"
REQUEST_TIMEOUT = 120  # a 15000-product leaf answers in ~15 s
RETRY_COUNT = 4
BACKOFF = 4  # seconds, multiplied by the attempt number
PAGE_DELAY = (0.8, 1.6)  # random sleep between requests
MAX_PAGE_SIZE = 15000  # OCC clamps pageSize to this (20000 -> 15000)
DEFAULT_MAX_PAGES = 100

# (slug-c-id, label). Device-level subcategories read from the "Alt Kategoriler" filter of
# telefon-c-100, bilgisayar-tablet-c-116 and televizyon-ses-goruntu-sistemleri-c-101 (2026-12-18).
CATEGORIES = [
    ("cep-telefonu-c-100001", "Cep Telefonu"),
    ("giyilebilir-teknoloji-c-100004", "Giyilebilir Teknoloji"),
    ("kulaklik-c-100006", "Kulaklık"),
    ("masaustu-telsiz-telefon-c-100005", "Masaüstü ve Telsiz Telefon"),
    ("telefon-aksesuar-c-100002", "Telefon Aksesuarı"),
    ("laptop-notebook-c-116004", "Laptop, Notebook"),
    ("oyuncu-bilgisayari-c-116006", "Oyuncu Bilgisayarı"),
    ("masaustu-bilgisayar-c-116011", "Masaüstü Bilgisayar"),
    ("tablet-c-116012", "Tablet"),
    ("e-kitap-okuyucu-c-116002", "E-Kitap Okuyucu"),
    ("cevre-birimleri-c-116010", "Çevre Birimleri"),
    ("yazici-tarayici-c-116008", "Yazıcı, Tarayıcı"),
    ("veri-depolama-c-116013", "Veri Depolama"),
    ("modem-ag-urunu-c-116005", "Modem ve Ağ Ürünü"),
    ("bilgisayar-bilesenleri-c-116001", "Bilgisayar Bileşenleri"),
    ("laptop-bilgisayar-aksesuari-c-116003", "Laptop ve Bilgisayar Aksesuarı"),
    ("tablet-aksesuari-c-116007", "Tablet Aksesuarı"),
    ("televizyon-c-101001", "Televizyon"),
    ("monitor-tv-c-101015", "Monitör TV"),
    ("hoparlor-c-101005", "Hoparlör"),
    ("muzik-ses-sistemi-c-101006", "Müzik ve Ses Sistemi"),
    ("projeksiyon-cihaz-aksesuarlari-c-101004", "Projeksiyon"),
    ("media-player-akilli-tv-kutusu-c-101014", "Media Player, Akıllı TV Kutusu"),
    ("uydu-alicilari-c-101016", "Uydu Alıcıları"),
    ("tv-aksesuari-c-101002", "TV Aksesuarı"),
    ("fotograf-makinesi-kamera-c-107", "Fotoğraf Makinesi ve Kamera"),
]

# Teknosa's own taxonomy for device-level categories (tuik08: "use the site's own taxonomy wherever a
# scraper has one"). The name-based classifier keeps the last word when it says accessory, peripheral or
# not-in-basket (a cable in "Televizyon", a mouse in "Oyuncu Bilgisayarı"); its device guesses lose to the
# site ("Huawei MatePad ... Tablet" is a tablet, not a phone). Categories not listed here (accessories,
# landline phones, cameras, e-readers) are classified by name only.
SITE_CODES = {
    "cep-telefonu-c-100001": tuik08.MOBILE_PHONE,
    "giyilebilir-teknoloji-c-100004": tuik08.OTHER_DEVICES,
    "kulaklik-c-100006": tuik08.AUDIO_VIDEO,
    "laptop-notebook-c-116004": tuik08.COMPUTER,
    "oyuncu-bilgisayari-c-116006": tuik08.COMPUTER,
    "masaustu-bilgisayar-c-116011": tuik08.COMPUTER,
    "tablet-c-116012": tuik08.COMPUTER,
    "cevre-birimleri-c-116010": tuik08.PERIPHERALS,
    "yazici-tarayici-c-116008": tuik08.PERIPHERALS,
    "veri-depolama-c-116013": tuik08.PERIPHERALS,
    "televizyon-c-101001": tuik08.TELEVISION,
    "monitor-tv-c-101015": tuik08.TELEVISION,
    "hoparlor-c-101005": tuik08.AUDIO_VIDEO,
    "muzik-ses-sistemi-c-101006": tuik08.AUDIO_VIDEO,
    "media-player-akilli-tv-kutusu-c-101014": tuik08.AUDIO_VIDEO,
    "uydu-alicilari-c-101016": tuik08.AUDIO_VIDEO,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

# Header sets per request, in the shape a real Chrome sends them (curl_cffi's Chrome
# impersonation adds the TLS/HTTP2 fingerprint and sec-ch-ua/User-Agent itself).
HTML_ACCEPT = "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8"
HOME_HEADERS = {  # first top-level navigation to the site (warm-up only)
    "Accept": HTML_ACCEPT,
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
}
LISTING_HEADERS = {  # in-site navigation: homepage -> category / search page
    **HOME_HEADERS,
    "Sec-Fetch-Site": "same-origin",
    "Referer": BASE_URL + "/",
}
OCC_HEADERS = {  # the JSON/XML XHR shape the storefront sends (None drops curl_cffi defaults)
    "Accept": "application/xml, text/xml, */*; q=0.01",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
    "X-Requested-With": "XMLHttpRequest",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-User": None,
    "Upgrade-Insecure-Requests": None,
}

FIELDS = tuik08.COLUMNS + ["product_code"]
PRODUCT_FIELDS = (
    "products(code,name,price(value),visiblePrice(priceValue),"
    "loyaltyPrice(priceValue,generalPrice(value)),categoryHierarchy),pagination"
)

# Header/title and filter keyword of the facets used to partition the catalogue. `category` may be
# chained repeatedly to walk the category tree; the others are skipped once already in the query
# (their facet counts are multi-select and no longer a clean partition of the filtered result).
KNOWN_FACETS = (
    ("Alt Kategoriler", None),
    ("Fiyat Aralığı", "price:"),
    ("Marka", "brand:"),
    ("Satıcı", "seller:"),
)
GENERIC_FACET_SKIP = {"Müşteri Değerlendirmesi"}

# Klasör yolu (önceki scraper'larla aynı mantık)
current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Teknosa")
OUTPUT_FILE = os.path.join(data_dir, f"teknosa_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("teknosa")


ALL_SLUG = "search"  # --all-categories: the catalogue-wide query


def landing_url(slug):
    """The HTML page whose listing the API backs (warm-up only)."""
    return f"{BASE_URL}/search?q=" if slug == ALL_SLUG else f"{BASE_URL}/{slug}"


def warm_session(session, slug=ALL_SLUG):
    """Browse homepage -> listing/search page once like a visitor (homepage-first navigation).

    The OCC endpoint answered without cookies in testing; this only keeps the session in the same
    shape as a browser visit and is repeated on request failures. No challenge is solved.
    """
    for url, headers in ((BASE_URL + "/", HOME_HEADERS), (landing_url(slug), LISTING_HEADERS)):
        try:
            r = session.get(url, headers=headers, timeout=30)
            if r.status_code != 200:
                log.warning("warm %s: HTTP %s", url, r.status_code)
        except Exception as e:
            log.warning("warm %s failed: %s", url, e)


def occ_get(session, query, page=0, page_size=1, fields=None):
    """GET one OCC search XML page. Returns the parsed root, or None after retries fail."""
    params = {"query": query, "pageSize": page_size, "currentPage": page}
    if fields:
        params["fields"] = fields
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            r = session.get(OCC_SEARCH_URL, params=params, headers=OCC_HEADERS, timeout=REQUEST_TIMEOUT)
            if blockwait.blocked(r):
                if blockwait.wait(f"occ {query[:70]!r} page {page}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                return None
            r.raise_for_status()
            root = ET.fromstring(r.content)
            if root.tag != "productCategorySearchPage":
                raise ValueError(f"unexpected OCC root <{root.tag}>")
            blockwait.ok()
            return root
        except Exception as e:
            log.warning("occ %r page %d attempt %d/%d failed: %s", query[:70], page, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def parse_facets(root):
    """{facet name: [(value name, count, decoded next-query), ...]} from a full OCC response."""
    out = {}
    for f in root.findall("facets"):
        name = f.findtext("name") or ""
        vals = []
        for v in f.findall("values"):
            q = v.findtext("query/query/value")
            if not q:
                continue
            try:
                count = int(v.findtext("count") or 0)
            except ValueError:
                continue
            vals.append((v.findtext("name") or "", count, unquote_plus(q)))
        out[name] = vals
    return out


def _facet_values(query, total, vals):
    """Usable child values of one facet: count>0, a real split, and a filter built on `query`."""
    seen = set()
    out = []
    for name, count, q in vals:
        if count <= 0 or count >= total or not q or q == query or q in seen:
            continue
        if query and not q.startswith(query):
            continue
        seen.add(q)
        out.append((name, count, q))
    return out


def choose_split(query, total, facets):
    """Pick the facet whose values partition `query` best. Returns (name, values, sum) or None.

    Category and price-range splits come first (cheap, natural partitions); brand, generic
    attributes and finally seller are only used when those cannot split the node. Seller is last:
    its facet is capped at 300 values and products have several offers (overlapping counts).
    """

    def usable(name, key, min_cover):
        if key and key in query:
            return None
        vals = _facet_values(query, total, facets.get(name, []))
        if len(vals) < 2:
            return None
        sm = sum(c for _, c, _ in vals)
        return (vals, sm) if sm >= min_cover * total else None

    cat = usable("Alt Kategoriler", None, 0.90)
    price = usable("Fiyat Aralığı", "price:", 0.95)
    if cat and price:
        # A category split that misses a few products loses to an exact/price split.
        if cat[1] == total or cat[1] > total:
            return "Alt Kategoriler", cat[0], cat[1]
        if price[1] == total or price[1] > cat[1]:
            return "Fiyat Aralığı", price[0], price[1]
        return "Alt Kategoriler", cat[0], cat[1]
    if cat:
        return "Alt Kategoriler", cat[0], cat[1]
    if price:
        return "Fiyat Aralığı", price[0], price[1]

    brand = usable("Marka", "brand:", 0.90)
    if brand:
        return "Marka", brand[0], brand[1]

    known = {name for name, _ in KNOWN_FACETS}
    generics = []
    for name, raw in facets.items():
        if name in known or name in GENERIC_FACET_SKIP:
            continue
        vals = _facet_values(query, total, raw)
        if len(vals) < 2:
            continue
        # Don't split on the same attribute twice: its filter token is already in the query.
        if query:
            suffix = vals[0][2][len(query):]
            parts = suffix.split(":", 2)
            token = parts[1] if len(parts) > 1 else ""
            if token and (":" + token + ":") in query:
                continue
        sm = sum(c for _, c, _ in vals)
        if sm < 0.90 * total:
            continue
        cls = 0 if sm == total else (1 if sm > total else 2)
        generics.append((cls, len(vals), name, vals, sm))
    if generics:
        generics.sort(key=lambda c: (c[0], c[1]))
        best = generics[0]
        return best[2], best[3], best[4]

    seller = usable("Satıcı", "seller:", 0.95)
    if seller:
        return "Satıcı", seller[0], seller[1]
    return None


def num(value):
    try:
        return round(float(value), 2) if value not in (None, "") else None
    except (TypeError, ValueError):
        return None


def classify(name, hint, slug):
    site = SITE_CODES.get(slug)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def to_row(p, slug, label):
    """One OCC <products> element -> CSV row dict (None when code/name/price are missing)."""
    name = (p.findtext("name") or "").strip()
    code = p.findtext("code") or ""
    if not name or not code:
        return None
    vis = p.find("visiblePrice")
    shown = num(vis.findtext("priceValue") if vis is not None else None)
    if shown is None:
        pr = p.find("price")
        shown = num(pr.findtext("value") if pr is not None else None)
    loyalty = p.find("loyaltyPrice")
    general = None
    if loyalty is not None:
        gp = loyalty.find("generalPrice")
        if gp is not None:
            general = num(gp.findtext("value"))
    price = general if general is not None else shown  # regular (non-member) price
    if price is None:
        return None
    hint = f"{p.findtext('categoryHierarchy') or ''} {label}"
    sub = classify(name, hint, slug)
    return tuik08.with_category(name, price, sub, product_code=code)


def category_query(slug):
    """`:relevance:category:<id>` from a storefront category slug, or None."""
    m = re.search(r"-c-(\d+)$", slug)
    return f":relevance:category:{m.group(1)}" if m else None


def main():
    parser = argparse.ArgumentParser(description="Teknosa scraper (SAP Commerce OCC search API)")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                        help=f"Products per category = max-pages*20 (0 = whole category; default {DEFAULT_MAX_PAGES})")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this slug, e.g. cep-telefonu-c-100001 (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Whole catalogue through the OCC search")
    parser.add_argument("--max-minutes", type=float, default=0,
                        help="Stop after this many minutes and keep what was collected (0 = no limit)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    categories = [c for c in CATEGORIES if not args.category or c[0] in args.category]
    categories += [(s, s) for s in args.category if s not in {c[0] for c in CATEGORIES}]
    if args.all_categories:
        categories = [(ALL_SLUG, "")]
        if "--max-pages" not in sys.argv:
            args.max_pages = 0  # whole site: no per-category cap

    session = requests.Session(impersonate="chrome")
    warm_session(session)

    # Rows go straight to a .part file; it is renamed to the dated CSV at the end, so a killed run
    # leaves no CSV. UTF-8 BOM and the same CSV writer/newline settings as the other scrapers.
    os.makedirs(data_dir, exist_ok=True)
    part = OUTPUT_FILE + ".part"
    out = open(part, "w", newline="", encoding="utf-8-sig")
    writer = csv.DictWriter(out, fieldnames=FIELDS)
    writer.writeheader()
    deadline = time.time() + args.max_minutes * 60 if args.max_minutes else None

    state = {"count": 0, "stopped": False, "failed": [], "seen": set(), "site_total": None, "partial": False}

    def stop_now():
        if state["stopped"]:
            return True
        if args.limit and state["count"] >= args.limit:
            log.info("--limit %d reached", args.limit)
            state["stopped"] = True
            state["partial"] = True
            return True
        if deadline and time.time() > deadline:
            log.warning("--max-minutes %g reached, keeping %d products", args.max_minutes, state["count"])
            state["stopped"] = True
            state["partial"] = True
            return True
        return False

    def emit(root, slug, label, cap):
        for p in root.findall("products"):
            if stop_now():
                return True
            if cap is not None and cap[0] >= cap[1]:
                return True
            row = to_row(p, slug, label)
            if row is None:
                continue
            key = row["product_code"]
            if not key or key in state["seen"]:
                continue
            state["seen"].add(key)
            writer.writerow(row)
            state["count"] += 1
            if cap is not None:
                cap[0] += 1
        return False

    def page_query(query, total, slug, label, cap, start_page=0):
        """Fallback for a node no facet splits: paged fetch (can overlap on the live index)."""
        pages = max(1, (total + MAX_PAGE_SIZE - 1) // MAX_PAGE_SIZE)
        for pg in range(start_page, pages):
            if stop_now() or (cap is not None and cap[0] >= cap[1]):
                if cap is not None and cap[0] >= cap[1]:
                    state["partial"] = True
                return
            root = occ_get(session, query, page=pg, page_size=MAX_PAGE_SIZE, fields=PRODUCT_FIELDS)
            if root is None:
                state["failed"].append(f"{query[:80]} page {pg}")
                return
            if emit(root, slug, label, cap):
                return
            blockwait.pause(*PAGE_DELAY)

    def scan(slug, label, root_query, row_cap=0):
        cap = [0, row_cap] if row_cap else None
        pending = [(root_query, None, 0)]  # (query, known total or None, depth)
        leaf_no = 0
        while pending and not state["stopped"]:
            if stop_now():
                break
            if cap is not None and cap[0] >= cap[1]:
                state["partial"] = True
                break
            query, total, depth = pending.pop(0)
            if total is not None and total > MAX_PAGE_SIZE:
                if depth >= 8:
                    log.warning("facet split deeper than 8 levels; paging %r", query[:100])
                    page_query(query, total, slug, label, cap)
                    continue
                info = occ_get(session, query, page=0, page_size=1)
                if info is None:
                    state["failed"].append(query[:120])
                    continue
                total = int(info.findtext("pagination/totalResults") or 0)
                if total <= MAX_PAGE_SIZE:
                    pending.append((query, total, depth))  # live count shrank -> fetch as a leaf
                else:
                    choice = choose_split(query, total, parse_facets(info))
                    if choice is None:
                        log.warning("%s: no facet split for %d products, paging: %r", slug, total, query[:100])
                        page_query(query, total, slug, label, cap)
                    else:
                        name, vals, sm = choice
                        log.info("%s: split %d products by %s -> %d children (facet sum %d)",
                                 slug, total, name, len(vals), sm)
                        pending.extend((q, c, depth + 1) for _, c, q in vals)
                blockwait.pause(*PAGE_DELAY)
                continue

            # Leaf: fetch up to 15000 products in one page (no page-slice drift).
            root = occ_get(session, query, page=0, page_size=MAX_PAGE_SIZE, fields=PRODUCT_FIELDS)
            if root is None:
                state["failed"].append(query[:120])
                continue
            actual = int(root.findtext("pagination/totalResults") or 0)
            prods = root.findall("products")
            if query == root_query:
                if slug == ALL_SLUG:
                    state["site_total"] = actual
                log.info("%s: %d products", slug, actual)
            before = state["count"]
            hit = emit(root, slug, label, cap)
            leaf_no += 1
            log.info("%s leaf %d: %d/%d products (%d new, total %d)",
                     slug, leaf_no, len(prods), actual, state["count"] - before, state["count"])
            if hit or (cap is not None and cap[0] >= cap[1]):
                if cap is not None and cap[0] >= cap[1]:
                    state["partial"] = True
                break
            if actual > len(prods):
                # More than one page exists (count grew / facet estimate was stale): split by facets.
                if depth >= 8:
                    page_query(query, actual, slug, label, cap, start_page=1)
                else:
                    info = occ_get(session, query, page=0, page_size=1)
                    if info is None:
                        state["failed"].append(query[:120])
                    else:
                        choice = choose_split(query, actual, parse_facets(info))
                        if choice is None:
                            log.warning("%s: no facet split for %d products, paging: %r",
                                        slug, actual, query[:100])
                            page_query(query, actual, slug, label, cap, start_page=1)
                        else:
                            name, vals, sm = choice
                            log.info("%s: split %d products by %s -> %d children (facet sum %d)",
                                     slug, actual, name, len(vals), sm)
                            pending.extend((q, c, depth + 1) for _, c, q in vals)
            blockwait.pause(*PAGE_DELAY)

    for slug, label in categories:
        if state["stopped"]:
            break
        root_query = "" if slug == ALL_SLUG else category_query(slug)
        if root_query is None:
            log.warning("cannot map category slug %r to a Hybris category id (expected ...-c-<digits>); skipping", slug)
            state["failed"].append(slug)
            continue
        row_cap = args.max_pages * 20 if args.max_pages else 0
        scan(slug, label, root_query, row_cap)
    out.close()

    if state["failed"]:
        log.warning("failed requests: %s", ", ".join(state["failed"]))
    if not state["count"]:
        os.remove(part)
        log.error("No products collected.")
        sys.exit(1)

    os.replace(part, OUTPUT_FILE)
    log.info("Saved %d unique products to %s; %s", state["count"], OUTPUT_FILE, blockwait.summary())
    if state["site_total"] is not None and state["count"] < state["site_total"] and not state["partial"]:
        log.warning("collected %d of %d products the site reported (shortfall %d)",
                    state["count"], state["site_total"], state["site_total"] - state["count"])


if __name__ == "__main__":
    main()
