from __future__ import annotations

import argparse
import csv
import logging
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from io import BytesIO
from pathlib import Path
from urllib.parse import quote, unquote, urljoin

import requests
from pypdf import PdfReader
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "Codes")))
import blockwait  # noqa: E402  (Codes/blockwait.py: gradual wait on 403/429/challenge)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("DiyanetUmreScraper")


BASE_DIR = Path(__file__).resolve().parent


def find_project_root():
    for candidate in [BASE_DIR, *BASE_DIR.parents]:
        if (candidate / "InflationItems").is_dir():
            return candidate
    for candidate in [BASE_DIR, *BASE_DIR.parents]:
        if (candidate / ".git").exists():
            return candidate
    return BASE_DIR


PROJECT_ROOT = find_project_root()

DATA_DIR = (
    PROJECT_ROOT
    / "InflationItems"
    / "Datas"
    / "09_Recreation"
    / "Diyanet"
)

CATEGORY_NUMBER = "9"
SUBCATEGORY_NUMBER = "0980008"


SITE_URL = "https://hacumre.diyanet.gov.tr/"

# Diyanet publishes one brochure per season and replaces it when the season's application
# deadlines run out (2. Dönem ended 10.12.2026; Ramazan/Şevval 2027 deadlines run to 01.2027).
# Known brochures are always tried; brochures linked from the site's announcements whose file
# name contains "UMRE TUR" are found too, so a new season's brochure is picked up on its own.
KNOWN_BROCHURE_URLS = [
    SITE_URL + "Documents/2026-2027%202.%20D%C3%96NEM%20UMRE%20TURLARI%20BRO%C5%9E%C3%9CR.pdf",
    SITE_URL + "Documents/" + quote("2027  RAMAZAN VE ŞEVVAL AYI UMRE TURLARI.pdf"),
]

DETAIL_LINK_PATTERN = re.compile(r'href="([^"]*/Detay/\d+/[^"]*)"', re.IGNORECASE)
PDF_LINK_PATTERN = re.compile(r'href="([^"]+\.pdf)"', re.IGNORECASE)

TCMB_URL = "https://www.tcmb.gov.tr/kurlar/today.xml"

REQUEST_TIMEOUT = 45

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/140.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

ROOM_BY_CODE_SUFFIX = {
    "D": "4 Kişilik Oda",
    "C": "3 Kişilik Oda",
    "B": "2 Kişilik Oda",
}

PROGRAM_PATTERNS = [
    re.compile(
        r"Servisli\s+Normal\s+Konaklama\s+(\d+)\s+Günlük\s+Umre\s+Programı",
        re.IGNORECASE,
    ),
    re.compile(
        r"Yürüme\s+Normal\s+Konaklama\s+(\d+)\s+Günlük\s+Umre\s+Programı",
        re.IGNORECASE,
    ),
    re.compile(
        r"Yakın\s+Mesafe\s+Konaklama\s+Türü\s+(\d+)\s+Günlük\s+Umre\s+Programı",
        re.IGNORECASE,
    ),
]

TOUR_PATTERN = re.compile(
    r"(?P<tour>\d+)\.\s*TUR\s+"
    r"(?P<deadline>\d{2}\.\d{2}\.\d{4})\s+"
    r"(?P<body>.*?)"
    r"(?=(?:\d+\.\s*TUR)|(?:2\.\s*DÖNEM)|$)",
    re.IGNORECASE | re.DOTALL,
)

# Bank codes are one or two letters + 6 digits + room letter (N021310D, RN271002D, HY102401D);
# the last two digits are the tour number.
PRICE_CODE_PATTERN = re.compile(
    r"(?P<usd>\d{3,4})\s+"
    r"(?P<code>[A-Z]{1,2}\d{6}[BCD])\b",
    re.IGNORECASE,
)

