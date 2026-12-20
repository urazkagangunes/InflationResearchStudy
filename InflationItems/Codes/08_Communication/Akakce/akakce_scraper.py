"""
Akakçe (akakce.com) scraper.

Akakçe is a price-comparison site: each product card shows the lowest price among the stores
that list it ("En Ucuz") and how many offers there are. Listings are server-rendered HTML:

    GET /<leaf>.html            page 1
    GET /<leaf>,N.html          page N (2..50)

32 products per page in ``ul#CPL > li[data-pr]``. The site stops at page 50 (page 51 is a 404),
so one listing shows at most 1,600 products; the page says how many there are in total
("3.005 farklı Cep Telefonu", ``span.cti_v8``). ``--expand-filters`` also walks the filter pages
the leaf links to (``/<leaf>/<filter>.html``: brands, models, colours, ...) for leaves above
that cap; that still does not reach every product of the biggest leaves (Telefon Kılıfı: 89k).

Card fields: ``data-pr`` product id, ``data-mk`` brand ("-" = none), ``data-cp`` number of offers,
``h3.pn_v8`` name, ``span.pt_v9`` lowest price ("103.799<i>,00 TL"), ``span.db_v9 i`` discount badge.
The store with the lowest price is not on the listing (only on the product page), so it is not
recorded.

Category tree: /tum-kategoriler/ (``h2`` top, ``h3``/``h4`` groups, ``div > a`` leaves; 2026-12-18:
9 top categories, 3,845 leaves). Default = leaves under Elektronik > Bilgisayar-Donanım, Telefon,
TV-Ses-Görüntü and Fotoğraf-Kamera (TÜİK 08); ``--all-categories`` = every leaf of the site.

robots.txt allows ``/<leaf>.html`` and ``/<leaf>,N.html``; it disallows query parameters
(``?s=``, ``?sayfa=`` ...), which the scraper does not use.

Output: InflationItems/Datas/08_Communication/Akakce/akakce_YYYY-MM-DD.csv
"""

import argparse
import csv
import html as htmllib
import logging
import os
import re
import sys
import time
from datetime import datetime

from bs4 import BeautifulSoup
from curl_cffi import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tuik08  # noqa: E402  (08_Communication/tuik08.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

BASE_URL = "https://www.akakce.com"
TREE_URL = BASE_URL + "/tum-kategoriler/"
PER_PAGE = 32
SITE_MAX_PAGES = 50
REQUEST_TIMEOUT = 30
RETRY_COUNT = 4
BACKOFF = 4
PAGE_DELAY = (0.8, 1.6)

# Elektronik groups that hold the TÜİK 08 goods (default scope).
TECH_GROUPS = {"/bilgisayar-donanim.html", "/telefon-urunleri-aksesuarlari.html",
               "/tv-ses-goruntu-sistemleri.html", "/fotograf-kamera.html"}

# Akakçe leaves that are one TÜİK item; the name rule wins when it says accessory / peripheral /
# not-in-basket (same approach as Teknosa).
SITE_CODES = {
    "cep-telefonu": tuik08.MOBILE_PHONE,
    "laptop-notebook": tuik08.COMPUTER, "tablet": tuik08.COMPUTER, "bilgisayar-masaustu": tuik08.COMPUTER,
    "oyun-bilgisayari": tuik08.COMPUTER, "all-in-one-pc": tuik08.COMPUTER, "mini-pc": tuik08.COMPUTER,
    "mikro-pc": tuik08.COMPUTER,
    "televizyon": tuik08.TELEVISION,
    "akilli-saat": tuik08.OTHER_DEVICES, "akilli-bileklik": tuik08.OTHER_DEVICES,
    "monitor": tuik08.PERIPHERALS, "anakart": tuik08.PERIPHERALS, "ekran-karti": tuik08.PERIPHERALS,
    "islemci": tuik08.PERIPHERALS, "ram": tuik08.PERIPHERALS, "ssd": tuik08.PERIPHERALS,
    "bluetooth-kulaklik": tuik08.AUDIO_VIDEO, "kulaklik": tuik08.AUDIO_VIDEO, "bluetooth-hoparlor": tuik08.AUDIO_VIDEO,
    "soundbar": tuik08.AUDIO_VIDEO, "projeksiyon-cihazi": tuik08.AUDIO_VIDEO,
}
_NAME_WINS = {tuik08.ACCESSORIES, tuik08.PERIPHERALS}

HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

FIELDS = tuik08.COLUMNS + [
    "category", "category_group", "brand", "offer_count", "discount_pct", "listing", "product_id", "url",
]

current_script_path = os.path.abspath(__file__)
base_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_script_path))))
data_dir = os.path.join(base_project_dir, "Datas", "08_Communication", "Akakce")
OUTPUT_FILE = os.path.join(data_dir, f"akakce_{datetime.now().strftime('%Y-%m-%d')}.csv")

