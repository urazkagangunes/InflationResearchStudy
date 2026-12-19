#!/usr/bin/env python3
"""Milli Piyango & Şans Oyunları Scraper for TÜİK COICOP Group 09.

Scrapes official lottery and games of chance pricing from Milli Piyango Online (Sisal Şans / Milli Piyango İdaresi).

Coverage:
  - COICOP 09 / Subcategory 0947001 (09470): Games of chance (Şans oyunları)
    * Sayısal Oyunlar (Çılgın Sayısal Loto, Süper Loto, Şans Topu, On Numara, Hızlı On Numara)
    * Milli Piyango Çekiliş Biletleri (Tam, Yarım, Çeyrek Bilet — Standart ve Yılbaşı Özel)
    * Kazı Kazan Kartları (5 TL - 500 TL arası resmi basılı ve online kazı kazan oyun kartları)

Output:
  InflationItems/Datas/09_Recreation/Milli_Piyango/milli_piyango_YYYY-MM-DD.csv

Columns:
  product_name,price,category_number,sub_category_number
"""

from __future__ import annotations

import argparse
import csv
import logging
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from bs4 import BeautifulSoup
from curl_cffi import requests

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "Codes")))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)

# ── Configuration & Constants ──────────────────────────────────────────────────
CATEGORY_NUMBER = 9
SUB_CATEGORY_NUMBER = "0947001"
CATEGORY_NAME = "Games of chance"
CATEGORY_NAME_TR = "Şans oyunları"

BASE_URL = "https://www.millipiyangoonline.com"

# Official Rules & Game URLs on millipiyangoonline.com
RULES_URLS = {
    "sayisal_loto": f"{BASE_URL}/icerikler/cilgin-sayisal-loto-oyun-kurallari",
    "super_loto": f"{BASE_URL}/icerikler/super-loto-oyun-kurallari",
    "sans_topu": f"{BASE_URL}/icerikler/sans-topu-oyun-kurallari",
    "on_numara": f"{BASE_URL}/icerikler/on-numara-oyun-kurallari",
    "kazi_kazan": f"{BASE_URL}/icerikler/kazi-kazan-oyun-kurallari",
    "mp_yilbasi": f"{BASE_URL}/milli-piyango/yilbasi-cekilisi-bileti",
    "mp_kurallar": f"{BASE_URL}/milli-piyango/milli_piyango_kurallar",
}

# The site drops plain python-requests TLS handshakes (read timeouts); curl_cffi Chrome works.
FETCH_ATTEMPTS = 4        # per page
FETCH_BACKOFF = 10        # seconds, multiplied by the attempt number
MIN_HTML_CHARS = 5000     # real pages are ~100 KB; anything tiny is an error/empty page
RUN_PASSES = 3            # whole-run retries when no price at all was scraped
RUN_PASS_WAIT = 90        # seconds between passes

# Since 2026-12-08 Akamai answers the content pages (not the homepage) with a JavaScript challenge
# page (200, ~2.7 KB, "sec-if-cpt-container"); curl_cffi cannot run it. On the first challenge the
# scraper switches to one headless Chrome (undetected_chromedriver) that loads the remaining pages.
CHALLENGE_MARKER = "sec-if-cpt-container"
BROWSER_WAIT = 45         # seconds a page may take to clear the challenge
BROWSER_ATTEMPTS = 2      # per page (second one reloads)

COMMON_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
}

# The four shared columns come first; product_id / product_url follow. The site publishes no
# product IDs, so product_id is a fixed slug of the game / ticket / card (price excluded).
CSV_COLUMNS = ["product_name", "price", "category_number", "sub_category_number", "product_id", "product_url"]

# ── Logging Setup ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("MilliPiyangoScraper")


def find_project_root() -> Path:
    """Locate the git repository root directory."""
    current = Path(__file__).resolve().parent
    for parent in [current, *current.parents]:
        if (parent / ".git").exists() or (parent / "InflationItems").is_dir():
            return parent
    return current.parents[3]


