"""
Migros Category Discovery Module
=================================

This module provides comprehensive category discovery functionality for the Migros
product scraping system by systematically probing the REST API to extract the complete
product taxonomy.

Public Interface
----------------
fetch_categories(session=None) -> tuple[list[dict], list[dict]]
    Discovers the scrapable food categories from the Migros API and returns them
    together with the top-level sections whose discovery failed.
    Each category dictionary contains id, name, parent_id, parent_name, and product_count.

Discovery Strategy
-----------------
The module walks Migros's food sections (IDs 2-6, 124-126, 1051, 70651 and the
baby-food part of 9) to map the group 01 catalog:

1. **API Probing**: Each top-level category is queried against the search endpoint
2. **Aggregation Analysis**: Response payloads contain aggregationGroups with category filters
3. **Subcategory Extraction**: The 'kategoriler' aggregation group provides all available subcategories
4. **Filter Processing**: Subcategories with zero products are automatically excluded

API Integration
--------------
The discovery process uses the Migros REST search endpoint with specific parameters:
- category-id: Top-level category identifier
- Response parsing: aggregationGroups.kategoriler.aggregationInfos array
- Count validation: Filters out categories with product_count == 0

Fallback Behavior
-----------------
When top-level categories lack subcategory filters:
- The top-level category is retained as a standalone entry
- parent_id is set to None to indicate top-level status
- Product fetching adapts to use only category-id parameter

Data Structure
--------------
Each returned category dictionary contains:
- id: Unique category identifier
- name: Human-readable category name (Turkish)
- parent_id: Parent category identifier (None for top-level)
- parent_name: Parent category name (None for top-level)
- product_count: Number of products in category

Error Handling
--------------
- Requests go through product_fetcher.fetch_json (429-aware retries)
- A section that still fails is returned in the failed list, never scraped whole
- Missing aggregation groups trigger fallback mode
- Malformed category data is filtered out

Performance Considerations
-------------------------
- Single session reuse across multiple API calls
- Minimal memory footprint with streaming JSON parsing
- Efficient string operations for category name processing
- Configurable timeout settings for API requests

Deduplication
-------------
A ``seen_ids`` set prevents the same sub-category ID from appearing twice
in the final list, which can otherwise happen when a sub-category is shared
between two top-level buckets.

"""

import re
import time
import logging
from typing import Optional

import requests

import config
from product_fetcher import FetchError, fetch_json

logger = logging.getLogger(__name__)

# Food sections only (group 01). The rest of the verified top-level IDs are
# 7 Deterjan, 8 Kişisel Bakım, 10 Ev-Yaşam, 158 Oyuncak, 160 Evcil Hayvan,
# 165 Kitap and 166 Elektronik; they are not scraped.
# 124-126, 1051 and 70651 are food sections that do not show up as
# sub-categories of 2-6; their IDs come from the category sitemap, where
# IDs are written in hex (dondurulmus-gida-c-7c = 124).
# "subcategories" keeps only the sub-categories whose label matches the regex:
# from Bebek only "Bebek Beslenme" (baby food), not nappies, wipes or
# "Mama Sandalyesi" (high chairs).
TOP_LEVEL_CATEGORIES = [
    {"id": "2",   "name": "Meyve, Sebze"},
    {"id": "3",   "name": "Et, Tavuk, Balık"},
    {"id": "4",   "name": "Süt, Kahvaltılık"},
    {"id": "5",   "name": "Temel Gıda"},
    {"id": "6",   "name": "İçecek"},
    {"id": "70651", "name": "Atıştırmalık"},
    {"id": "1051",  "name": "Dondurma"},
    {"id": "124",   "name": "Dondurulmuş Gıda"},
    {"id": "125",   "name": "Hazır Yemek, Meze"},
    {"id": "126",   "name": "Fırın, Pastane"},
    {"id": "9",   "name": "Bebek", "subcategories": r"beslenme"},
]


def _make_session() -> requests.Session:
    """Create a new ``requests.Session`` pre-loaded with the default headers.

    Returns
    -------
    requests.Session
        A session with ``config.DEFAULT_HEADERS`` already applied.
    """
    session = requests.Session()
    session.headers.update(config.DEFAULT_HEADERS)
    return session


