"""Restaurant scraper configuration. See Code/COLLECTION_NOTES.md for the reasoning.

Sources: public QR menus on two Turkish platforms, Menüm.co (menum.co) and
Menulux (*.qr.menulux.com). Scope: Turkey-wide, as available on those
platforms; menus in another currency or in Northern Cyprus are excluded.
Currency: TRY. Price basis: the price published on the menu at collection
time, VAT included as displayed, per portion/size as listed, no service charge.
"""
from __future__ import annotations

from dataclasses import dataclass

from .sources.menulux import CURATED_URLS as MENULUX_URLS


@dataclass(frozen=True)
class RestaurantConfig:
    # Seconds between consecutive requests (all hosts share one queue).
    request_delay: float = 5.0
    request_timeout: float = 30.0

    # Menüm.co menus fetched per run, chosen from its public sitemap. Each pool
    # is ordered by a hash of the menu address, so runs revisit the same menus
    # and newly listed ones mix in. About 40% of listed menus are empty.
    # Default total: 300 menus, about 25 minutes at a 5 s delay.
    menum_restaurant_menus: int = 120   # names suggesting lokanta/kebap/pide/... (full service)
    menum_other_full_service_menus: int = 80   # cafés and other full-service venues
    menum_limited_service_menus: int = 100   # çiğ köfte, pizza and burger businesses

    # Reviewed public Menulux menus (each costs two requests).
    menulux_urls: tuple[str, ...] = MENULUX_URLS

    # Stop a source after this many consecutive network failures.
    max_consecutive_network_errors: int = 3

    # The menu list (Menüm.co's sitemap) decides a whole source, so a network
    # failure there is tried this many times, this many seconds apart (each
    # attempt includes the client's own retry): about 4.5 minutes in all.
    menu_list_attempts: int = 3
    menu_list_retry_wait: float = 90.0

    # Stale-menu check (see staleness.py): a venue whose standard items (tea,
    # Turkish coffee, ayran, cola, water, ...) cost less than this share of
    # the run's median for the same items is treated as an abandoned menu.
    stale_price_ratio: float = 0.35
    stale_min_venues_per_item: int = 8
    stale_min_items_per_venue: int = 2

    @classmethod
    def quick(cls) -> "RestaurantConfig":
        """A small sample (about 3 minutes) to check that everything works."""
        return cls(menum_restaurant_menus=12, menum_other_full_service_menus=8,
                   menum_limited_service_menus=10, menulux_urls=MENULUX_URLS[:1])