_SLUG_TRANSLATION = str.maketrans("ÇĞİIÖŞÜçğıöşü", "cgiiosucgiosu")


def slugify(value: str) -> str:
    """Stable ASCII slug: "Çılgın Sayısal Loto - 1 Kolon" -> "cilgin-sayisal-loto-1-kolon"."""
    value = value.translate(_SLUG_TRANSLATION).lower()
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def turkish_title(value: str) -> str:
    """Title-case Turkish card names: "ALTIN GOL!" -> "Altın Gol!", "10' A KATLA" -> "10'a Katla"."""
    value = re.sub(r"['’]\s+", "'", " ".join(value.split()))
    value = value.replace("I", "ı").replace("İ", "i").lower()
    words = []
    for word in value.split(" "):
        first = word[:1]
        first = {"i": "İ", "ı": "I"}.get(first, first.upper())
        words.append(first + word[1:])
    return " ".join(words)


def chrome_major_version() -> Optional[int]:
    """Installed Chrome's major version (uc otherwise downloads the newest driver -> SessionNotCreated)."""
    if os.getenv("CHROME_VERSION_MAIN"):
        return int(os.environ["CHROME_VERSION_MAIN"])
    for binary in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        try:
            out = subprocess.run([binary, "--version"], capture_output=True, text=True, timeout=15).stdout
        except (OSError, subprocess.SubprocessError):
            continue
        m = re.search(r"(\d+)\.\d+\.\d+", out)
        if m:
            return int(m.group(1))
    for base in (os.getenv("PROGRAMFILES", ""), os.getenv("PROGRAMFILES(X86)", ""), os.getenv("LOCALAPPDATA", "")):
        app = Path(base) / "Google" / "Chrome" / "Application"
        if app.is_dir():
            versions = [int(p.name.split(".")[0]) for p in app.iterdir() if re.match(r"\d+\.", p.name)]
            if versions:
                return max(versions)
    return None


class Browser:
    """One lazily started headless Chrome, reused for every page; close() also deletes its profile."""

    def __init__(self):
        self.driver = None
        self.profile_dir: Optional[str] = None

    def _start(self) -> None:
        import undetected_chromedriver as uc

        logger.info("Starting headless Chrome (Akamai challenge on content pages)")
        opts = uc.ChromeOptions()
        for arg in ("--window-size=1366,900", "--no-sandbox", "--disable-dev-shm-usage", "--lang=tr-TR"):
            opts.add_argument(arg)
        self.profile_dir = tempfile.mkdtemp(prefix="milli_piyango_chrome_")
        self.driver = uc.Chrome(options=opts, headless=True, version_main=chrome_major_version(),
                                user_data_dir=self.profile_dir)
        self.driver.set_page_load_timeout(60)
        # the headless UA says "HeadlessChrome", which bot managers flag
        ua = self.driver.execute_script("return navigator.userAgent").replace("HeadlessChrome", "Chrome")
        self.driver.execute_cdp_cmd("Network.setUserAgentOverride", {"userAgent": ua})

    def get(self, url: str) -> Optional[str]:
        """Rendered HTML once the challenge has cleared, else None."""
        attempt = 0
        while attempt < BROWSER_ATTEMPTS:
            attempt += 1
            try:
                if self.driver is None:
                    self._start()
                logger.info("Chrome: loading %s (attempt %d/%d)", url, attempt, BROWSER_ATTEMPTS)
                self.driver.get(url)
                for _ in range(BROWSER_WAIT):
                    html = self.driver.page_source
                    if CHALLENGE_MARKER not in html and len(html) >= MIN_HTML_CHARS:
                        blockwait.ok()
                        return html
                    time.sleep(1)
                logger.warning("Chrome: %s still shows the challenge after %ds", url, BROWSER_WAIT)
                if blockwait.wait(f"Chrome {url}: challenge did not clear"):
                    attempt -= 1  # a block does not use up a browser attempt
                    continue
            except Exception as exc:
                logger.warning("Chrome: could not load %s: %s", url, exc)
                self.close()  # a broken driver is restarted on the next attempt
        return None

    def close(self) -> None:
        if self.driver is not None:
            try:
                self.driver.quit()
            except Exception:
                pass
            self.driver = None
        if self.profile_dir:
            # Chrome's child processes still write to the profile for a moment after quit()
            for _ in range(10):
                shutil.rmtree(self.profile_dir, ignore_errors=True)
                if not os.path.exists(self.profile_dir):
                    break
                time.sleep(1)
            self.profile_dir = None


