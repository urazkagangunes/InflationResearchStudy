"""
Zara Turkey scraper (03_Clothing)
=================================

For every category URL we read the numeric category id (`v1=` query param) and
call Zara's public listing endpoint:

    https://www.zara.com/tr/tr/category/<id>/products?ajax=true

The JSON response contains `productGroups -> elements -> commercialComponents`
entries of type "Product" with `name` and `price` (in kuruş, e.g. 359000 ->
3590 TL). No browser is needed.

Output:
    InflationItems/Datas/03_Clothing/Zara/zara_<YYYY-MM-DD>.csv
    columns: Category ("Kadın > JACKET"), Product Name, Price
"""

import os
import csv
import time
import re
import json
from datetime import datetime
from urllib.parse import urlparse

# curl_cffi impersonates Chrome's TLS fingerprint, which is enough for Zara's
# category JSON endpoint. The previous undetected_chromedriver/Selenium flow
# crashed on the headless server ("cannot connect to chrome").
from curl_cffi import requests


WOMEN_URLS = [
    "https://www.zara.com/tr/tr/kadin-ceketler-l1114.html?v1=2417772",
    "https://www.zara.com/tr/tr/kadin-dish-giyim-l1184.html?v1=2419032",
    "https://www.zara.com/tr/tr/kadin-blazerlar-l1055.html?v1=2420942",
    "https://www.zara.com/tr/tr/kadin-elbiseler-l1066.html?v1=2420896",
    "https://www.zara.com/tr/tr/kadin-gemlekler-l1217.html?v1=2420369",
    "https://www.zara.com/tr/tr/kadin-est-giyim-l1322.html?v1=2419940",
    "https://www.zara.com/tr/tr/kadin-hirka-kazak-l8322.html?v1=2419844",
    "https://www.zara.com/tr/tr/kadin-tishertler-l1362.html?v1=2420417",
    "https://www.zara.com/tr/tr/kadin-pantolonlar-l1335.html?v1=2420795",
    "https://www.zara.com/tr/tr/kadin-kot-pantolonlar-l1119.html?v1=2419185",
    "https://www.zara.com/tr/tr/kadin-etekler-l1299.html?v1=2420454",
    "https://www.zara.com/tr/tr/kadin-body-l1057.html?v1=2420490",
    "https://www.zara.com/tr/tr/kadin-pantolonlar-shortlar-l1355.html?v1=2420480",
    "https://www.zara.com/tr/tr/kadin-esh-desenli-takimlar-l1061.html?v1=2420285",
    "https://www.zara.com/tr/tr/kadin-sweatshirtler-l1320.html?v1=2467841",
    "https://www.zara.com/tr/tr/kadin-ic-camasiri-l4021.html?v1=2419807",
]

MEN_URLS = [
    "https://www.zara.com/tr/tr/erkek-tum-urunler-l7465.html?v1=2443335",
]

MAX_ITEMS_PER_CATEGORY = None
REQUEST_DELAY_SEC = 1.5


def slug_to_category(url: str) -> str:
    path = urlparse(url).path
    slug = path.split("/")[-1].replace(".html", "")
    parts = [p for p in slug.split("-") if p]
    return parts[-1] if parts else slug


def parse_price_to_int(text: str):
    if not text:
        return None
    cleaned = text.replace("TL", "").replace("₺", "").replace("\xa0", " ").strip()
    cleaned = cleaned.replace(" ", "")
    if "," in cleaned:
        cleaned = cleaned.replace(".", "")
        cleaned = cleaned.split(",")[0]
    else:
        cleaned = cleaned.replace(".", "")
    digits = re.sub(r"[^\d]", "", cleaned)
    return int(digits) if digits else None


def price_from_api(value):
    if value is None:
        return None
    if isinstance(value, dict):
        value = value.get("value") or value.get("current") or value.get("price")
    try:
        num = int(value)
    except Exception:
        try:
            num = int(float(value))
        except Exception:
            return None
    if num >= 1000:
        return num // 100
    return num


def _category_from_text(value: str) -> str:
    cleaned = value.replace("_", " ").replace("/", " ").strip()
    if re.search(r"\b\d+\s*ML\b", cleaned, flags=re.IGNORECASE):
        return "Parfüm"
    if cleaned.upper().endswith("OZ)"):
        return "Parfüm"
    parts = [p for p in re.split(r"[\s\-]+", cleaned) if p]
    if not parts:
        return cleaned
    if parts[-1].casefold() == "ayakkabısı":
        return "Ayakkabı"
    while parts and re.fullmatch(r"\d{1,3}", parts[-1]):
        parts.pop()
        if len(parts) <= 1:
            break
    if len(parts) >= 2 and parts[-2].upper() == "LIMITED" and parts[-1].upper() == "EDITION":
        if len(parts) >= 3:
            return parts[-3]
        return parts[0]
    if len(parts) >= 3 and parts[-3].upper() == "LIMITED" and parts[-2].upper() == "EDITION":
        return parts[-4] if len(parts) >= 4 else parts[0]
    if parts and parts[-1].upper() == "COLLECTION":
        if len(parts) >= 3:
            return parts[-3]
        return parts[0]
    return parts[-1]