log = logging.getLogger("akakce")
_stats = {"requests": 0, "seconds": 0.0}


def fetch(session, path, referer=None):
    """Returns the page HTML, None for a 404 or after all retries fail."""
    url = BASE_URL + path
    attempt = 0
    while attempt < RETRY_COUNT:
        attempt += 1
        try:
            t0 = time.time()
            r = session.get(url, timeout=REQUEST_TIMEOUT, headers={"Referer": referer} if referer else None)
            _stats["requests"] += 1
            _stats["seconds"] += time.time() - t0
            if blockwait.blocked(r) or (r.status_code != 404 and "Your request was blocked" in r.text[:5000]):
                if blockwait.wait(f"{path}: HTTP {r.status_code}", r.headers.get("Retry-After")):
                    attempt -= 1  # a block does not use up an error retry
                    continue
                log.error("Akakçe still blocks (HTTP %s) after waiting, stopping", r.status_code)
                sys.exit(2)
            if r.status_code == 404:
                return None
            r.raise_for_status()
            blockwait.ok()
            return r.text
        except SystemExit:
            raise
        except Exception as e:
            log.warning("%s attempt %d/%d failed: %s", path, attempt, RETRY_COUNT, e)
            time.sleep(BACKOFF * attempt)
    return None


def category_tree(session):
    """Every leaf of /tum-kategoriler/ as dicts {path, name, top, group}."""
    page = fetch(session, "/tum-kategoriler/")
    if not page:
        return []
    body = page[page.find('<div class="gc">'):]
    cur, leaves = {}, []
    for tag, inner in re.findall(r"<(h2|h3|h4|div)>(.*?)</\1>", body, flags=re.S):
        if tag != "div":
            m = re.search(r'href="(/[^"]+)">([^<]+)', inner)
            cur[tag] = (m.group(1), htmllib.unescape(m.group(2))) if m else ("", "")
            if tag == "h2":
                cur.pop("h3", None)
            if tag in ("h2", "h3"):
                cur.pop("h4", None)
            continue
        for path, name in re.findall(r'<a href="(/[a-z0-9-]+\.html)">([^<]+)', inner):
            leaves.append({
                "path": path, "name": htmllib.unescape(name).strip(),
                "top": cur.get("h2", ("", ""))[0], "group_path": cur.get("h3", ("", ""))[0],
                "group": " > ".join(x[1] for x in (cur.get("h3"), cur.get("h4")) if x),
            })
    return list({lf["path"]: lf for lf in leaves}.values())


def tr_price(text):
    m = re.search(r"([\d.]+)\s*,\s*(\d{1,2})", text or "")
    if not m:
        m = re.search(r"([\d.]+)", text or "")
        return round(float(m.group(1).replace(".", "")), 2) if m else None
    return round(float(m.group(1).replace(".", "") + "." + m.group(2)), 2)


def classify(name, leaf_slug, hint):
    site = SITE_CODES.get(leaf_slug)
    if site and tuik08.classify(name, hint) not in _NAME_WINS:
        return site
    return tuik08.classify_any(name, hint)


def parse_listing(page, leaf, listing):
    """Rows of one listing page and the leaf's total product counter (or None)."""
    soup = BeautifulSoup(page, "lxml")
    total = None
    cti = soup.select_one("span.cti_v8 b")
    if cti:
        m = re.match(r"\s*([\d.]+)", cti.get_text())
        total = int(m.group(1).replace(".", "")) if m else None
    ul = soup.select_one("ul#CPL")
    rows = []
    if ul is None:
        return rows, total
    slug = leaf["path"][1:-5]
    hint = leaf["name"]  # the group ("Bilgisayar, Donanım") would make every leaf a computer
    for li in ul.find_all("li", attrs={"data-pr": True}, recursive=False):
        name_el = li.select_one("h3.pn_v8")
        a = li.select_one("a[href]")
        price_el = li.select_one("span.pt_v9")
        if not name_el or not price_el:
            continue
        name = " ".join(name_el.get_text(" ", strip=True).split())
        # "103.799<i>,00 TL </i><span>+114 FİYAT</span>": drop the offer-count span first
        for sp in price_el.find_all("span"):
            sp.extract()
        price = tr_price(price_el.get_text("", strip=True))
        disc = li.select_one("span.db_v9 i")
        brand = li.get("data-mk") or ""
        try:
            offers = int(li.get("data-cp") or 1)
        except ValueError:
            offers = ""
        href = a.get("href", "") if a else ""
        rows.append(tuik08.with_category(
            name, price, classify(name, slug, hint),
            category=leaf["name"],
            category_group=leaf["group"],
            brand="" if brand == "-" else brand,
            offer_count=offers,
            discount_pct=disc.get_text(strip=True).lstrip("%") if disc else "",
            listing=listing,
            product_id=li.get("data-pr"),
            url=BASE_URL + href if href.startswith("/") else href,
        ))
    return rows, total


