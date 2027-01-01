"""One CSV per source and day for the 02 scrapers.

The file is <data folder>/<source>_YYYY-MM-DD.csv, the data folder mirrors the
scraper's code folder (InflationItems/Codes/... -> InflationItems/Datas/...),
and the day is taken in Europe/Istanbul: the server runs on UTC, where a run
before 03:00 would otherwise be filed under the day before.
"""

import csv
import os
import re
import tempfile
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zoneinfo import ZoneInfo

from . import FIELDS

TIMEZONE = ZoneInfo("Europe/Istanbul")


def now():
    return datetime.now(TIMEZONE)


def today():
    return now().date().isoformat()


def data_dir(code_file):
    parts = Path(code_file).resolve().parent.parts
    root = parts.index("InflationItems")
    return Path(*parts[:root + 1], "Datas", *parts[root + 2:])


def existing(folder, day):
    """The source's file for the day, under any prefix (older files carry other prefixes), or None.

    The folder holds one source's files; an --output-dir shared by several sources stops all but the first.
    """
    found = sorted(Path(folder).glob(f"*_{day}.csv"))
    return found[0] if found else None


def save(rows, folder, source, day):
    """Write coicop.row() lists as <source>_<day>.csv and return (path, rows written).

    Rows without a price are left out. An existing file for the day is never
    replaced: FileExistsError.
    """
    rows = [list(r) for r in rows if r[1] is not None and str(r[1]).strip()]
    if not rows:
        raise ValueError("no row with a price; nothing written")
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    found = existing(folder, day)
    if found:
        raise FileExistsError(found)
    path = folder / f"{source.lower()}_{day}.csv"
    tmp = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", dir=folder,
                                         suffix=".tmp", delete=False) as fh:
            tmp = Path(fh.name)
            writer = csv.writer(fh, lineterminator="\n")
            writer.writerow(FIELDS)
            writer.writerows(rows)
        # A hard link fails if the target exists, so a file written meanwhile by another run survives.
        os.link(tmp, path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
    return path, len(rows)


def fetch_html(url, final=None):
    """The page at url as text; refuses non-HTML answers, pages over 5 MB and
    redirects, unless the address it lands on matches the regex final.
    """
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as response:
        landed = response.geturl()
        moved = landed.rstrip("/") != url.rstrip("/") and not (final and re.fullmatch(final, landed))
        if moved or "text/html" not in response.headers.get("Content-Type", ""):
            raise ValueError("Beklenmeyen kaynak yaniti")
        raw = response.read(5_000_001)
        if len(raw) > 5_000_000:
            raise ValueError("Kaynak sayfasi fazla buyuk")
    return raw.decode("utf-8")


def sitemap_links(url, pattern):
    """Links in the sitemap at url that match pattern, newest first.

    News sites publish each new price list under a new link; their sitemap is
    the one place that lists those links with a date (news publication date,
    else lastmod). A sitemap that does not exist (a month not yet begun) has none.
    """
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as response:
            raw = response.read(20_000_001)
    except HTTPError as error:
        if error.code == 404:
            return []
        raise
    if len(raw) > 20_000_000:
        raise ValueError(f"Sitemap too large: {url}")
    try:
        root = ElementTree.fromstring(raw)
    except ElementTree.ParseError as error:
        raise ValueError(f"Sitemap not readable: {url}: {error}") from None
    found = []
    for node in root.iter():
        if node.tag.rsplit("}", 1)[-1] != "url":
            continue
        fields = {}
        for child in node.iter():
            # An image entry has a loc of its own; the page's comes first.
            fields.setdefault(child.tag.rsplit("}", 1)[-1], (child.text or "").strip())
        if re.search(pattern, fields.get("loc", "")):
            found.append((fields.get("publication_date") or fields.get("lastmod", ""), fields["loc"]))
    return [link for _, link in sorted(found, reverse=True)]
