"""Map Getir categories, subcategories, and product names to TÜİK COICOP 2026 codes."""

from __future__ import annotations

import csv
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

COICOP_FOLDER_MAP: dict[int, str] = {
    1: "01_Food",
    2: "02_Alcohol_Tobacco",
    3: "03_Clothing",
    4: "04_Housing",
    5: "05_Furnishings",
    6: "06_Health",
    7: "07_Transport",
    8: "08_Communication",
    9: "09_Recreation",
    10: "10_Education",
    11: "11_Restaurants",
    12: "12_Insurance",
    13: "13_Personal_Care",
}

# Default COICOP division (1-13) by Getir top-level category slug prefix.
GETIR_SLUG_TO_COICOP: dict[str, int] = {
    "atistirmalik": 1,
    "bebek": 13,
    "cinsel-saglik": 6,
    "dondurma": 1,
    "et-tavuk-balik": 1,
    "ev-bakim": 5,
    "ev-yasam": 5,
    "evcil-hayvan": 9,
    "firindan": 1,
    "fit-form": 1,
    "indirimler": 1,
    "kahvalti": 1,
    "kisisel-bakim": 13,
    "meyve-sebze": 1,
    "su-icecek": 1,
    "sut-urunleri": 1,
    "temel-gida": 1,
    "yiyecek": 1,
}

_STOPWORDS = {
    "ve", "veya", "ile", "icin", "diger", "urunleri", "urun", "seti", "set",
    "malzemeleri", "cesitleri", "modelleri", "aksesuarlari", "genel",
    "taze", "sogutulmus", "dondurulmus", "hazir", "kucuk", "buyuk",
}


def norm_tr(value: str) -> str:
    """Normalize Turkish text to lowercase ASCII for resilient matching."""
    text = (value or "").casefold().replace("ı", "i")
    text = "".join(
        ch for ch in unicodedata.normalize("NFKD", text)
        if not unicodedata.combining(ch)
    )
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def _tokenize(value: str) -> set[str]:
    return {t for t in norm_tr(value).split() if len(t) >= 3 and t not in _STOPWORDS}


@dataclass(frozen=True)
class CoicopItem:
    code: str
    division: int
    norm_name: str
    tokens: frozenset[str]


class CoicopMapper:
    """Matches Getir category slugs, subcategories, and products to COICOP codes."""

    def __init__(self, weights_csv: Path | None = None) -> None:
        if weights_csv is None:
            repo_root = Path(__file__).resolve().parents[4]
            weights_csv = (
                repo_root / "Inflations" / "Codes" / "product-to-ctagory" / "tuik_cpi_categories_comma.csv"
            )
        self.items: list[CoicopItem] = self._load_items(weights_csv)
        self._items_by_div: dict[int, list[CoicopItem]] = {}
        for item in self.items:
            self._items_by_div.setdefault(item.division, []).append(item)

    @staticmethod
    def _load_items(weights_csv: Path) -> list[CoicopItem]:
        items: list[CoicopItem] = []
        if not weights_csv.exists():
            return items
        with open(weights_csv, encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                code = (row.get("code") or "").strip()
                if len(code) != 7 or not code.isdigit():
                    continue
                tr_name = (row.get("turkish_name") or "").strip()
                clean_name = re.sub(r"\([^)]*\)", " ", tr_name)
                norm_name = norm_tr(clean_name)
                tokens = frozenset(_tokenize(clean_name))
                if not tokens:
                    continue
                items.append(
                    CoicopItem(
                        code=code,
                        division=int(code[:2]),
                        norm_name=norm_name,
                        tokens=tokens,
                    )
                )
        return items

    @staticmethod
    def _division_for_slug(category_slug: str, sub_category_name: str = "") -> int:
        base = re.sub(r"-[A-Za-z0-9]{8,}$", "", category_slug).lower()
        sub_norm = norm_tr(sub_category_name)
        if base == "bebek" and any(k in sub_norm for k in ("mama", "biskuvi", "pure", "sut")):
            return 1
        return GETIR_SLUG_TO_COICOP.get(base, 1)

    def map_product(
        self,
        category_slug: str,
        sub_category_name: str = "",
        product_name: str = "",
    ) -> tuple[int, str]:
        """Return (category_number, sub_category_number) for a Getir item."""
        target_div = self._division_for_slug(category_slug, sub_category_name)
        slug_clean = re.sub(r"-[A-Za-z0-9]{8,}$", "", category_slug).replace("-", " ")
        context_norm = norm_tr(f"{slug_clean} {sub_category_name}")
        context_tokens = _tokenize(f"{slug_clean} {sub_category_name}")
        prod_tokens = _tokenize(product_name)
        combined_tokens = context_tokens | prod_tokens

        div_items = self._items_by_div.get(target_div, [])
        best_item: CoicopItem | None = None
        best_score = 0.0

        for item in div_items:
            if not (item.tokens & combined_tokens):
                continue
            score = 0.0
            if item.norm_name and item.norm_name in context_norm:
                score += 5.0
            ctx_overlap = len(item.tokens & context_tokens)
            prod_overlap = len(item.tokens & prod_tokens)
            coverage = len(item.tokens & combined_tokens) / len(item.tokens)
            score += ctx_overlap * 2.5 + prod_overlap * 0.75 + coverage * 2.0
            if score > best_score:
                best_score = score
                best_item = item

        if best_item is not None and best_score >= 3.0:
            return best_item.division, best_item.code

        for item in self.items:
            if item.division == target_div or item.division in (2, 4, 10, 11, 12):
                continue
            if (
                item.norm_name
                and len(item.norm_name) >= 4
                and re.search(rf"\b{re.escape(item.norm_name)}\b", context_norm)
            ):
                return item.division, item.code

        return target_div, "0"

    @staticmethod
    def folder_for_division(division: int) -> str:
        return COICOP_FOLDER_MAP.get(division, "01_Food")
