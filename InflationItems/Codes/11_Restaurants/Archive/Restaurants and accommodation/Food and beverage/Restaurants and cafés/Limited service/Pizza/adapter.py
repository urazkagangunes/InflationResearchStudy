"""Pizza (limited-service restaurants) - CPI 1111231.

Pizza from limited-service businesses (pizzerias, fast-food venues): names
containing "pizza" or items in a pizza section ("Margarita" under
"PİZZALAR"). Pizza in a full-service restaurant is not this category.
Patterns run on folded text: lowercase, Turkish accents removed.
"""
CODE = "1111231"
SETTING = "limited_service"

NAME = [r"pizz"]
SECTION = [r"pizz"]
EXCLUDE = [r"hamur", r"pizza ekmeg"]