def parse_tl(raw: str) -> float:
    """'25' -> 25.0, '12,5' -> 12.5, '1.000' -> 1000.0 (dot = thousands separator when 3 digits follow)."""
    raw = raw.strip()
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", raw):
        return float(raw.replace(".", ""))
    return float(raw.replace(",", "."))


class MilliPiyangoScraper:
    """Scrapes official prices for all Milli Piyango games."""

    def __init__(self, target_date: Optional[str] = None):
        self.target_date = target_date or datetime.now().strftime("%Y-%m-%d")
        self.session = requests.Session(impersonate="chrome")
        self.session.headers.update(COMMON_HEADERS)
        self.items: Dict[str, float] = {}
        # product_name -> (product_id, product_url)
        self.meta: Dict[str, tuple] = {}
        self.browser = Browser()
        self.use_browser = False      # set on the first Akamai challenge page
        self.pages: Dict[str, str] = {}  # url -> HTML (On Numara's page serves two products)

    def fetch_page(self, url: str, timeout: int = 30, attempts: int = FETCH_ATTEMPTS) -> Optional[str]:
        """Fetch HTML; cached per URL. curl_cffi first, with retries for non-200, short/empty bodies and
        network errors (the site sometimes answers 200 with an empty page). An Akamai challenge page
        switches this and every later fetch to headless Chrome."""
        if url not in self.pages:
            html = self.browser.get(url) if self.use_browser else self._curl_fetch(url, timeout, attempts)
            if html:
                self.pages[url] = html
        return self.pages.get(url)

    def _curl_fetch(self, url: str, timeout: int, attempts: int) -> Optional[str]:
        attempt = 0
        while attempt < attempts:
            attempt += 1
            try:
                logger.info("Fetching %s (attempt %d/%d)...", url, attempt, attempts)
                resp = self.session.get(url, timeout=timeout)
                if CHALLENGE_MARKER in (resp.text or ""):
                    logger.warning("GET %s returned the Akamai challenge page; switching to headless Chrome", url)
                    self.use_browser = True
                    return self.browser.get(url)
                if blockwait.blocked(resp):
                    if blockwait.wait(f"GET {url}: HTTP {resp.status_code}", resp.headers.get("Retry-After")):
                        attempt -= 1  # a block does not use up an error retry
                        continue
                    logger.warning("GET %s returned status %d (blocked)", url, resp.status_code)
                    return None
                if resp.status_code == 200 and len(resp.text) >= MIN_HTML_CHARS:
                    blockwait.ok()
                    return resp.text
                logger.warning("GET %s returned status %d, %d chars", url, resp.status_code, len(resp.text or ""))
            except Exception as exc:
                logger.warning("Could not fetch %s: %s", url, exc)
            if attempt < attempts:
                wait = FETCH_BACKOFF * attempt
                logger.info("Waiting %ds before retrying...", wait)
                time.sleep(wait)
        return None

    def scrape_sayisal_games(self) -> None:
        """Scrape single-column prices for Sayısal Loto, Süper Loto, Şans Topu, On Numara."""
        game_configs = [
            ("Çılgın Sayısal Loto - 1 Kolon", RULES_URLS["sayisal_loto"]),
            ("Süper Loto - 1 Kolon", RULES_URLS["super_loto"]),
            ("Şans Topu - 1 Kolon", RULES_URLS["sans_topu"]),
            ("On Numara - 1 Kolon", RULES_URLS["on_numara"]),
            ("Hızlı On Numara - 1 Kolon", RULES_URLS["on_numara"]),
        ]

        for product_name, url in game_configs:
            price = None
            html = self.fetch_page(url)
            if html:
                m = re.search(
                    r"ücreti\s*:?\s*(\d+(?:[.,]\d+)*)\s*TL",
                    html,
                    re.IGNORECASE,
                ) or re.search(
                    r"(\d+(?:[.,]\d+)*)\s*TL[\’\']?dir",
                    html,
                    re.IGNORECASE,
                )
                if m:
                    try:
                        price = parse_tl(m.group(1))
                        logger.info("Live scraped price for %s: %.2f TL", product_name, price)
                    except ValueError:
                        pass
            if price is None:
                logger.warning("No live price found for %s; row skipped", product_name)
            else:
                self.items[product_name] = price
                self.meta[product_name] = (slugify(product_name), url)
            blockwait.pause(0.5)

    def scrape_milli_piyango_tickets(self) -> None:
        """Scrape Milli Piyango ticket prices for standard and New Year draws."""
        # Yılbaşı Çekilişi
        # Standard-draw prices are not published anywhere current on the site (the rules
        # page still lists old 24/12/6 TL prices), so only the New Year draw is collected.
        html_mp = self.fetch_page(RULES_URLS["mp_yilbasi"]) or ""
        patterns = {
            "Milli Piyango - Tam Bilet (Yılbaşı Özel)": r"tam\s+(\d+(?:[.,]\d+)*)\s*TL",
            "Milli Piyango - Yarım Bilet (Yılbaşı Özel)": r"yarım\s+(\d+(?:[.,]\d+)*)\s*TL",
            "Milli Piyango - Çeyrek Bilet (Yılbaşı Özel)": r"çeyrek\s+(?:bilet\s+)?(\d+(?:[.,]\d+)*)\s*TL",
        }
        for product_name, pattern in patterns.items():
            match = re.search(pattern, html_mp, re.I)
            price = None
            if match:
                try:
                    price = parse_tl(match.group(1))
                except ValueError:
                    logger.warning("Unparseable price %r for %s", match.group(1), product_name)
            if price is not None:
                self.items[product_name] = price
                self.meta[product_name] = (slugify(product_name), RULES_URLS["mp_yilbasi"])
                logger.info("Live scraped price for %s: %s TL", product_name, price)
            else:
                logger.warning("No live price found for %s; row skipped", product_name)

    def scrape_kazi_kazan(self) -> None:
        """Scrape Kazı Kazan scratch cards from official rules and catalog."""
        html_kk = self.fetch_page(RULES_URLS["kazi_kazan"])
        scraped_cards: Dict[str, float] = {}

        if html_kk:
            soup = BeautifulSoup(html_kk, "html.parser")
            for elem in soup.find_all(["p", "h2", "h3", "td"]):
                t = elem.get_text(strip=True)
                # Matches format like: ALTIN- 5 TL, 12 AY ŞANS- 20 TL, BOVLİNG – 200 TL
                m = re.match(r"^([A-ZÇĞİÖŞÜ0-9\s\'\!]+)[–\-]\s*(\d+)\s*TL$", t)
                if m:
                    raw_name = m.group(1).strip()
                    price = float(m.group(2))
                    if len(raw_name) >= 3 and "KART" not in raw_name and "CIRO" not in raw_name:
                        clean_name = turkish_title(raw_name)
                        prod_name = f"Kazı Kazan - {clean_name} ({int(price)} TL)"
                        scraped_cards[prod_name] = price
                        # The card's face value identifies the product (a 20 TL and a 30 TL "12 Ay Şans" are
                        # different cards), so it is part of the ID; the ID still never depends on the name's spelling.
                        self.meta[prod_name] = (f"kazi-kazan-{slugify(clean_name)}-{int(price)}-tl", RULES_URLS["kazi_kazan"])

        if scraped_cards:
            logger.info("Found %d Kazı Kazan cards via live scrape.", len(scraped_cards))
            self.items.update(scraped_cards)
        else:
            logger.warning("No Kazı Kazan cards found on the live rules page.")

    def run(self) -> List[Dict[str, Any]]:
        """Execute full scraping process; repeat the whole run (with a wait) while nothing was scraped."""
        logger.info("Starting Milli Piyango scraping for date %s", self.target_date)
        try:
            self._scrape_all()
        finally:
            self.browser.close()

        rows = []
        for name, price in sorted(self.items.items()):
            rows.append({
                "product_name": name,
                "price": f"{price:.2f}",
                "category_name": CATEGORY_NAME,
                "sub_category_number": SUB_CATEGORY_NUMBER,
                "category_number": CATEGORY_NUMBER,
                "product_id": self.meta.get(name, ("", ""))[0],
                "product_url": self.meta.get(name, ("", ""))[1],
            })

        logger.info("Successfully assembled %d items for category %s (%s).", len(rows), CATEGORY_NUMBER, SUB_CATEGORY_NUMBER)
        return rows

    def _scrape_all(self) -> None:
        """All three steps; the whole pass is repeated (with a wait) while nothing was scraped."""
        for run_pass in range(1, RUN_PASSES + 1):
            for label, step in (
                ("Sayısal", self.scrape_sayisal_games),
                ("Milli Piyango ticket", self.scrape_milli_piyango_tickets),
                ("Kazı Kazan", self.scrape_kazi_kazan),
            ):
                try:
                    step()
                except Exception as exc:
                    logger.warning("Error during %s scraping: %s", label, exc)
            if self.items:
                break
            if run_pass < RUN_PASSES:
                logger.warning("Pass %d/%d scraped nothing; waiting %ds and trying again", run_pass, RUN_PASSES, RUN_PASS_WAIT)
                time.sleep(RUN_PASS_WAIT)


