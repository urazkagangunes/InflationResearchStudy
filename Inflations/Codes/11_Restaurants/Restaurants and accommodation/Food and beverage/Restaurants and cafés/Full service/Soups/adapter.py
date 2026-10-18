"""Soups (full-service restaurants) - CPI 1111130.

Soups on full-service restaurant and café menus: names containing "çorba" or
"soup", or items listed in a soup section ("Mercimek" under "Çorbalar").
Patterns run on folded text: lowercase, Turkish accents removed ("çorba" -> "corba").
"""
CODE = "1111130"
SETTING = "full_service"

NAME = [r"corba", r"\bsoups?\b"]
SECTION = [r"corba", r"\bsoups?\b"]
EXCLUDE = []
