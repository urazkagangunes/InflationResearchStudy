"""Load the per-category ``adapter.py`` modules from the Code category folders.

Category folders are named after categories ("Full service/Soups"), so they
are not importable packages; each adapter is loaded from its file path
instead.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

from .hierarchy import Category

ADAPTER_FILENAME = "adapter.py"


def adapter_path(category: Category, code_root: Path) -> Path:
    return category.folder(code_root) / ADAPTER_FILENAME


def load_adapter(category: Category, code_root: Path) -> ModuleType | None:
    """Return the category's adapter module, or None if it has none.

    The module must declare ``CODE`` equal to the category code, so a file
    copied into the wrong folder is rejected instead of mislabelling data.
    """
    path = adapter_path(category, code_root)
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(f"cpi_adapters.c{category.code}", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load adapter {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if getattr(module, "CODE", None) != category.code:
        raise ValueError(f"{path} declares CODE={getattr(module, 'CODE', None)!r}, "
                         f"but its folder is category {category.code}")
    return module
