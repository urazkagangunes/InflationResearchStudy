"""Map Pazarama categories and product names to TÜİK COICOP 2026 codes."""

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

# Fallback COICOP division (1-13) by Pazarama category prefix (K01-K12).
PAZARAMA_PREFIX_TO_COICOP: dict[str, int] = {
    "K01": 5,   # Anne, Bebek, Oyuncak (strollers, nursery, toys)
    "K02": 13,  # Ayakkabı, Çanta, Aksesuar, Saat, Mücevher
    "K03": 9,   # Evcil Hayvan / Hobi
    "K04": 8,   # Elektronik, Telefon, Bilgisayar
    "K05": 5,   # Ev, Yaşam, Mobilya, Mutfak, Yapı Market
    "K06": 9,   # Kitap, Kırtasiye, Ofis, Müzik
    "K07": 13,  # Kozmetik, Kişisel Bakım, Parfüm
    "K08": 3,   # Moda, Giyim
    "K09": 9,   # Dijital Ürünler, Oyun, Eğlence
    "K10": 9,   # Spor, Outdoor
    "K11": 1,   # Süpermarket, Gıda, İçecek
    "K12": 7,   # Otomotiv, Motosiklet, Yapı/Aksesuar
}

# Common Turkish stopwords / generic modifiers to ignore during token scoring.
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
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    return text


def _tokenize(value: str) -> set[str]:
    return {t for t in norm_tr(value).split() if len(t) >= 3 and t not in _STOPWORDS}


@dataclass(frozen=True)
class CoicopItem:
    code: str
    division: int
    norm_name: str
    tokens: frozenset[str]


class CoicopMapper:
    """Matches Pazarama category slugs and product names to COICOP codes."""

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

    def map_category_and_product(
        self,
        category_slug: str,
        category_prefix: str = "",
        product_name: str = "",
    ) -> tuple[int, str]:
        """Return (category_number, sub_category_number) for a Pazarama item."""
        prefix_div = PAZARAMA_PREFIX_TO_COICOP.get(category_prefix.upper(), 5)
        slug_clean = re.sub(r"-k-[kK]\d+$", "", category_slug).replace("-", " ")
        slug_norm = norm_tr(slug_clean)
        slug_tokens = _tokenize(slug_clean)
        prod_tokens = _tokenize(product_name)
        combined_tokens = slug_tokens | prod_tokens

        # Search within the prefix's COICOP division first; only fall back to
        # other divisions on a strong phrase match in the category slug itself.
        div_items = self._items_by_div.get(prefix_div, [])
        best_item: CoicopItem | None = None
        best_score = 0.0

        for item in div_items:
            if not (item.tokens & combined_tokens):
                continue
            score = 0.0
            if item.norm_name and item.norm_name in slug_norm:
                score += 5.0
            slug_overlap = len(item.tokens & slug_tokens)
            prod_overlap = len(item.tokens & prod_tokens)
            coverage = len(item.tokens & combined_tokens) / len(item.tokens)
            score += slug_overlap * 2.5 + prod_overlap * 0.75 + coverage * 2.0
            if score > best_score:
                best_score = score
                best_item = item

        if best_item is not None and best_score >= 3.5:
            return best_item.division, best_item.code

        # Cross-division fallback only when the COICOP item name appears as a whole phrase
        # in the category slug (skipping Division 2 since Pazarama does not sell alcohol/tobacco).
        for item in self.items:
            if item.division in (prefix_div, 2):
                continue
            if item.norm_name and len(item.norm_name) >= 4:
                if re.search(rf"\b{re.escape(item.norm_name)}\b", slug_norm):
                    return item.division, item.code

        return prefix_div, "0"

    @staticmethod
    def folder_for_division(division: int) -> str:
        return COICOP_FOLDER_MAP.get(division, "05_Furnishings")
