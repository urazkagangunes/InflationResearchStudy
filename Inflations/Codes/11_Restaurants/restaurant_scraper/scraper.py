"""Restaurant scraper: collect public QR menus, classify items, report per category."""
from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Callable, Iterator
import csv
from dataclasses import dataclass, field
from decimal import Decimal
import hashlib
from itertools import zip_longest
from pathlib import Path
import time
from urllib.parse import unquote, urlsplit

from scraper_common.adapters import load_adapter
from scraper_common.hierarchy import CODE_ROOT, Category
from scraper_common.http import FetchError, PoliteClient, SourceBlockedError
from scraper_common.output import EMPTY, SUCCESS, CategoryOutcome, ResultRow
from scraper_common.text import fold, tidy

from .config import RestaurantConfig
from .rules import NAME_TIER, CategoryRule, MenuItem, classify, clean_product_name
from .sources.base import PriceRow
from .sources.menulux import MenuluxProvider
from .sources.menum import MenumProvider
from .staleness import find_stale_venues
from .venues import (FULL_SERVICE, LIMITED_SERVICE, is_limited_target_specialty, looks_like_restaurant,
                     venue_setting)

# Settings for which a source is configured. Canteen collection is deferred.
SOURCED_SETTINGS = {FULL_SERVICE: "Menüm.co and Menulux", LIMITED_SERVICE: "Menüm.co"}

# Problems with one menu page; the source itself keeps going.
_MENU_ERRORS = (FetchError, ValueError, KeyError, TypeError, AttributeError)


@dataclass
class VenueMenu:
    key: str          # stable source identity, e.g. "menum:katre-kebap"
    name: str         # business name as published
    slug: str         # menu address part used for setting/specialty checks
    ref: str          # short public reference written into product_name
    rows: list[PriceRow]


@dataclass
class SourceReport:
    name: str
    planned: int = 0
    fetched: int = 0
    with_items: int = 0
    venue_exclusions: Counter = field(default_factory=Counter)
    errors: list[str] = field(default_factory=list)
    stopped: str = ""

    @property
    def complete(self) -> bool:
        return not self.stopped


def _hash_order(slug: str) -> str:
    return hashlib.sha1(slug.casefold().encode("utf-8")).hexdigest()


def _interleave(*pools: list[str]) -> list[str]:
    """Round-robin the pools so an early stop still leaves a balanced sample."""
    return [url for group in zip_longest(*pools) for url in group if url is not None]


class _Source:
    name = ""
    # Venue settings whose categories need this source read completely.
    settings: frozenset[str] = frozenset(SOURCED_SETTINGS)

    def __init__(self, config: RestaurantConfig, log: Callable[[str], None],
                 sleep: Callable[[float], None] = time.sleep):
        self.config = config
        self.log = log
        self.sleep = sleep
        self.report = SourceReport(self.name)

    def plan(self, client) -> list[str]:
        raise NotImplementedError

    def fetch(self, url: str, client) -> VenueMenu | None:
        raise NotImplementedError

    def _plan_with_retries(self, client) -> list[str]:
        """The menu list decides the whole source, so a network failure there
        gets more attempts than one menu page. Refusals still stop at once."""
        attempts = self.config.menu_list_attempts
        for attempt in range(1, attempts + 1):
            try:
                return self.plan(client)
            except FetchError as error:
                if not error.network or attempt == attempts:
                    raise
                wait = self.config.menu_list_retry_wait
                self.log(f"[{self.name}] menu list unreachable ({error}); attempt {attempt + 1}/{attempts} "
                         f"in {wait:.0f} s")
                self.sleep(wait)
        raise AssertionError("unreachable")

    def collect(self, client) -> Iterator[VenueMenu]:
        try:
            urls = self._plan_with_retries(client)
        except SourceBlockedError as error:
            self.report.stopped = str(error)
            self.log(f"[{self.name}] stopped before collection: {error}")
            return
        except _MENU_ERRORS as error:
            self.report.stopped = f"menu list unavailable: {error}"
            self.log(f"[{self.name}] menu list unavailable: {error}")
            return
        self.report.planned = len(urls)
        consecutive_network = 0
        for index, url in enumerate(urls, 1):
            prefix = f"[{self.name} {index}/{len(urls)}]"
            try:
                venue = self.fetch(url, client)
            except SourceBlockedError as error:
                self.report.stopped = str(error)
                self.log(f"{prefix} access refused, source stopped: {error}")
                return
            except _MENU_ERRORS as error:
                self.report.errors.append(f"{url}: {error}")
                self.log(f"{prefix} {url}: skipped ({type(error).__name__}: {error})")
                if isinstance(error, FetchError) and error.network:
                    consecutive_network += 1
                    if consecutive_network >= self.config.max_consecutive_network_errors:
                        self.report.stopped = f"{consecutive_network} consecutive network failures"
                        self.log(f"[{self.name}] stopped: {self.report.stopped}")
                        return
                continue
            consecutive_network = 0
            self.report.fetched += 1
            if venue is None or not venue.rows:
                self.log(f"{prefix} {url}: no usable items")
                continue
            self.report.with_items += 1
            self.log(f"{prefix} {venue.name}: {len(venue.rows)} items")
            yield venue


