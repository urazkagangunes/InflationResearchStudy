"""Project folders and the naming rule shared by Codes/ and Datas/."""
from __future__ import annotations

from datetime import date
from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CATEGORY_CSV = PROJECT_ROOT / "CPI_category_11.csv"
CODES_ROOT = PROJECT_ROOT / "Codes"
DATAS_ROOT = PROJECT_ROOT / "Datas"

_INVALID_PATH_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def safe_name(name: str) -> str:
    """Folder/file name for a provider: unchanged unless Windows forbids it.

    Invalid characters become "_" and trailing dots/spaces are dropped. The
    same rule names the Codes/ and Datas/ folders and the result files.
    """
    cleaned = _INVALID_PATH_CHARS.sub("_", name).rstrip(" .")
    if not cleaned:
        raise ValueError(f"Provider name {name!r} has no usable path characters")
    return cleaned


def result_filename(provider: str, run_date: date) -> str:
    """``<provider-name>_<yyyy-mm-dd>.csv``."""
    return f"{safe_name(provider)}_{run_date:%Y-%m-%d}.csv"
