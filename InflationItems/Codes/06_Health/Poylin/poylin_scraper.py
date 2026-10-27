import csv
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

STORE = "Poylin"
BASE = "https://www.poylin.com.tr"
HEADERS = {
    "User-Agent": "InflationResearchStudy/1.0 (academic price index research)",
    "Accept": "application/json",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
DELAY = 0.7
MIN_PRODUCTS = 100
MAX_PAGES = 30

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

# Ticimax renders category pages in the browser from this JSON endpoint;
# PageId 0 with an empty category list returns the whole catalog, which on
# this site is only mobility and daily-living aids. The filter mirrors the
# default model the site's own script sends.
API_URL = f"{BASE}/api/product/GetProductList"
FILTER = {
    "CategoryIdList": [], "BrandIdList": [], "SupplierIdList": [], "TagIdList": [],
    "TagId": -1, "FilterObject": [], "MinStockAmount": -1, "IsShowcaseProduct": -1,
    "IsOpportunityProduct": -1, "FastShipping": -1, "IsNewProduct": -1,
    "IsBestSeller": -1, "IsDiscountedProduct": -1, "IsShippingFree": -1,
    "IsProductCombine": -1, "MinPrice": 0, "MaxPrice": 0, "Point": -1,
    "SearchKeyword": "", "StrProductIds": "", "IsSimilarProduct": False,
    "RelatedProductId": 0, "ProductKeyword": "", "PageContentId": 0,
    "StrProductIDNotEqual": "", "IsVariantList": -1, "IsVideoProduct": -1,
    "ShowBlokVideo": -1, "VideoSetting": {"ShowProductVideo": 0, "AutoPlayVideo": -1},
    "ShowList": 1, "VisibleImageCount": 0, "ShowCounterProduct": -1,
    "ImageSliderActive": False, "ProductListPageId": 0, "ShowGiftHintActive": False,
    "IsInStock": False, "IsPriceRequest": True,
}


def fetch_page(session, page):
    paging = {"PageItemCount": 0, "PageNumber": page, "OrderBy": "KATEGORISIRA", "OrderDirection": "ASC"}
    params = {
        "c": "1",
        "FilterJson": json.dumps(FILTER),
        "PagingJson": json.dumps(paging),
        "CreateFilter": "false",
        "TransitionOrder": 0,
        "PageType": 1,
        "PageId": 0,
    }
    resp = session.get(API_URL, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json()


def main():
    start = time.time()
    session = requests.Session()
    session.headers.update(HEADERS)

    products = {}
    no_price = 0
    for page in range(1, MAX_PAGES + 1):
        try:
            data = fetch_page(session, page)
        except (requests.RequestException, ValueError) as exc:
            print(f"page {page}: failed ({exc})")
            break
        items = data.get("products") or []
        if not items:
            break
        for item in items:
            # The cart price is the discounted net price; the sell price is
            # the struck-through one when a discount is active.
            price = round(item["productCartPrice"] + item["productCartPriceKDV"], 2)
            if not item.get("showPrice") or price <= 0:
                no_price += 1
                continue
            name = item["name"].strip()
            products.setdefault(name, (name, price, item["category"]))
        print(f"page {page}: {len(items)} items, {len(products)} so far of {data.get('totalProductCount')}")
        time.sleep(DELAY)
        if page * data.get("productCountPerPage", 24) >= data.get("totalProductCount", 0):
            break

    print(f"{no_price} items without price skipped")
    rows = sorted(products.values())
    if len(rows) < MIN_PRODUCTS:
        print(f"Only {len(rows)} products, expected at least {MIN_PRODUCTS}; nothing written.")
        sys.exit(1)

    today = datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / f"{STORE.lower()}_{today}.csv"
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(coicop.FIELDS)
        writer.writerows(coicop.row(name, price, category, STORE) for name, price, category in rows)
    print(f"{len(rows)} products -> {out_path} ({time.time() - start:.1f} s)")


if __name__ == "__main__":
    main()
