"""
Where a day's Hepsiemlak rows live on disk, shared by scraper.py and launcher.py (standard library only).

Layout: ``Datas/04_Housing/Hepsiemlak/<Province>/YYYY-MM-DD.csv``, one folder per province named as the
site writes it (``İstanbul``, ``Ağrı``, ...). File names carry no person: the shards in ``shards.json``
split the provinces, so each province folder gets one file a day from whoever owns that province. A
shard's files of a day are the day's file in the folders of its own provinces (``shard_day_files``).

Before 2026-11-30 the file name carried the shard (``<Province>/YYYY-MM-DD_<shard>.csv``, and before
2026-11-28 one ``Hepsiemlak/YYYY-MM-DD_<shard>.csv`` for the whole day). ``migrate_legacy`` moves such
files of the day being crawled into the current names, so a crawl started with an older version resumes
into the same files.
"""

import csv
import io
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parents[2] / "Datas" / "04_Housing" / "Hepsiemlak"
SHARDS_FILE = HERE / "shards.json"
UNKNOWN_PROVINCE = "Unknown"  # folder for a card whose location names no province (should not happen)

# Windows/POSIX-unfriendly characters in a folder name; Turkish letters stay as they are ("İstanbul")
BAD_FS_CHARS = re.compile(r'[\\/:*?"<>|\x00-\x1f]')
# province folder name -> the site's URL slug used in shards.json ("Şanlıurfa" -> "sanliurfa")
_ASCII = str.maketrans("İIıŞşĞğÜüÖöÇçÂâÎîÛû", "IIiSsGgUuOoCcAaIiUu")


def folder_name(province: str) -> str:
    """Province value of a card -> folder name ("İstanbul", "Ağrı", ...)."""
    name = BAD_FS_CHARS.sub("-", (province or "").strip()).strip(". ")
    return name or UNKNOWN_PROVINCE


def province_slug(folder: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", folder.translate(_ASCII).lower()).strip("-")


def shard_slugs(shard: str) -> set[str]:
    return set(json.loads(SHARDS_FILE.read_text(encoding="utf-8"))[shard])


def shard_day_files(csv_name: str, shard: str | None) -> list[Path]:
    """``<Province>/<csv_name>`` files on disk; with a shard, only those of the shard's own provinces."""
    files = sorted(DATA_DIR.glob(f"*/{csv_name}"))
    if shard is None:
        return files
    mine = shard_slugs(shard)
    return [f for f in files if province_slug(f.parent.name) in mine]


def _read(path: Path) -> tuple[list[str], list[list[str]]]:
    text = path.read_bytes().decode("utf-8-sig")
    rows = [r for r in csv.reader(io.StringIO(text, newline="")) if r]  # skip blank lines
    return (rows[0], rows[1:]) if rows else ([], [])


def _append(target: Path, header: list[str], rows: list[list[str]]):
    """Append rows to target (header written when the file is new), as csv.DictWriter writes them."""
    target.parent.mkdir(parents=True, exist_ok=True)
    new = not target.exists() or target.stat().st_size == 0
    if not new and _read(target)[0] != header:
        raise ValueError(f"{target} has a different header; not merging into it")
    with target.open("a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(header)
        w.writerows(rows)


def migrate_legacy(day: str, shard: str) -> int:
    """Move ``<Province>/<day>_<shard>.csv`` and a flat ``<day>_<shard>.csv`` into ``<Province>/<day>.csv``.

    Returns the number of files moved. Rows keep their order; a target that already exists is appended to.
    """
    old_name, new_name = f"{day}_{shard}.csv", f"{day}.csv"
    moved = 0
    for old in sorted(DATA_DIR.glob(f"*/{old_name}")):
        new = old.parent / new_name
        if new.exists():
            header, rows = _read(old)
            _append(new, header, rows)
            old.unlink()
        else:
            old.rename(new)
        moved += 1
    flat = DATA_DIR / old_name
    if flat.exists():
        header, rows = _read(flat)
        if "Province" in header:
            pi = header.index("Province")
            groups: dict[str, list[list[str]]] = {}
            for r in rows:
                groups.setdefault(folder_name(r[pi] if pi < len(r) else ""), []).append(r)
            for province, part in groups.items():
                _append(DATA_DIR / province / new_name, header, part)
            flat.unlink()
            moved += 1
    return moved
