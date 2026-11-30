import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402

HOME_URL = "https://www.kimgeldi.com/"
url = "https://www.kimgeldi.com/Catalog/OBAjaxFilterProducts"
# Output: InflationItems/Datas/01_Food/Kim/kim_YYYY-MM-DD.csv (coicop_food format)

# kimgeldi.com's certificate expired on 2026-11-19 23:59 UTC and the site kept
# serving it, so every run failed from 2026-11-20 on (CERTIFICATE_VERIFY_FAILED).
# Normal verification is still tried first. Only when it fails because the
# certificate expired is this one certificate accepted (SHA-256 of the leaf,
# Sectigo DV R36, valid 2026-05-05 to 2026-11-19); any other certificate is
# still rejected. Once the site installs a new certificate the pin goes unused.
EXPIRED_CERT_SHA256 = "6d18b798040496db4cacd390df1ffca694d401b81e04047ceb3c2d84263dcaa1"


class PinnedCertAdapter(HTTPAdapter):
    """Accept only the server certificate with the given SHA-256 fingerprint."""

    def __init__(self, fingerprint, **kwargs):
        self.fingerprint = fingerprint  # set before super(), which builds the pool
        super().__init__(**kwargs)

    def init_poolmanager(self, *args, **kwargs):
        kwargs["assert_fingerprint"] = self.fingerprint
        super().init_poolmanager(*args, **kwargs)


def open_session():
    """Return a session for kimgeldi.com and the `verify` value for each request."""
    session = requests.Session()
    try:
        session.get(HOME_URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30, stream=True).close()
        return session, True
    except requests.exceptions.SSLError as exc:
        if "certificate has expired" not in str(exc):
            raise
    print("UYARI: kimgeldi.com sertifikasının süresi dolmuş; yalnızca bilinen eski sertifika kabul ediliyor.")
    session.mount(HOME_URL, PinnedCertAdapter(EXPIRED_CERT_SHA256))
    # verify=False turns off only the CA check; the adapter checks the fingerprint.
    return session, False


def scrapeDaily():


    headers = {
        "User-Agent": "Mozilla/5.0",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": "https://www.kimgeldi.com/search?cid=1398&adv=True&isc=True&sid=True",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"
    }

    categories = [{"name": "BİSKÜVİ, ÇİKOLATA, KURUYEMİŞ", "cid": 1193},
                  {"name": "MANAV", "cid": 1398},
                  {"name": "BEBEK MAMA VE BAKIM ÜRÜNLERİ", "cid": 1182},
                  {"name": "YEMEKLİK MALZEMELER", "cid": 1471},
                  {"name": "DETERJAN, TEMİZLİK", "cid": 1216},
                  {"name": "DONDURULMUŞ ÜRÜNLER", "cid": 1240},
                  {"name": "ET, TAVUK, BALIK", "cid": 1258},
                  {"name": "EV, YAŞAM ÜRÜNLER", "cid": 1270},
                  {"name": "İÇECEKLER", "cid": 1320},
                  {"name": "KAĞIT ÜRÜNLERİ", "cid": 1336},
                  {"name": "KİŞİSEL BAKIM, KOZMETİK", "cid": 1353},
                  {"name": "SÜT, KAHVALTILIK", "cid": 1403},
                  {"name": "UNLU MAMÜLLER, PASTANE", "cid": 1453},
                  ]
    Marketdata = []
    session, verify = open_session()
    for category in categories:
        for i in range(1, 50000):

            payload = {
                "cid": category["cid"],
                "isc": "true",
                "mid": 0,
                "vid": 0,
                "sid": "true",
                "adv": "true",
                "asv": "false",
                "hmpr": "false",
                "ppr": "false",
                "mev": "false",
                "prp": "false",
                "wsp": "false",
                "Title": category["name"],

                "PagingFilteringContext[PageIndex]": 0,
                "PagingFilteringContext[PageNumber]": i,
                "PagingFilteringContext[PageSize]": 100
            }
            response = session.post(url, headers=headers, data=payload, verify=verify, timeout=60)
            if response.status_code != 200:
                break
            soup = BeautifulSoup(response.text, "html.parser")

            products = soup.find_all("div", class_="details")
            if not products:
                break
            productTitleList = []
            productPriceList = []

            fieldnames = ["title", "price"]
            for product in products:
                productTitleList.append(product.find("h2", {"class": "product-title"}).text.strip())
                productPriceList.append(product.find("span", {"class": "price actual-price"}).text.strip())

            for title, price in zip(productTitleList, productPriceList):
                Marketdata.append((title, price, category["name"]))

        time.sleep(1)

    if not Marketdata:
        sys.exit("no products found")
    path, count = coicop_food.write_csv("Kim", Marketdata, prefix="kim")
    print(f"{count} products -> {path}")


if __name__ == "__main__":
    scrapeDaily()

