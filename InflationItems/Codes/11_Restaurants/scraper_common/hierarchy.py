"""Load and validate the CPI category 11 structure and resolve folder paths.

``CPI_category_11.csv`` stores codes only for terminal categories. The codes
of the intermediate classes come from the source PDF (printed page 52) and are
listed in the project README; they are repeated here so that every row,
including the two distinct "Accommodation services" levels, resolves by code
rather than by name.

Folders and result files use the short names in ``FOLDER_NAMES`` (e.g.
"Hamburger" for "Hamburger (limited-service restaurants)"); the official names
stay in the CSV, the reports and the adapters' docstrings.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CATEGORY_CSV = PROJECT_ROOT / "CPI_category_11.csv"
CODE_ROOT = PROJECT_ROOT / "Code"
DATA_ROOT = PROJECT_ROOT / "Data"

CSV_COLUMNS = ("product_names", "category_number", "sub_category_number", "parent-class")

# code: (class name, parent code)
INTERMEDIATE_CLASSES: dict[str, tuple[str, str | None]] = {
    "11": ("Restaurants and accommodation services", None),
    "111": ("Food and beverage serving services", "11"),
    "1111": ("Restaurants, cafés and the like", "111"),
    "11111": ("Restaurants, cafés and the like – with full service", "1111"),
    "11112": ("Restaurants, cafés and the like – with limited service", "1111"),
    "1112": ("Canteens, cafeterias and refectories", "111"),
    "11121": ("Canteens and cafeterias of universities, schools and kindergartens", "1112"),
    "112": ("Accommodation services", "11"),
    "1120": ("Accommodation services", "112"),
    "11201": ("Hotels, motels, inns and similar accommodation services", "1120"),
    "11203": ("Accommodation services of boarding schools, universities and other educational establishments", "1120"),
}

# code: short folder name, for every class on a path to a terminal category.
# The service setting is already given by the parent folder, so terminal names
# drop it. Both "Accommodation services" levels (112 and 1120) are kept.
FOLDER_NAMES: dict[str, str] = {
    "11": "Restaurants and accommodation",
    "111": "Food and beverage",
    "1111": "Restaurants and cafés",
    "11111": "Full service",
    "1111130": "Soups",
    "1111131": "Hot meals",
    "1111132": "Kebabs",
    "1111133": "Pide",
    "1111135": "Sandwiches",
    "1111144": "Desserts",
    "1111148": "Breakfast",
    "1111152": "Hot beverages",
    "1111153": "Cold beverages",
    "1111155": "Ayran",
    "1111156": "Alcoholic beverages",
    "11112": "Limited service",
    "1111207": "Çiğ köfte",
    "1111231": "Pizza",
    "1111237": "Hamburger",
    "1112": "Canteens",
    "11121": "School canteens",
    "1112108": "Toast",
    "1112113": "Simit",
    "1112120": "Tea",
    "112": "Accommodation",
    "1120": "Accommodation",
    "11201": "Hotels",
    "1120101": "Hotel",
    "11203": "Dormitories",
    "1120301": "Private dormitory",
    "1120398": "Public dormitory",
}

RESTAURANT_ROOT_CODE = "111"
ACCOMMODATION_ROOT_CODE = "112"
# The README's current structure; a mismatch means the CSV was changed or damaged.
EXPECTED_TARGET_COUNTS = {RESTAURANT_ROOT_CODE: 17, ACCOMMODATION_ROOT_CODE: 3}

_INVALID_PATH_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def safe_name(name: str) -> str:
    """Folder/file name for a category: unchanged unless the OS forbids it.

    Windows-invalid characters become "_" and trailing dots/spaces are
    dropped. The same rule is used for Code, Data and result filenames.
    """
    cleaned = _INVALID_PATH_CHARS.sub("_", name).rstrip(" .")
    if not cleaned:
        raise ValueError(f"Category name {name!r} has no usable path characters")
    return cleaned


@dataclass(frozen=True)
class Category:
    code: str                     # sub_category_number, e.g. "1111130"
    name: str
    parent_code: str
    path_codes: tuple[str, ...]   # root class "11" first, this category last
    path_names: tuple[str, ...]
    category_number: str = "11"   # the CSV's category_number column

    @property
    def parent_name(self) -> str:
        return self.path_names[-2]

    @property
    def short_name(self) -> str:
        """Name used for this category's folder and result files."""
        return FOLDER_NAMES[self.code]

    def is_under(self, code: str) -> bool:
        return code in self.path_codes[:-1]

    def folder(self, root: Path) -> Path:
        return root.joinpath(*(safe_name(FOLDER_NAMES[code]) for code in self.path_codes))


