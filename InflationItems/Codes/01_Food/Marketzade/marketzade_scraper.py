"""
=============================================================
  Marketzade Web Scraper — AI201 Intro to Data Science
  Sınıf Adı  : MarketzadeScraper
  CSV Çıktısı: Datas/01_Food/Marketzade/marketzade_YYYY-MM-DD.csv (coicop_food formatı)

  WooCommerce Store API kullanır — tarayıcı gerekmez.

  KURULUM (PyCharm Terminali):
      pip install requests
=============================================================
"""

import os
import re
import logging
import sys
import time

from pathlib import Path
from html import unescape

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)


class MarketzadeScraper:

    API_BASE = "https://marketzade.com/wp-json/wc/store/v1/products"

    CATEGORIES = {
        "temel-gida":    10315,
        "kahvaltilik":   10410,
        "atistirmalik":  10338,
        "icecek":        10319,
        "anne-bebek":    10455,
        "kisisel-bakim": 10348,
        "temizlik":      10312,
        "petshop":       10513,
        "ev-yasam":      10387,
    }

    PER_PAGE = 100
    MAX_RETRIES = 3
    RETRY_DELAY = 2

    def __init__(self):
        self.today = coicop_food.today()
        self.csv_file      = str(coicop_food.daily_path("Marketzade", "marketzade", self.today))
        self.products      = []
        self.total_scraped = 0
        self._ensure_file()
        self.session = self._init_session()

    # ── HTTP SESSION ──────────────────────────────────────────
    def _init_session(self) -> requests.Session:
        s = requests.Session()
        s.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json",
        })
        log.info("HTTP session başlatıldı (API modu)")
        return s

    # ── DOSYA YÖNETİMİ ───────────────────────────────────────
    def _ensure_file(self):
        if os.path.exists(self.csv_file):
            log.error(
                f"⛔ DURDURULDU: {self.today} için '{self.csv_file}' zaten mevcut!\n"
                f"   Bugün ikinci kez çalıştırıyorsunuz. Tekrar veri eklenmedi."
            )
            sys.exit(0)

    def _save_products(self, products: list):
        self.products.extend(products)

    # ── API İSTEKLERİ ────────────────────────────────────────
    def _fetch_page(self, category_id: int, page: int) -> list | None:
        params = {
            "per_page": self.PER_PAGE,
            "page":     page,
            "category": category_id,
        }
        for attempt in range(1, self.MAX_RETRIES + 1):
            try:
                resp = self.session.get(self.API_BASE, params=params, timeout=30)
                if resp.status_code == 200:
                    return resp.json()
                elif resp.status_code == 404:
                    return []
                else:
                    log.warning(f"  HTTP {resp.status_code} (deneme {attempt}/{self.MAX_RETRIES})")
            except requests.RequestException as e:
                log.warning(f"  İstek hatası: {e} (deneme {attempt}/{self.MAX_RETRIES})")
            if attempt < self.MAX_RETRIES:
                time.sleep(self.RETRY_DELAY)
        return None

    def _fetch_all_products(self, category: str, category_id: int) -> list:
        products = []
        seen_ids = set()
        page = 1

        while True:
            data = self._fetch_page(category_id, page)
            if data is None:
                log.error(f"  {category} sayfa {page} alınamadı, durduruluyor.")
                break
            if not data:
                break

            for item in data:
                pid = item.get("id")
                if pid in seen_ids:
                    continue
                seen_ids.add(pid)

                name  = self._clean_name(item.get("name", ""))
                price = self._extract_price(item)

                if not name:
                    continue

                products.append((name, price, category))

            log.info(f"  Sayfa {page}: {len(data)} ürün alındı (toplam {len(products)})")

            if len(data) < self.PER_PAGE:
                break
            page += 1

        return products

    # ── VERİ TEMİZLEME ───────────────────────────────────────
    @staticmethod
    def _clean_name(raw: str) -> str:
        text = unescape(raw)
        text = re.sub(r"<[^>]+>", "", text)
        return text.strip()

    @staticmethod
    def _extract_price(item: dict) -> str:
        try:
            prices = item.get("prices", {})
            raw = prices.get("sale_price") or prices.get("price", "")
            if not raw:
                return ""
            cents = int(raw)
            return f"{cents / 100:.2f}"
        except (ValueError, TypeError):
            return ""

    # ── KATEGORİ SCRAPE ──────────────────────────────────────
    def _scrape_category(self, category: str, category_id: int):
        log.info(f"▶ Kategori: {category} (ID: {category_id})")
        products = self._fetch_all_products(category, category_id)
        self._save_products(products)
        log.info(f"  ✓ {category}: {len(products)} ürün kaydedildi.\n")

    # ── ANA ÇALIŞTIRICI ──────────────────────────────────────
    def run(self):
        log.info("=" * 55)
        log.info(f"  Marketzade Scraper (API) — {self.today}")
        log.info("=" * 55)
        start = time.time()
        try:
            for category, cat_id in self.CATEGORIES.items():
                try:
                    self._scrape_category(category, cat_id)
                except Exception as e:
                    log.error(f"Kategori '{category}' hatası: {e}")
        finally:
            self.session.close()
            if self.products:
                _, self.total_scraped = coicop_food.write_csv(
                    "Marketzade", self.products, prefix="marketzade", date=self.today)
            elapsed = time.time() - start
            log.info("=" * 55)
            log.info(f"  TAMAMLANDI — {self.total_scraped} ürün → '{self.csv_file}'")
            log.info(f"  Süre: {elapsed:.1f}s")
            log.info("=" * 55)


if __name__ == "__main__":
    scraper = MarketzadeScraper()
    scraper.run()
    if not scraper.total_scraped:
        sys.exit(1)
