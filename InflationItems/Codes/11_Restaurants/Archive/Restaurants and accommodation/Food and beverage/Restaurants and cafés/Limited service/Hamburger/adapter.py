"""Hamburger (limited-service restaurants) - CPI 1111237.

Burgers from limited-service businesses (burger shops, fast-food venues):
names containing "burger" or items in a burger section. Extra patties and
buns sold separately are excluded; a burger in a full-service restaurant is
not this category. Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111237"
SETTING = "limited_service"

NAME = [r"burger"]
SECTION = [r"burger"]
EXCLUDE = [r"burger (?:koftesi|ekmegi)"]