class HierarchyError(ValueError):
    pass


@dataclass(frozen=True)
class Hierarchy:
    terminals: tuple[Category, ...]

    @property
    def restaurant_targets(self) -> list[Category]:
        return [c for c in self.terminals if c.is_under(RESTAURANT_ROOT_CODE)]

    @property
    def accommodation_targets(self) -> list[Category]:
        return [c for c in self.terminals if c.is_under(ACCOMMODATION_ROOT_CODE)]

    @classmethod
    def load(cls, csv_path: Path = CATEGORY_CSV) -> "Hierarchy":
        # utf-8-sig: the file starts with a byte-order mark.
        with open(csv_path, encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if tuple(reader.fieldnames or ()) != CSV_COLUMNS:
                raise HierarchyError(f"Unexpected columns {reader.fieldnames}; expected {list(CSV_COLUMNS)}")
            rows = [{key: (value or "").strip() for key, value in row.items()} for row in reader]
        return cls.from_rows(rows)

    @classmethod
    def from_rows(cls, rows: list[dict[str, str]]) -> "Hierarchy":
        errors = []
        if any(row["category_number"] != "11" for row in rows):
            errors.append("every row must have category_number 11")

        intermediate = sorted((row["product_names"], row["parent-class"])
                              for row in rows if not row["sub_category_number"])
        expected = sorted((name, parent or "") for name, parent in INTERMEDIATE_CLASSES.values())
        if intermediate != expected:
            errors.append("intermediate rows do not match the README's classification mapping")

        terminals = []
        seen_codes = set()
        for row in rows:
            code, parent = row["sub_category_number"], row["parent-class"]
            if not code:
                continue
            if not re.fullmatch(r"\d{7}", code) or code in seen_codes:
                errors.append(f"invalid or duplicate subcategory code {code!r}")
                continue
            seen_codes.add(code)
            if parent not in INTERMEDIATE_CLASSES or not code.startswith(parent):
                errors.append(f"{code} has unknown or inconsistent parent class {parent!r}")
                continue
            if code not in FOLDER_NAMES:
                errors.append(f"{code} has no short folder name in FOLDER_NAMES")
                continue
            codes, names = [code], [row["product_names"]]
            walk: str | None = parent
            while walk:
                name, walk_parent = INTERMEDIATE_CLASSES[walk]
                codes.append(walk)
                names.append(name)
                walk = walk_parent
            terminals.append(Category(code=code, name=row["product_names"], parent_code=parent,
                                      path_codes=tuple(reversed(codes)), path_names=tuple(reversed(names)),
                                      category_number=row["category_number"]))

        hierarchy = cls(tuple(terminals))
        for root, expected_count in EXPECTED_TARGET_COUNTS.items():
            found = sum(1 for c in terminals if c.is_under(root))
            if found != expected_count:
                errors.append(f"expected {expected_count} terminal categories under {root}, found {found}")
        folders = [c.folder(Path()) for c in terminals]
        if len(set(folders)) != len(folders):
            errors.append("two categories share a folder; make their FOLDER_NAMES distinct")
        if errors:
            raise HierarchyError("Invalid category structure: " + "; ".join(errors))
        return hierarchy