class MenumSource(_Source):
    name = "menum"
    settings = frozenset({FULL_SERVICE, LIMITED_SERVICE})

    def __init__(self, config, log, **options):
        super().__init__(config, log, **options)
        self.provider = MenumProvider()

    @staticmethod
    def slug(url: str) -> str:
        return unquote(urlsplit(url).path).strip("/")

    def plan(self, client) -> list[str]:
        restaurants, others, limited = [], [], []
        for url in self.provider.discover(client):
            slug = self.slug(url)
            setting = venue_setting("", slug)
            if setting == FULL_SERVICE:
                (restaurants if looks_like_restaurant("", slug) else others).append(url)
            elif setting == LIMITED_SERVICE and is_limited_target_specialty("", slug):
                limited.append(url)
        cfg = self.config
        pools = [sorted(pool, key=lambda url: _hash_order(self.slug(url)))[:size] for pool, size in (
            (restaurants, cfg.menum_restaurant_menus), (others, cfg.menum_other_full_service_menus),
            (limited, cfg.menum_limited_service_menus))]
        self.log(f"[menum] sitemap: {len(restaurants)} restaurant-type, {len(others)} other full-service and "
                 f"{len(limited)} çiğ köfte/pizza/burger menus; sampling {sum(map(len, pools))}")
        return _interleave(*pools)

    def fetch(self, url, client):
        rows = self.provider.fetch(url, client)
        for reason, count in self.provider.last_stats.items():
            if reason in {"excluded_business", "excluded_demo", "excluded_currency", "excluded_image_only",
                          "excluded_outside_turkey"} and count:
                self.report.venue_exclusions[reason] += 1
        if not rows:
            return None
        slug = self.slug(rows[0].source_url or url)
        return VenueMenu(key=f"menum:{slug}", name=rows[0].details["restaurant"], slug=slug,
                         ref=f"menum.co/{slug}", rows=rows)


class MenuluxSource(_Source):
    name = "menulux"
    settings = frozenset({FULL_SERVICE})   # its reviewed menus are all full-service venues

    def __init__(self, config, log, **options):
        super().__init__(config, log, **options)
        self.provider = MenuluxProvider()

    def plan(self, client) -> list[str]:
        return list(self.config.menulux_urls)

    def fetch(self, url, client):
        rows = self.provider.fetch(url, client)
        if not rows:
            return None
        host = urlsplit(url).hostname or url
        return VenueMenu(key=rows[0].details["restaurant_id"], name=rows[0].details["restaurant"],
                         slug=host.split(".")[0], ref=host, rows=rows)


@dataclass
class Offer:
    """One classified menu item.

    product_name is "business | product | public menu reference". When the
    product name alone does not say what it is ("KIYMALI"), the menu section
    that classified it is added: "KIYMALI (PİDE)". When one menu lists the
    same name at different prices (sizes without size words), the source's
    product ID is added so each row stays identifiable: "Pizza V #48213".
    """
    venue_key: str
    venue_name: str
    product: str
    ref: str
    product_id: str
    price: Decimal

    @classmethod
    def build(cls, venue: VenueMenu, item: MenuItem, tier: str, product_id: str) -> "Offer":
        product = item.product
        if tier != NAME_TIER and item.section:
            product = f"{product} ({item.section})"
        return cls(venue.key, venue.name, product, venue.ref, product_id, item.price)

    def label(self, with_id: bool = False) -> str:
        product = f"{self.product} #{self.product_id}" if with_id and self.product_id else self.product
        return f"{self.venue_name} | {product} | {self.ref}"