def _fetch_subcategories(
    session: requests.Session,
    parent_id: str,
    parent_name: str,
) -> list[dict]:
    """Query the API for a top-level category and extract sub-category filters.

    Sends a page-1 search request for ``parent_id`` and parses the
    ``aggregationGroups[kategoriler].aggregationInfos`` list from the JSON
    response body.  Only entries with ``count > 0`` are returned.

    Args
    ----
    session : requests.Session
        Active session with the required headers already set.
    parent_id : str
        Top-level category ID (e.g. ``"2"`` for Meyve, Sebze).
    parent_name : str
        Human-readable label for ``parent_id`` (used in log messages and the
        returned dicts).

    Returns
    -------
    list[dict]
        Each dict has the shape::

            {
              "id":           "101",          # sub-category filter value
              "name":         "Meyve",
              "parent_id":    "2",
              "parent_name":  "Meyve, Sebze",
              "product_count": 50,
            }

    Raises
    ------
    FetchError
        When the request still fails after all retries.
    """
    data = fetch_json(session, {
        "category-id": parent_id,
        "sayfa": 1,
        "sirala": config.DEFAULT_SORT,
    }).get("data", {})
    subcats = []

    for agg_group in data.get("aggregationGroups", []):
        if agg_group.get("requestParamKey") != "kategoriler":
            continue
        for item in agg_group.get("aggregationInfos", []):
            sub_id = item.get("requestParameter") or item.get("id")
            sub_name = item.get("label", "")
            count = item.get("count", 0)
            if sub_id and count > 0:
                subcats.append({
                    "id": sub_id,
                    "name": sub_name,
                    "parent_id": parent_id,
                    "parent_name": parent_name,
                    "product_count": count,
                })

    logger.debug(
        "Top-level category '%s' (id=%s): %d subcategories found.",
        parent_name, parent_id, len(subcats),
    )
    return subcats


def fetch_categories(
    session: Optional[requests.Session] = None,
) -> tuple[list[dict], list[dict]]:
    """Return the flat list of scrapable (sub)categories and the failed sections.

    Iterates over every entry in ``TOP_LEVEL_CATEGORIES``, calls
    ``_fetch_subcategories``, and collects the results.  Duplicate IDs are
    silently skipped.  Top-level categories that expose no sub-categories are
    included as a fallback entry (see module docstring), except sections with a
    ``subcategories`` filter, which are never scraped whole.

    Args
    ----
    session : requests.Session, optional
        Shared session to reuse.  A new session is created automatically when
        ``None`` is passed.

    Returns
    -------
    tuple[list[dict], list[dict]]
        ``(categories, failed)``.  ``categories`` is a flat list of category
        dicts, each with the shape::

            {
              "id":            "101",         # ?kategoriler= filter value
              "name":          "Meyve",
              "parent_id":     "2",           # ?category-id= value; None for fallbacks
              "parent_name":   "Meyve, Sebze",# None for fallbacks
              "product_count": 50,            # None for fallbacks
            }

        ``failed`` holds the ``TOP_LEVEL_CATEGORIES`` entries whose
        sub-categories could not be fetched (or matched no sub-category), so
        the caller can report the run as incomplete.

    Notes
    -----
    A pause of ``config.REQUEST_DELAY`` is inserted between top-level requests
    to avoid triggering rate-limiting on the Migros API.
    """
    if session is None:
        session = _make_session()

    all_categories: list[dict] = []
    failed: list[dict] = []
    seen_ids: set[str] = set()

    for top in TOP_LEVEL_CATEGORIES:
        logger.info(
            "Fetching subcategories for '%s' (id=%s)...",
            top["name"], top["id"],
        )

        try:
            subcats = _fetch_subcategories(session, top["id"], top["name"])
        except FetchError as exc:
            logger.error("Could not fetch subcategories for '%s': %s", top["name"], exc)
            failed.append(top)
            continue
        finally:
            time.sleep(config.REQUEST_DELAY)

        if top.get("subcategories"):
            wanted = re.compile(top["subcategories"])
            subcats = [sc for sc in subcats if wanted.search(sc["name"].lower())]
            if not subcats:
                logger.error(
                    "No sub-category of '%s' matches '%s'; check the labels with --list-categories.",
                    top["name"], top["subcategories"],
                )
                failed.append(top)
                continue

        if subcats:
            for sc in subcats:
                if sc["id"] not in seen_ids:
                    all_categories.append(sc)
                    seen_ids.add(sc["id"])
        else:
            # Fall back: scrape the top-level directly (no sub-filter)
            entry = {
                "id": top["id"],
                "name": top["name"],
                "parent_id": None,
                "parent_name": None,
                "product_count": None,
            }
            if top["id"] not in seen_ids:
                all_categories.append(entry)
                seen_ids.add(top["id"])

    logger.info("Total scrapable categories: %d", len(all_categories))
    return all_categories, failed