def save_csv(rows: List[Dict[str, Any]], output_path: Path) -> None:
    """Save rows into standard UTF-8 CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    logger.info("Saved %d rows to %s; %s", len(rows), output_path, blockwait.summary())


def main():
    parser = argparse.ArgumentParser(description="Milli Piyango Scraper (COICOP 09 - Games of chance)")
    parser.add_argument("--date", help="Scraping target date (YYYY-MM-DD), default: today")
    parser.add_argument("--output", help="Explicit output CSV path")
    parser.add_argument("--dry-run", action="store_true", help="Print items without saving")
    args = parser.parse_args()

    project_root = find_project_root()
    target_date = args.date or datetime.now().strftime("%Y-%m-%d")

    scraper = MilliPiyangoScraper(target_date=target_date)
    rows = scraper.run()

    if not rows:
        logger.error("No live prices scraped; not writing a CSV.")
        sys.exit(1)

    if args.dry_run:
        print("\n--- DRY RUN RESULTS ---")
        for r in rows:
            print(f"{r['product_name']}: {r['price']} TL (Cat: {r['category_name']}, SubCat: {r['sub_category_number']}, CatNum: {r['category_number']})")
        print(f"Total: {len(rows)} products.")
        return

    if args.output:
        out_path = Path(args.output).resolve()
    else:
        out_path = (
            project_root
            / "InflationItems"
            / "Datas"
            / "09_Recreation"
            / "Milli_Piyango"
            / f"milli_piyango_{target_date}.csv"
        )

    save_csv(rows, out_path)


if __name__ == "__main__":
    main()