def labelled(offers: list[Offer]) -> list[tuple[str, Decimal]]:
    """(product_name, price) pairs, unique, with IDs only where names collide."""
    prices: dict[str, set[Decimal]] = defaultdict(set)
    for offer in offers:
        prices[offer.label()].add(offer.price)
    pairs = {(offer.label(with_id=len(prices[offer.label()]) > 1), offer.price) for offer in offers}
    return sorted(pairs, key=lambda pair: (pair[0].casefold(), pair[1]))


AUDIT_FIELDS = ("source_ref", "venue", "venue_setting", "section", "product", "price", "assigned_code",
                "tier", "reason", "stale_venue_ratio")


class RestaurantScraper:
    def __init__(self, config: RestaurantConfig | None = None, *, client=None, code_root: Path = CODE_ROOT,
                 sources: list[_Source] | None = None, log: Callable[[str], None] = print,
                 audit_path: Path | None = None):
        """``audit_path``: optional CSV listing every collected item with the
        category it was assigned to or the reason it was not."""
        self.config = config or RestaurantConfig()
        self.client = client
        self.code_root = code_root
        self.log = log
        self._sources = sources
        self.audit_path = audit_path
        self.summary: dict = {}

    def _load_rules(self, targets: list[Category], outcomes: dict[str, CategoryOutcome]) -> dict[str, CategoryRule]:
        rules = {}
        for category in targets:
            try:
                module = load_adapter(category, self.code_root)
                if module is None:
                    outcomes[category.code] = CategoryOutcome.failed("no adapter.py in its Code folder")
                    continue
                rules[category.code] = CategoryRule.from_adapter(module)
            except Exception as error:  # a broken adapter fails its own category only
                outcomes[category.code] = CategoryOutcome.failed(f"adapter error: {type(error).__name__}: {error}")
        return rules

    def run(self, targets: list[Category]) -> dict[str, CategoryOutcome]:
        by_code = {category.code: category for category in targets}
        outcomes: dict[str, CategoryOutcome] = {}
        rules = self._load_rules(targets, outcomes)
        active = {code: rule for code, rule in rules.items() if rule.setting in SOURCED_SETTINGS}
        for code, rule in rules.items():
            if code not in active:
                outcomes[code] = CategoryOutcome.failed(
                    f"no source configured for {rule.setting} venues (canteen collection is deferred)")
        if not active:
            return outcomes

        client = self.client or PoliteClient(self.config.request_delay, self.config.request_timeout)
        sources = self._sources if self._sources is not None else [
            MenumSource(self.config, self.log), MenuluxSource(self.config, self.log)]
        venues = [venue for source in sources for venue in source.collect(client)]

        counts: Counter = Counter()
        offers: dict[str, list[Offer]] = defaultdict(list)
        venue_items: dict[str, list[tuple[str, Decimal]]] = {}
        venue_settings: Counter = Counter()
        audit: list[dict] = []
        all_rules = list(rules.values())
        # Menüm.co can publish one menu under differently-cased addresses; its
        # product IDs are platform-wide, so shared IDs reveal the duplicate.
        seen_ids: dict[str, str] = {}
        unique_venues = []
        for venue in venues:
            source = venue.key.split(":", 1)[0]
            ids = {f"{source}:{row.details['product_id']}" for row in venue.rows if row.details.get("product_id")}
            duplicate_of = seen_ids.get(venue.key) or next((seen_ids[i] for i in ids if i in seen_ids), None)
            if duplicate_of:
                counts["duplicate_menu"] += 1
                self.log(f"[duplicate] {venue.ref} repeats {duplicate_of}; not counted twice")
                continue
            seen_ids.update({i: venue.key for i in ids} | {venue.key: venue.key})
            unique_venues.append(venue)
        venues = unique_venues
        for venue in venues:
            setting = venue_setting(venue.name, venue.slug)
            venue_settings[setting] += 1
            items = [(MenuItem(venue.key, venue.name, venue.slug, setting, tidy(row.details.get("category")),
                               clean_product_name(row.details.get("product_name") or row.name), row.price),
                      str(row.details.get("product_id") or ""))
                     for row in venue.rows]
            venue_items[venue.key] = [(fold(item.product), item.price) for item, _ in items]
            for item, product_id in items:
                if setting in SOURCED_SETTINGS:
                    match = classify(item, all_rules)
                    counts[match.reason] += 1
                    if match.code in active:
                        offers[match.code].append(Offer.build(venue, item, match.tier, product_id))
                else:
                    match = None
                if self.audit_path is not None:
                    audit.append({"source_ref": venue.ref, "venue": venue.name, "venue_setting": setting,
                                  "section": item.section, "product": item.product, "price": item.price,
                                  "assigned_code": (match.code or "") if match else "",
                                  "tier": match.tier if match else "",
                                  "reason": match.reason if match else "venue_setting_not_collected",
                                  "_key": venue.key})

        cfg = self.config
        staleness = find_stale_venues(venue_items, ratio_threshold=cfg.stale_price_ratio,
                                      min_venues_per_item=cfg.stale_min_venues_per_item,
                                      min_items_per_venue=cfg.stale_min_items_per_venue)
        names = {venue.key: venue.name for venue in venues}
        for key, ratio in sorted(staleness.stale.items()):
            self.log(f"[stale] excluded {names.get(key, key)} ({key}): prices at {ratio:.0%} of the run median")
        if self.audit_path is not None:
            self._write_audit(audit, staleness.stale)

        for code, rule in active.items():
            category = by_code[code]
            kept = [offer for offer in offers[code] if offer.venue_key not in staleness.stale]
            rows = [ResultRow.for_category(category, label, price) for label, price in labelled(kept)]
            venue_count = len({offer.venue_key for offer in kept})
            serving = [source for source in sources if rule.setting in source.settings]
            stopped = [f"{source.name}: {source.report.stopped}" for source in serving if not source.report.complete]
            # A partial sample would put a change of venues into the price
            # series, so the category fails and an existing file is kept.
            if stopped:
                outcomes[code] = CategoryOutcome.failed(f"incomplete sources ({'; '.join(stopped)}); "
                                                        f"{len(rows)} prices collected, not saved")
            elif rows:
                outcomes[code] = CategoryOutcome(SUCCESS, rows, f"{len(rows)} prices from {venue_count} venues")
            elif any(source.report.fetched for source in serving):
                outcomes[code] = CategoryOutcome(EMPTY, [], f"no matching items on {len(venues)} menus read "
                                                            f"({SOURCED_SETTINGS[rule.setting]})")
            else:
                outcomes[code] = CategoryOutcome.failed("no prices collected; no menu could be read")

        self.summary = {
            "sources": {source.name: source.report for source in sources},
            "venues": len(venues), "venue_settings": dict(venue_settings),
            "items": dict(counts), "stale_venues": dict(staleness.stale),
            "staleness_assessed": staleness.assessed, "staleness_unassessed": staleness.unassessed,
        }
        self._log_summary(sources)
        return outcomes

    def _write_audit(self, audit: list[dict], stale: dict[str, float]) -> None:
        """Every collected item and what happened to it. UTF-8 with a BOM so
        spreadsheet programs show Turkish letters; not a result file."""
        self.audit_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.audit_path, "w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, AUDIT_FIELDS, extrasaction="ignore")
            writer.writeheader()
            for row in audit:
                writer.writerow({**row, "stale_venue_ratio": stale.get(row["_key"], "")})
        self.log(f"[audit] {len(audit)} items written to {self.audit_path}")

    def _log_summary(self, sources) -> None:
        s = self.summary
        for source in sources:
            r = source.report
            excluded = ", ".join(f"{k.removeprefix('excluded_')} {v}" for k, v in r.venue_exclusions.items())
            self.log(f"[summary] {source.name}: {r.fetched}/{r.planned} menus read, {r.with_items} with items, "
                     f"{len(r.errors)} errors" + (f", venues excluded: {excluded}" if excluded else "")
                     + (f", STOPPED: {r.stopped}" if r.stopped else ""))
        settings = ", ".join(f"{k} {v}" for k, v in sorted(s["venue_settings"].items()))
        items = ", ".join(f"{k} {v}" for k, v in sorted(s["items"].items()))
        self.log(f"[summary] venues: {settings or 'none'}; items: {items or 'none'}")
        self.log(f"[summary] stale check: {s['staleness_assessed']} venues assessed, "
                 f"{s['staleness_unassessed']} without enough standard items, {len(s['stale_venues'])} excluded")