# Ramazan pages have no "N. TUR" cell: each row starts with its application deadline.
DEADLINE_ROW_PATTERN = re.compile(
    r"(?P<deadline>\d{2}\.\d{2}\.\d{4})\s+"
    r"(?P<body>.*?)"
    r"(?=\d{2}\.\d{2}\.\d{4}|$)",
    re.DOTALL,
)

# Ramazan/Şevval brochures label every price table "RAMAZAN SERVİSLİ 11 GÜNLÜK"; matched on
# accent-folded text. These programs are named with their season so they never share a name
# with the regular-season programs.
SEASON_PROGRAM_PATTERN = re.compile(
    r"\b(ramazan|sevval)\s+(servisli|yurume)\s+(\d+)\s+gunluk"
)
SEASON_NAMES = {"ramazan": "Ramazan", "sevval": "Şevval"}
SEASON_KINDS = {"servisli": "Servisli Normal Konaklama", "yurume": "Yürüme Normal Konaklama"}

# OCR. Every bank code in the brochure is letter + 6 digits + room letter, and its 6th-7th
# characters are the tour number (N021310D = tour 10), so a code read by OCR carries its own
# tour and a misread digit count is rejected. OCR often reads 0 as O inside codes.
OCR_SCALE = 3.0
OCR_CODE_PATTERN = re.compile(r"^([A-Z]{1,2})([0-9O]{6})([BCD])$")
OCR_PRICE_PATTERN = re.compile(r"^\d{3,4}$")
OCR_TOUR_PATTERN = re.compile(r"(\d{1,2})\s*\.\s*TUR\b", re.IGNORECASE)
OCR_DATE_PATTERN = re.compile(r"^\d{2}\.\d{2}\.\d{4}$")

# Program headings matched on accent-folded OCR text ("Günlük" is often read as "Gunluk").
OCR_PROGRAM_PATTERNS = [
    (re.compile(r"servisli\s*normal\s*konaklama\s*(\d+)\s*gunluk"), "Servisli Normal Konaklama {} Günlük"),
    (re.compile(r"yurume\s*normal\s*konaklama\s*(\d+)\s*gunluk"), "Yürüme Normal Konaklama {} Günlük"),
    (re.compile(r"yakin\s*mesafe\s*konaklama\s*turu\s*(\d+)\s*gunluk"), "Yakın Mesafe Konaklama {} Günlük"),
]


