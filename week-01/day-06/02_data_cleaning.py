# ==============================================================================
# 📅 AI Backend W1, Day 6 — Hour 2 Practice: Regex Cleaning, `set()` & Null Traps
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins — built-in `re` module, zero extra installs!):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python 02_data_cleaning.py
# 3. Uncomment each `# VERIFY:` block as you solve its drill and SAVE first!
# ==============================================================================

import re

print("--- Starting Day 6 / Hour 2 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Strip HTML Tags & Collapse Messy Whitespace (`re.sub`)
# ------------------------------------------------------------------------------
# Task:
# Write `clean_html_text(raw: str) -> str`:
# 1. Replace HTML tags (`r"<[^>]+>"`) with a single space `" "`.
# 2. Replace any sequence of whitespace (`r"\s+"`) with a single space `" "`.
# 3. Call `.strip()` and return the result.
#
# YOUR CODE HERE:

def clean_html_text(raw: str) -> str:
    text = re.sub(r"<[^>]+>", " ", raw)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

    
# VERIFY Drill 1:
assert clean_html_text("<p>Need  <b>RAG</b><br>bot\n  ASAP!</p>") == "Need RAG bot ASAP!"
assert clean_html_text("   hello\t\tworld  ") == "hello world"

print(clean_html_text("<p>Need  <b>RAG</b><br>bot\n  ASAP!</p>"))
print(clean_html_text("   hello\t\tworld  "))

# ------------------------------------------------------------------------------
# DRILL 2: Normalize Messy Phone Numbers (`re.sub(r"\D", "", ...)`)
# ------------------------------------------------------------------------------
# Task:
# Write `normalize_phone(raw_phone: str | None) -> str`:
# - If `raw_phone is None`: return `""`.
# - Keep ONLY digits using `re.sub(r"\D", "", raw_phone)`.
# - Return that digits-only string (or `""` if none).
#
# YOUR CODE HERE:
def normalize_phone(raw_phone: str | None) -> str:
    if raw_phone is None:
        return ""
    text = re.sub(r"\D", "", raw_phone)
    return  "" if text is None  else text

# VERIFY Drill 2:
assert normalize_phone("+971 (50) 123-4567") == "971501234567"
assert normalize_phone("050-987-6543") == "0509876543"
assert normalize_phone("invalid") == ""
assert normalize_phone(None) == ""

print(normalize_phone("+971 (50) 123-4567"))
print(normalize_phone("050-987-6543"))

# ------------------------------------------------------------------------------
# DRILL 3: Extract Email From Messy Free Text (`re.findall`)
# ------------------------------------------------------------------------------
EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
# Task:
# Write `extract_first_email(text: str) -> str | None`:
# - Use `matches = re.findall(EMAIL_PATTERN, text)`.
# - If `matches` is non-empty, return `matches[0].lower()`.
# - Otherwise return `None`.
#
# YOUR CODE HERE:
def extract_first_email(text:str) -> str |None :
    matches = re.findall(EMAIL_PATTERN, text)
    if matches:
        return matches[0].lower()
    return None

# VERIFY Drill 3:
assert extract_first_email("Reach me at Sales@Marina.AE tomorrow!") == "sales@marina.ae"
assert extract_first_email("No email here, call me.") is None

print(extract_first_email("Reach me at Sales@Marina.AE tomorrow!"))

# ------------------------------------------------------------------------------
# DRILL 4: Deduplicate Records Case-Insensitively Using `set()`
# ------------------------------------------------------------------------------
raw_emails = ["Ahmed@Hills.ae", "ops@palm.ae", "ahmed@hills.ae", "OPS@PALM.AE", "team@creek.ae"]
# Task:
# Write `deduplicate_emails(emails: list[str]) -> list[str]`:
# - Create `seen: set[str] = set()` and `unique: list[str] = []`.
# - Loop through `emails`, normalize each with `.strip().lower()`.
# - If NOT already in `seen`: add to `seen` AND append to `unique`.
# - Return `unique` (preserving original order!).
#
# YOUR CODE HERE:
def deduplicate_emails(emails: list[str]) -> list[str]:
    seen: set[str] = set() 
    unique: list[str] = []
    for email in emails :
        normalize = email.strip().lower()
        if normalize not in seen:
            seen.add(normalize)
            unique.append(normalize)

    return unique


# VERIFY Drill 4:
assert deduplicate_emails(raw_emails) == ["ahmed@hills.ae", "ops@palm.ae", "team@creek.ae"]
print(deduplicate_emails(raw_emails))

# ------------------------------------------------------------------------------
# DRILL 5: Surviving Explicit JSON `null` (`None`) Inside Nested Dicts
# ------------------------------------------------------------------------------
# Look closely: `{"address": None}.get("address", {}).get("city")` CRASHES!
# Why? Because key `"address"` EXISTS with value `None`, so `.get()` returns `None`
# instead of `{}`, and `None.get("city")` raises AttributeError!
#
# Task:
# Write `extract_city(record: dict) -> str`:
# 1. Read `city = (record.get("address") or {}).get("city")`.
# 2. If `city is None` or `not str(city).strip()`: return `"Unknown"`.
# 3. Otherwise return `str(city).strip().title()`.
#
# YOUR CODE HERE:
def extract_city(record: dict) -> str :
    city = (record.get("address")or {}).get("city")
    if city is None or not str(city).strip() :
        return "Unknown"

    return str(city).strip().title()

# VERIFY Drill 5:
assert extract_city({"address": {"city": "  abu dhabi "}}) == "Abu Dhabi"
assert extract_city({"address": None}) == "Unknown"
assert extract_city({"address": {}}) == "Unknown"
assert extract_city({}) == "Unknown"
print(extract_city({"address": {"city": "  abu dhabi "}}))
print(extract_city({"address": None}))
print(extract_city({"address": {}}))

print("--- Day 6 / Hour 2 script finished! ---")
