# ==============================================================================
# WEEK 1 PROJECT — Module 1: `cleaners.py` (Pure Data Cleaning Functions)
# ==============================================================================
# Target Time: ~40 mins
# Implement these 5 clean, type-hinted functions (no file I/O in this module!):
#
# 1. `clean_html_text(raw: str | None) -> str`
#    - Returns `""` if `raw is None`.
#    - Strips HTML tags (`r"<[^>]+>"` -> `" "`), collapses whitespace (`r"\s+"` -> `" "`), `.strip()`.
#

# 2. `normalize_phone(raw_phone: str | None) -> str`
#    - Returns `""` if `raw_phone is None`.
#    - Keeps digits only using `re.sub(r"\D", "", raw_phone)`.
#


# 3. `extract_first_email(text: str | None) -> str | None`
#    - Returns `None` if `text is None`.
#    - Uses `re.findall` with email regex; returns first match lowercased, or `None`.
#

    
# 4. `parse_smart_budget(raw: str | int | None) -> int`
#    - Returns `0` if `raw is None`.
#    - Converts to string, `.lower()`, removes `"$"`, `"aed"`, `"usd"`, `","`, `.strip()`.
#    - Handles trailing `"k"` (e.g. `"2.5k"` -> `2500`, `"5k"` -> `5000`).
#    - Uses `try / except ValueError` and returns `0` for invalid or negative values.
#

    
# 5. `clean_services(raw: str | None) -> list[str]`
#    - Returns `[]` if `raw is None` or blank after `.strip()`.
#    - Returns list comprehension of stripped, lowercased, non-empty tags split on `","`.
# ==============================================================================



# 👇 WRITE ALL 5 FUNCTIONS BELOW 👇
import re

def clean_html_text(raw: str | None) -> str:
    if raw is None:
        return ""
    text = re.sub(r"<[^>]+>", " ", raw)
    text = re.sub(r"\s+", " ",text)
    return text.strip()

def normalize_phone(raw_phone: str | None) -> str:
    if raw_phone is None:
        return ""
    return re.sub(r"\D", "", raw_phone)

EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
def extract_first_email(text: str | None) -> str | None:
    if text is None:
        return None
    
    matches = re.findall(EMAIL_PATTERN,text)
    if matches:
        return matches[0].lower()
    return None 

def parse_smart_budget(raw: str | int | None) -> int:
    if raw is None:
        return 0

    cleaned = str(raw).lower()
    for token in ("$", "aed", "usd", ","):
        cleaned = cleaned.replace(token, "")
    cleaned = cleaned.strip()

    if cleaned.endswith("k"):
        try:
            value = int(float(cleaned[:-1].strip())*1000)
            return value if value  >= 0 else 0
        except ValueError:
            return 0

    
    try:
        value = int(cleaned)
        return value if value >= 0 else 0
    except ValueError:
        return 0

def clean_services(raw: str | None) -> list[str]:
    if raw is None:
        return []
    return [i.strip().lower() for i in raw.split(",") if i.strip() ]

