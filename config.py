# config.py

BASE_URL = "https://asmbs.org/patients/find-a-provider/?member-type=all"
CSS_SELECTOR = "[class^='asmbs-element asmbs-element--heading card-title item-title'], [class^='card-text']"
REQUIRED_KEYS = [
    "Name",
    "Type",
    "SurgeriesPerformed",
    "Locations"
]