def filter_paths(page, leaf_path):
    """Filter pages a leaf links to (/<leaf>/<filter>.html), in page order."""
    stem = re.escape(leaf_path[:-5])
    return list(dict.fromkeys(re.findall(r'href="(%s/[a-z0-9-]+\.html)"' % stem, page)))


def walk_listing(session, path, leaf, max_pages, rows, seen, limit, failed):
    """Walks one listing (leaf or filter page); returns (page-1 HTML, total counter)."""
    first_html, total, page = None, None, 1
    stem = path[:-5]
    while True:
        if max_pages and page > max_pages:
            break
        blockwait.pause(*PAGE_DELAY)
        url_path = path if page == 1 else f"{stem},{page}.html"
        html = fetch(session, url_path, referer=BASE_URL + (path if page > 1 else "/"))
        if html is None:
            if page == 1:
                failed.append(path)
            break
        cards, counter = parse_listing(html, leaf, path)
        if page == 1:
            first_html, total = html, counter
        added = 0
        for row in cards:
            if row["product_id"] in seen or row["price"] is None:
                continue
            seen.add(row["product_id"])
            rows.append(row)
            added += 1
        log.info("%s page %d: %d cards, %d new (total %d)%s", url_path, page, len(cards), added, len(rows),
                 f" [{total} in listing]" if page == 1 and total is not None else "")
        if len(cards) < PER_PAGE or page >= SITE_MAX_PAGES:
            break
        if limit and len(rows) >= limit:
            break
        page += 1
    return first_html, total


def main():
    parser = argparse.ArgumentParser(description="Akakçe scraper")
    parser.add_argument("--limit", type=int, default=0, help="Stop after roughly this many products (0 = no limit)")
    parser.add_argument("--max-pages", type=int, default=SITE_MAX_PAGES,
                        help=f"Pages ({PER_PAGE} products each) per listing; the site stops at {SITE_MAX_PAGES}")
    parser.add_argument("--category", action="append", default=[],
                        help="Only this leaf, e.g. cep-telefonu (repeatable)")
    parser.add_argument("--all-categories", action="store_true",
                        help="Every leaf category of the site (/tum-kategoriler/), not only TÜİK 08")
    parser.add_argument("--expand-filters", action="store_true",
                        help=f"For leaves above {SITE_MAX_PAGES * PER_PAGE} products also walk their filter pages")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

    session = requests.Session(impersonate="chrome")
    session.headers.update(HEADERS)
    if fetch(session, "/") is None:
        log.warning("home page failed")
    blockwait.pause(*PAGE_DELAY)
    tree = category_tree(session)
    log.info("/tum-kategoriler/: %d leaf categories", len(tree))

    if args.category:
        by_slug = {lf["path"][1:-5]: lf for lf in tree}
        leaves = [by_slug.get(c, {"path": f"/{c}.html", "name": c, "top": "", "group_path": "", "group": ""})
                  for c in args.category]
    elif args.all_categories:
        leaves = tree
    else:
        leaves = [lf for lf in tree if lf["top"] == "/elektronik.html" and lf["group_path"] in TECH_GROUPS]
    if not leaves:
        log.error("No categories (category tree not found).")
        sys.exit(1)
    log.info("%d leaves to walk", len(leaves))

    rows, seen, failed, capped = [], set(), [], []
    for leaf in leaves:
        first_html, total = walk_listing(session, leaf["path"], leaf, args.max_pages, rows, seen, args.limit, failed)
        if total and total > SITE_MAX_PAGES * PER_PAGE:
            capped.append(f"{leaf['path'][1:-5]} ({total})")
            if args.expand_filters and first_html and not (args.limit and len(rows) >= args.limit):
                for fpath in filter_paths(first_html, leaf["path"]):
                    walk_listing(session, fpath, leaf, args.max_pages, rows, seen, args.limit, failed)
                    if args.limit and len(rows) >= args.limit:
                        break
        if args.limit and len(rows) >= args.limit:
            log.info("--limit %d reached", args.limit)
            break

    if capped:
        log.info("leaves above the %d-product listing cap: %s", SITE_MAX_PAGES * PER_PAGE, ", ".join(capped))
    if failed:
        log.warning("failed / missing listings: %s", ", ".join(failed))
    if _stats["requests"]:
        log.info("%d requests, %.2f s average response time", _stats["requests"], _stats["seconds"] / _stats["requests"])
    if not rows:
        log.error("No products collected.")
        sys.exit(1)

    os.makedirs(data_dir, exist_ok=True)
    rows.sort(key=lambda r: (r["category"], r["product_name"]))
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    log.info("Saved %d products to %s; %s", len(rows), OUTPUT_FILE, blockwait.summary())


if __name__ == "__main__":
    main()