def build_session():
    session = requests.Session()

    retry = Retry(
        total=5,
        connect=5,
        read=5,
        status=5,
        backoff_factor=1,
        # 429/503 are left to blockwait (gradual wait) in get_blockwait.
        status_forcelist=[500, 502, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True,
    )

    adapter = HTTPAdapter(max_retries=retry)

    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update(HEADERS)

    return session


def get_blockwait(session, url, **kwargs):
    """session.get(), waiting gradually (blockwait) while the site answers 403/429/503 or a bot check.
    When the block-wait budget is used up the blocked response is returned and fails as before."""
    while True:
        response = session.get(url, **kwargs)
        # Only HTML bodies are checked for bot-check markers (PDF bodies are not decoded).
        html = "html" in response.headers.get("Content-Type", "").lower()
        text = response.text if response.status_code == 200 and html else ""
        if blockwait.is_block(response.status_code, text):
            if blockwait.wait(f"{url}: HTTP {response.status_code}", response.headers.get("Retry-After")):
                continue
            return response
        blockwait.ok()
        return response


def normalize_text(value):
    return " ".join(str(value or "").replace("\xa0", " ").split()).strip()


def get_usd_try(session, override=None):
    if override is not None:
        rate = Decimal(str(override))
        logger.info("Using manual USD/TRY rate: %s", rate)
        return rate

    response = get_blockwait(
        session,
        TCMB_URL,
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()

    root = ET.fromstring(response.content)

    usd = root.find(".//Currency[@CurrencyCode='USD']")

    if usd is None:
        raise RuntimeError("USD rate was not found in TCMB XML.")

    value = (
        usd.findtext("ForexSelling")
        or usd.findtext("BanknoteSelling")
    )

    if not value:
        raise RuntimeError("TCMB USD selling rate is empty.")

    rate = Decimal(value.replace(",", "."))

    logger.info(
        "TCMB USD/TRY selling rate: %s",
        rate,
    )

    return rate


def canonical_url(url):
    return quote(unquote(url), safe=":/")


def discover_brochure_urls(session):
    """Umrah brochure PDFs linked from the site's home page and its announcements."""
    found = []

    try:
        home = get_blockwait(session, SITE_URL, timeout=REQUEST_TIMEOUT)
        home.raise_for_status()

        pages = [home.text]

        for link in dict.fromkeys(DETAIL_LINK_PATTERN.findall(home.text)):
            if "umre" not in fold_text(unquote(link)):
                continue

            response = get_blockwait(session, urljoin(SITE_URL, link), timeout=REQUEST_TIMEOUT)

            if response.ok:
                pages.append(response.text)

        for page in pages:
            for link in PDF_LINK_PATTERN.findall(page):
                name = fold_text(unquote(link).rsplit("/", 1)[-1])

                if "umre tur" in " ".join(name.split()):
                    found.append(urljoin(SITE_URL, link))

    except requests.RequestException as error:
        logger.warning("Brochure discovery failed (%s); using the known brochures", error)

    return found


def has_text_layer(pdf_bytes):
    return any(
        (page.extract_text() or "").strip()
        for page in PdfReader(BytesIO(pdf_bytes)).pages
    )


def download_pdfs(session):
    known = {canonical_url(url) for url in KNOWN_BROCHURE_URLS}
    urls = {}

    for url in KNOWN_BROCHURE_URLS + discover_brochure_urls(session):
        urls.setdefault(canonical_url(url), url)

    brochures = []

    for key, url in urls.items():
        name = unquote(url).rsplit("/", 1)[-1]
        logger.info("Downloading Diyanet brochure: %s", name)

        try:
            response = get_blockwait(session, url, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
        except requests.RequestException as error:
            logger.warning("%s: download failed (%s); skipped", name, error)
            continue

        if not response.content.startswith(b"%PDF"):
            logger.warning("%s: response is not a PDF; skipped", name)
            continue

        if key not in known and not has_text_layer(response.content):
            # Older campaign brochures (Ekim kampanyası, ara/yarıyıl tatili, ...) are scanned
            # images in a layout this parser does not read; OCRing them costs ~10 min a day.
            logger.warning(
                "%s: image-only brochure, not parsed; if it has open tours, add it to "
                "KNOWN_BROCHURE_URLS and check its layout",
                name,
            )
            continue

        brochures.append((name, response.content))

    if not brochures:
        raise RuntimeError(
            "No Diyanet brochure could be downloaded. "
            "The official brochure URLs may have changed."
        )

    return brochures


def season_program_name(page_text):
    match = SEASON_PROGRAM_PATTERN.search(
        fold_text(normalize_text(page_text))
    )

    if not match:
        return None

    season, kind, duration = match.groups()

    return f"{SEASON_NAMES[season]} {SEASON_KINDS[kind]} {duration} Günlük"


def detect_program_name(page_text):
    season_name = season_program_name(page_text)

    if season_name:
        return season_name

    flat = normalize_text(page_text)

    for pattern in PROGRAM_PATTERNS:
        match = pattern.search(flat)

        if match:
            duration = match.group(1)

            if pattern is PROGRAM_PATTERNS[0]:
                return f"Servisli Normal Konaklama {duration} Günlük"

            if pattern is PROGRAM_PATTERNS[1]:
                return f"Yürüme Normal Konaklama {duration} Günlük"

            return f"Yakın Mesafe Konaklama {duration} Günlük"

    return None


def usd_to_try(usd_amount, usd_try_rate):
    value = (
        Decimal(str(usd_amount))
        * usd_try_rate
    )

    return value.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


def text_layer_entries(raw_text):
    """(program, {bank_code: (tour, deadline_text, usd)}) from a page's PDF text layer."""
    program_name = detect_program_name(
        raw_text
    )

    entries = {}

    if not program_name:
        return None, entries

    flat = normalize_text(
        raw_text
    )

    rows = list(TOUR_PATTERN.finditer(flat)) or list(
        DEADLINE_ROW_PATTERN.finditer(flat)
    )

    for row_match in rows:
        for price_match in PRICE_CODE_PATTERN.finditer(
            row_match.group("body")
        ):
            code = price_match.group("code").upper()

            entries[code] = (
                tour_number_of(code, row_match),
                row_match.group("deadline"),
                price_match.group("usd"),
            )

    return program_name, entries


def tour_number_of(code, row_match):
    if "tour" in row_match.groupdict():
        return int(row_match.group("tour"))

    return int(code[-3:-1])


def fold_text(value):
    value = str(value or "").replace("ı", "i").replace("İ", "i").casefold()
    value = unicodedata.normalize("NFKD", value)
    return "".join(char for char in value if not unicodedata.combining(char))


def ocr_tokens(ocr_result):
    """Split each OCR box into whitespace tokens with an estimated x-range and the box's y."""
    tokens = []

    for box, text, _score in ocr_result or []:
        xs = [point[0] for point in box]
        ys = [point[1] for point in box]
        x0, x1 = min(xs), max(xs)
        y_center = (min(ys) + max(ys)) / 2
        height = max(ys) - min(ys)
        text = normalize_text(text)

        if not text:
            continue

        char_width = (x1 - x0) / len(text)

        for match in re.finditer(r"\S+", text):
            tokens.append(
                {
                    "text": match.group(0),
                    "box_text": text,
                    "x0": x0 + match.start() * char_width,
                    "x1": x0 + match.end() * char_width,
                    "y": y_center,
                    "h": height,
                }
            )

    return tokens


def ocr_entries(ocr_result):
    """(program, {bank_code: (tour, deadline_text, usd)}) from RapidOCR boxes of one page.

    Prices are paired with the code printed right after them on the same row; the tour comes
    from the code itself and the deadline from the "N. TUR dd.mm.yyyy" cell of that tour.
    """
    tokens = ocr_tokens(
        ocr_result
    )

    folded = fold_text(
        " ".join(token["text"] for token in tokens)
    )

    program_name = season_program_name(folded)

    for pattern, template in ([] if program_name else OCR_PROGRAM_PATTERNS):
        match = pattern.search(folded)

        if match:
            program_name = template.format(match.group(1))
            break

    entries = {}

    if not program_name:
        return None, entries

    anchors = {}

    for token in tokens:
        for match in OCR_TOUR_PATTERN.finditer(token["box_text"]):
            anchors.setdefault(int(match.group(1)), token)

    dates = [
        token
        for token in tokens
        if OCR_DATE_PATTERN.match(token["text"])
    ]

    deadlines = {}

    for tour_number, anchor in anchors.items():
        candidates = [
            token
            for token in dates
            if token["x0"] >= anchor["x0"]
            and abs(token["y"] - anchor["y"]) < anchor["h"]
        ]

        if candidates:
            deadlines[tour_number] = min(
                candidates,
                key=lambda token: token["x0"],
            )["text"]

    prices = [
        token
        for token in tokens
        if OCR_PRICE_PATTERN.match(token["text"])
    ]

    for token in tokens:
        match = OCR_CODE_PATTERN.match(
            token["text"].upper()
        )

        if not match:
            continue

        code = match.group(1) + match.group(2).replace("O", "0") + match.group(3)
        tour_number = int(code[-3:-1])
        deadline = deadlines.get(tour_number)

        if deadline is None and not anchors:
            # Ramazan tables have no "N. TUR" cell: the deadline is the leftmost date on the
            # code's row.
            row_dates = [
                date
                for date in dates
                if date["x1"] <= token["x0"]
                and abs(date["y"] - token["y"]) < max(date["h"], token["h"]) * 1.5
            ]

            if row_dates:
                deadline = min(row_dates, key=lambda date: date["x0"])["text"]

        if deadline is None:
            continue

        left_prices = [
            price
            for price in prices
            if price["x1"] <= token["x0"] + token["h"]
            and abs(price["y"] - token["y"]) < max(price["h"], token["h"]) * 0.7
        ]

        if not left_prices:
            continue

        usd = max(
            left_prices,
            key=lambda price: price["x1"],
        )["text"]

        entries[code] = (
            tour_number,
            deadline,
            usd,
        )

    return program_name, entries


def render_page_images(pdf_bytes, wanted):
    """One image per page; None for pages not in `wanted` (0-based indexes)."""
    import numpy as np
    import pypdfium2 as pdfium

    document = pdfium.PdfDocument(
        pdf_bytes
    )

    try:
        for index in range(len(document)):
            if index not in wanted:
                yield None
                continue

            image = document[index].render(
                scale=OCR_SCALE
            ).to_pil().convert("RGB")

            yield np.array(image)
    finally:
        document.close()


def parse_brochure(
    pdf_bytes,
    usd_try_rate,
    include_expired=False,
    extract="ocr",
):
    reader = PdfReader(
        BytesIO(pdf_bytes)
    )

    page_texts = [
        page.extract_text() or ""
        for page in reader.pages
    ]

    today = datetime.today().date()

    if extract == "ocr":
        from rapidocr_onnxruntime import RapidOCR

        engine = RapidOCR()

        # OCR (slow on the server: ~25 s a page) only the pages that can add rows: pages
        # without a text layer and pages with at least one tour still open.
        wanted = set()

        for index, raw_text in enumerate(page_texts):
            _, entries = text_layer_entries(raw_text)

            if not raw_text.strip() or any(
                include_expired
                or datetime.strptime(deadline_text, "%d.%m.%Y").date() >= today
                for _, deadline_text, _ in entries.values()
            ):
                wanted.add(index)

        page_images = render_page_images(
            pdf_bytes,
            wanted,
        )
    else:
        page_images = (None for _ in page_texts)

    rows = []
    mismatches = 0

    for page_number, (raw_text, image) in enumerate(
        zip(page_texts, page_images),
        start=1,
    ):
        program_name, entries = text_layer_entries(
            raw_text
        )

        if image is not None:
            ocr_result, _ = engine(image)

            ocr_program, ocr_found = ocr_entries(
                ocr_result
            )

            # The text layer, when the page has one, is exact; OCR fills pages without it
            # and every difference is logged so a misreading brochure is noticed.
            for code, value in ocr_found.items():
                if code not in entries:
                    if entries:
                        logger.warning(
                            "Page %d | OCR-only code %s %s not in the text layer; skipped",
                            page_number,
                            code,
                            value,
                        )
                        mismatches += 1
                    continue

                if entries[code] != value:
                    logger.warning(
                        "Page %d | %s: text layer %s, OCR %s; using text layer",
                        page_number,
                        code,
                        entries[code],
                        value,
                    )
                    mismatches += 1

            if not entries and ocr_found:
                program_name = ocr_program
                entries = ocr_found
                logger.info(
                    "Page %d | no text layer; using %d OCR price variants",
                    page_number,
                    len(entries),
                )
            elif entries:
                logger.info(
                    "Page %d | OCR read %d of %d text-layer price variants",
                    page_number,
                    sum(1 for code in entries if code in ocr_found),
                    len(entries),
                )

        page_rows = 0

        for bank_code, (tour_number, deadline_text, usd_text) in entries.items():
            deadline = datetime.strptime(
                deadline_text,
                "%d.%m.%Y",
            ).date()

            if (
                not include_expired
                and deadline < today
            ):
                continue

            room_type = ROOM_BY_CODE_SUFFIX.get(
                bank_code[-1]
            )

            if not room_type:
                continue

            product_name = (
                f"Diyanet {program_name} - "
                f"{tour_number}. Tur - "
                f"{room_type} - "
                f"Banka Kodu {bank_code}"
            )

            price_try = usd_to_try(
                Decimal(usd_text),
                usd_try_rate,
            )

            rows.append(
                {
                    "product_name": product_name,
                    "price": price_try,
                    "category_number": CATEGORY_NUMBER,
                    "sub_category_number": SUBCATEGORY_NUMBER,
                }
            )

            page_rows += 1

        if page_rows:
            logger.info(
                "Page %d | %s | %d current price variants",
                page_number,
                program_name,
                page_rows,
            )

    if extract == "ocr":
        logger.info(
            "OCR check: %d difference(s) against the text layer",
            mismatches,
        )

    unique = {}

    for row in rows:
        unique[row["product_name"]] = row

    return list(unique.values())


def save_csv(rows, date_str):
    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = (
        DATA_DIR
        / f"diyanet_{date_str}.csv"
    )

    with output_file.open(
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        writer = csv.writer(file)

        writer.writerow(
            [
                "product_name",
                "price",
                "category_number",
                "sub_category_number",
            ]
        )

        for row in sorted(
            rows,
            key=lambda item: item[
                "product_name"
            ].casefold(),
        ):
            writer.writerow(
                [
                    row["product_name"],
                    f'{row["price"]:.2f}',
                    row["category_number"],
                    row["sub_category_number"],
                ]
            )

    return output_file


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Diyanet official Umrah scraper - "
            "CPI subcategory 0980008"
        )
    )

    parser.add_argument(
        "--date",
        default=None,
        help="Output date, e.g. 2026-10-24.",
    )

    parser.add_argument(
        "--usd-try",
        type=float,
        default=None,
        help=(
            "Manual USD/TRY rate. If omitted, "
            "TCMB ForexSelling is used."
        ),
    )

    parser.add_argument(
        "--include-expired",
        action="store_true",
        help=(
            "Also include brochure tours whose "
            "application deadline has passed."
        ),
    )

    parser.add_argument(
        "--extract",
        choices=["ocr", "text"],
        default="ocr",
        help=(
            "ocr (default): OCR every brochure page with RapidOCR, checked against the "
            "PDF text layer where one exists; text: PDF text layer only (no OCR)."
        ),
    )

    args = parser.parse_args()

    date_str = (
        args.date
        or datetime.today().strftime(
            "%Y-%m-%d"
        )
    )

    session = build_session()

    try:
        usd_try_rate = get_usd_try(
            session,
            args.usd_try,
        )

        brochures = download_pdfs(
            session
        )

    finally:
        session.close()

    unique = {}

    for name, pdf_bytes in brochures:
        brochure_rows = parse_brochure(
            pdf_bytes,
            usd_try_rate,
            include_expired=args.include_expired,
            extract=args.extract,
        )

        logger.info("%s: %d current rows", name, len(brochure_rows))

        for row in brochure_rows:
            unique[row["product_name"]] = row

    rows = list(unique.values())

    if not rows:
        logger.error(
            "No current Diyanet Umrah prices were parsed."
        )
        sys.exit(1)

    output_file = save_csv(
        rows,
        date_str,
    )

    print()
    print("------------------------------------------")
    print("Diyanet Umrah scraping completed.")
    print("subcategory_number: 0980008")
    print("Rows:", len(rows))
    print("USD/TRY:", usd_try_rate)
    print("File:", output_file)
    print("Blocks:", blockwait.summary())
    print("------------------------------------------")


if __name__ == "__main__":
    main()