def _find_key_recursive(obj, key: str, max_depth: int = 4):
    if max_depth < 0:
        return None
    if isinstance(obj, dict):
        if key in obj:
            return obj.get(key)
        for value in obj.values():
            found = _find_key_recursive(value, key, max_depth - 1)
            if found is not None:
                return found
    elif isinstance(obj, list):
        for item in obj:
            found = _find_key_recursive(item, key, max_depth - 1)
            if found is not None:
                return found
    return None


def _pick_category_from_product(prod: dict, fallback: str) -> str:
    name = prod.get("name")
    if isinstance(name, str) and name.strip():
        name_cat = _category_from_text(name)
        if name_cat == "Parfüm":
            return name_cat
    family = prod.get("familyName")
    if not family:
        detail = prod.get("detail") if isinstance(prod.get("detail"), dict) else None
        if detail:
            family = detail.get("familyName")
    if not family:
        family = _find_key_recursive(prod, "familyName")
    if isinstance(family, str) and family.strip():
        return _category_from_text(family)
    if isinstance(name, str) and name.strip():
        return _category_from_text(name)
    return fallback


def extract_products_from_json(data, category: str):
    rows = []
    seen = set()

    def handle_product(prod: dict):
        pid = prod.get("id") or prod.get("reference") or prod.get("displayReference")
        if pid in seen:
            return
        name = (prod.get("name") or "").strip()
        cat = _pick_category_from_product(prod, category)
        price_int = price_from_api(prod.get("price"))
        if not name or price_int is None:
            return
        seen.add(pid)
        rows.append({
            "Category": cat,
            "Product Name": name,
            "Price": price_int,
        })

    def walk(obj):
        if isinstance(obj, dict):
            if obj.get("type") == "Product":
                handle_product(obj)
            for key, value in obj.items():
                if key == "commercialComponents" and isinstance(value, list):
                    for comp in value:
                        if isinstance(comp, dict) and comp.get("type") == "Product":
                            handle_product(comp)
                        else:
                            walk(comp)
                else:
                    walk(value)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(data)
    return rows


def _category_products_url(category_url: str):
    parsed = urlparse(category_url)
    query = dict(qc.split("=", 1) for qc in parsed.query.split("&") if "=" in qc)
    v1 = query.get("v1")
    if v1 and v1.isdigit():
        return f"https://www.zara.com/tr/tr/category/{v1}/products?ajax=true"
    m = re.search(r"/category/(\d+)/", parsed.path)
    if m:
        category_id = m.group(1)
        return f"https://www.zara.com/tr/tr/category/{category_id}/products?ajax=true"
    return "https://www.zara.com/tr/tr/products?ajax=true"


session = requests.Session(impersonate="chrome120")
session.headers.update({"Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8"})


def fetch_products_json(category_url: str, retries: int = 4):
    """Fetches the category listing JSON; returns the parsed dict or None."""
    products_url = _category_products_url(category_url)
    headers = {
        "Accept": "application/json, text/plain, */*",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": category_url,
    }
    for attempt in range(1, retries + 1):
        try:
            resp = session.get(products_url, headers=headers, timeout=40)
            if resp.status_code == 200:
                return resp.json()
            print(f"  [WARN] HTTP {resp.status_code} for {products_url} (attempt {attempt})")
        except Exception as exc:
            print(f"  [WARN] {exc} for {products_url} (attempt {attempt})")
        time.sleep(5 * attempt)
    return None


def dedupe_rows(rows):
    seen = set()
    result = []
    for row in rows:
        key = (row.get("Category"), row.get("Product Name"), row.get("Price"))
        if key in seen:
            continue
        seen.add(key)
        result.append(row)
    return result


def limit_rows(rows, max_items):
    if max_items is None:
        return rows
    return rows[:max_items]


def main():
    # Canonical COICOP data folder (resolved relative to this file, CWD-independent).
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, "..", "..", ".."))
    save_dir = os.path.join(project_root, "Datas", "03_Clothing", "Zara")
    os.makedirs(save_dir, exist_ok=True)
    today_date = datetime.now().strftime("%Y-%m-%d")
    filename = os.path.join(save_dir, f"zara_{today_date}.csv")

    all_rows = []
    # The section is written in front of the category ("Erkek > JACKET"), since the
    # product names do not say who they are for and coicop_group03 needs it
    for section, url in [("Erkek", u) for u in MEN_URLS] + [("Kadın", u) for u in WOMEN_URLS]:
        category = slug_to_category(url)
        print(f"Loading {section} {category}: {url}")
        data = fetch_products_json(url)
        rows = extract_products_from_json(data, category) if data else []
        for row in rows:
            row["Category"] = f"{section} > {row['Category']}"
        rows = limit_rows(dedupe_rows(rows), MAX_ITEMS_PER_CATEGORY)
        print(f"{section} {category} -> {len(rows)} products")
        all_rows.extend(rows)
        time.sleep(REQUEST_DELAY_SEC)

    # Products listed in several categories are kept once (same name + price + category).
    all_rows = dedupe_rows(all_rows)
    if not all_rows:
        raise SystemExit("No data scraped from Zara.")

    # Overwrite (not append) so re-runs on the same day do not duplicate rows.
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["Category", "Product Name", "Price"])
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Saved {len(all_rows)} products to {filename}")


if __name__ == "__main__":
    main()
