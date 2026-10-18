"""Display cleanup and accent-insensitive matching for Turkish text."""
from __future__ import annotations

import html
import unicodedata
from typing import Any


def tidy(text: Any) -> str:
    """Collapse display whitespace, including HTML nonbreaking spaces."""
    if text is None:
        return ""
    value = html.unescape(str(text)).replace("​", "").replace("﻿", "")
    return " ".join(value.split()).strip()


def fold(text: Any) -> str:
    """Lowercase and strip accents for pattern matching, never for output.

    Turkish letters collapse to their ASCII bases (ç→c, ğ→g, ı/İ→i, ö→o, ş→s,
    ü→u), so a rule written as ``corba`` matches "ÇORBA", "Çorbası" and
    "corba". ``İ``.casefold() yields i plus a combining dot, removed here.
    """
    value = tidy(text).casefold().replace("ı", "i")
    decomposed = unicodedata.normalize("NFKD", value)
    return "".join(char for char in decomposed if not unicodedata.combining(char))
