"""Find the provider scrapers under Codes/ and give them what a run shares.

Each provider has its own folder with a ``scraper.py``:

    Codes/Restaurants/<restaurant>/scraper.py
    Codes/Canteens/<university or campus outlet>/scraper.py
    Codes/Accommodations/Hotels/<booking site>/<city>/scraper.py
    Codes/Accommodations/Dormitories/<dormitory>/scraper.py

The folder name is the provider name; its results go to the same relative
folder under Datas/. A hotel provider is a city, under its booking site. Folder names such as "McDonald's" are not importable
package names, so each ``scraper.py`` is loaded from its file path. It must
define ``collect(context) -> Outcome``.
"""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date
import importlib.util
from pathlib import Path
from types import ModuleType
from urllib.parse import urlsplit

from .classification import DORMITORY_CODES, HOTEL_CODE, restaurant_codes, terminal_codes
from .http import SourceBlockedError

SCRAPER_FILENAME = "scraper.py"
RESTAURANT, HOTEL, DORMITORY, CANTEEN = "restaurant", "hotel", "dormitory", "canteen"
CANTEEN_CODES = {"1112108", "1112113", "1112120"}

# kind: (folder under Codes/ and Datas/, folder depth below it)
LAYOUT = {
    RESTAURANT: (Path("Restaurants"), 1),
    CANTEEN: (Path("Canteens"), 1),
    HOTEL: (Path("Accommodations", "Hotels"), 2),
    DORMITORY: (Path("Accommodations", "Dormitories"), 1),
}


@dataclass(frozen=True)
class Provider:
    kind: str
    relative: Path          # e.g. Restaurants/McDonald's
    codes_root: Path

    @property
    def name(self) -> str:
        return self.relative.name

    @property
    def script(self) -> Path:
        return self.codes_root / self.relative / SCRAPER_FILENAME

    def data_folder(self, datas_root: Path) -> Path:
        return datas_root / self.relative

    def allowed_codes(self, module: ModuleType | None = None) -> set[str]:
        """Codes this provider's rows may carry. A restaurant's ``EXTRA_CODES``
        (approved exceptions, e.g. 1112113 for plain simit) are added when
        they exist in the classification."""
        if self.kind == RESTAURANT:
            extra = set(getattr(module, "EXTRA_CODES", ())) & set(terminal_codes())
            return restaurant_codes() | extra
        if self.kind == HOTEL:
            return {HOTEL_CODE}
        if self.kind == CANTEEN:
            return CANTEEN_CODES & set(terminal_codes())
        return set(DORMITORY_CODES.values())

    def load(self) -> ModuleType:
        spec = importlib.util.spec_from_file_location(f"providers.{self.kind}.{abs(hash(self.relative))}",
                                                      self.script)
        if spec is None or spec.loader is None:
            raise ImportError(f"Cannot load {self.script}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        if not callable(getattr(module, "collect", None)):
            raise TypeError(f"{self.script} defines no collect(context)")
        return module


def discover(codes_root: Path) -> list[Provider]:
    """Every provider folder with a scraper.py, restaurants first, in name order."""
    providers = []
    for kind, (folder, depth) in LAYOUT.items():
        base = codes_root / folder
        if not base.is_dir():
            continue
        pattern = "/".join(["*"] * depth) + "/" + SCRAPER_FILENAME
        for script in sorted(base.glob(pattern), key=lambda p: [part.casefold() for part in p.parts]):
            providers.append(Provider(kind, script.parent.relative_to(codes_root), codes_root))
    return providers


class StoppingClient:
    """Wraps the shared client: once a host refuses access (HTTP 403/429 or
    an access check), every later request to that host in the run fails at
    once, so one refusal stops that source for all providers that use it."""

    def __init__(self, client):
        self._client = client
        self.blocked: dict[str, str] = {}

    def _check(self, url: str) -> str:
        host = urlsplit(url).hostname or ""
        if host in self.blocked:
            raise SourceBlockedError(f"{host} refused access earlier in this run; not retried "
                                     f"({self.blocked[host]})")
        return host

    def _call(self, method, url, *args):
        host = self._check(url)
        try:
            return method(url, *args)
        except SourceBlockedError as error:
            self.blocked[host] = str(error)
            raise

    def get(self, url: str) -> str:
        return self._call(self._client.get, url)

    def post_json(self, url: str, payload, headers: dict[str, str] | None = None) -> str:
        return self._call(self._client.post_json, url, payload, headers)


@dataclass
class Context:
    """What every provider's ``collect`` receives."""
    client: object
    run_date: date
    log: Callable[[str], None] = print
    quick: bool = False
    provider: str = ""
    audit: list[dict] = field(default_factory=list)

    def note(self, **entry) -> None:
        """One audit line: an item read and what happened to it."""
        self.audit.append({"provider": self.provider, **entry})
