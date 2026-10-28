# curl_cffi impersonates a real Chrome TLS fingerprint. Plain `requests` is
# blocked by the Inditex edge (Akamai) and receives an HTML/empty body, which
# caused "Expecting value: line 1 column 1" JSON errors.
from curl_cffi import requests
from config import CATALOG_V2_URL, LANGUAGE_ID, APP_ID, HEADERS

# The men's root is called "Adam" on the Turkish site; coicop_group03 reads "Erkek"
ROOT_NAMES = {"Adam": "Erkek"}


def get_all_category_ids():
    """Returns (category_id, "Kadın > KOLEKSİYON > Jean") pairs in menu order.

    The path is kept because only the root says who the product is for. Kadın and
    Adam come first in the menu, so a product also listed under a root without a
    gender ("Landing", "Colecciones") keeps its gendered path.
    """
    url = f"{CATALOG_V2_URL}/category?languageId={LANGUAGE_ID}&typeCatalog=1&appId={APP_ID}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=30, impersonate="chrome120")
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        print(f"Error fetching categories: {e}")
        return []

    categories = {}

    def walk(items, path=""):
        if not items:
            return
        for item in items:
            name = (item.get("name") or "").strip()
            if not path:
                name = ROOT_NAMES.get(name, name)
            item_path = f"{path} > {name}" if path and name else (path or name)
            sub = item.get("subcategories") or item.get("subCategories") or []
            if sub:
                walk(sub, item_path)
            else:
                cid = item.get("id") or item.get("categoryId")
                if cid:
                    categories.setdefault(str(cid), item_path)

    if isinstance(data, list):
        walk(data)
    elif isinstance(data, dict):
        walk(data.get("categories") or data.get("items") or [data])

    print(f"Found {len(categories)} categories")
    return list(categories.items())
