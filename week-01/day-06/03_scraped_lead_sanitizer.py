# ==============================================================================
# 🛠️ DAY 6 CAPSTONE BUILD (ZERO AI HELP!): Scraped Lead Sanitizer & Deduplicator
# ==============================================================================
# Target Time: ~45 mins
# Rules: Build everything yourself using README.md + terminal errors!
#
# PLAIN-ENGLISH SPECIFICATION:
# Read `data/messy_scraped_leads.json` (7 messy records), clean every field,
# extract fallback emails from HTML notes, parse `"k"` budgets (e.g. `"2.5k"` -> 2500),
# remove duplicates & invalid records, and save clean results to `output/clean_leads.json`!
#
# STEP 1 — Setup Paths (`pathlib.Path`):
#   - `BASE_DIR = Path(__file__).parent`
#   - `INPUT_FILE = BASE_DIR / "data" / "messy_scraped_leads.json"`
#   - `OUTPUT_DIR = BASE_DIR / "output"` (`mkdir(exist_ok=True)`)
#   - `OUTPUT_FILE = OUTPUT_DIR / "clean_leads.json"`
#

# STEP 2 — Write Helper Functions (Reuse Your Hour 2 Patterns!):
#   1. `clean_html_text(raw: str | None) -> str`
#      - Returns `""` if `raw is None`. Strips HTML tags `<...>`, collapses whitespace, `.strip()`.
#   2. `normalize_phone(raw: str | None) -> str`
#      - Returns digits only using `re.sub(r"\D", "", raw)` (or `""` if `None`).

#   3. `extract_first_email(text: str) -> str | None`
#      - Finds first valid email with `re.findall`, lowercased, or `None`.

#   4. `parse_smart_budget(raw: str | int | None) -> int`
#      - Returns `0` if `raw is None`.
#      - Convert to string, `.lower()`, remove `"$"`, `"aed"`, `"usd"`, `","`, `.strip()`.
#      - If cleaned string ends with `"k"`: remove trailing `"k"`, convert to `float`,
#        multiply by `1000`, and return `int(...)` (handle `ValueError` -> `0`).
#      - Otherwise parse with `int(cleaned)` inside `try / except ValueError` (return `0` if invalid or negative).


#   5. `extract_city(record: dict) -> str`
#      - Safely handles missing `"address"` OR `"address": null` using `(record.get("address") or {}).get("city")`.
#      - Returns `"Unknown"` if missing/blank, else `.strip().title()`.
#


# STEP 3 — Sanitize, Validate & Deduplicate All 7 Records:
#   - Load `raw_records` from `INPUT_FILE` with `json.load(f)`.
#   - Track `seen_emails: set[str] = set()`, `clean_leads: list[dict] = []`,
#     `duplicates_skipped = 0`, `invalid_skipped = 0`.



#   - For each `raw` record:
#       - Clean `company = clean_html_text(raw.get("company")).title()` (default `"Unknown Lead"` if empty).
#       - Clean `note = clean_html_text(raw.get("note"))`.
#       - Clean `phone = normalize_phone(raw.get("phone"))`.

#       - Determine `email`:
#           - First clean `raw.get("email")`: if non-None, check `extract_first_email(raw["email"])`.
#           - If still `None`, try fallback `extract_first_email(note)`!
#       - If `email is None` AND `not phone`:
#           increment `invalid_skipped += 1` and `continue` (drop completely unusable record!).
#       - If `email is not None` and `email in seen_emails`:
#           increment `duplicates_skipped += 1` and `continue`!
#       - If `email is not None`: `seen_emails.add(email)`.
#       - Append clean dictionary:
#         {
#             "company": company,
#             "email": email,
#             "phone": phone,
#             "budget": parse_smart_budget(raw.get("budget")),
#             "city": extract_city(raw),
#             "note": note,
#         }

#
# STEP 4 — Save & Print Summary:
#   - Save `clean_leads` to `OUTPUT_FILE` (`indent=2`, UTF-8).
#   - Print raw count, clean count, duplicates skipped, invalid skipped, and total budget!
# ==============================================================================

import json
import re
from pathlib import Path

# 👇 WRITE YOUR SOLUTION BELOW FROM SCRATCH 👇
BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "messy_scraped_leads.json"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok = True)
OUTPUT_FILE = OUTPUT_DIR/ "clean_leads.json"

def clean_html_text(raw: str | None) -> str:
    if raw is None:
        return ""
    
    text = re.sub(r"<[^>]+>"," ", raw)
    text = re.sub(r"\s+", " ",text)

    return text.strip()

def normalize_phone(raw: str | None) -> str:
    
    return "" if  raw is None else re.sub(r"\D", "", raw)

EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
def extract_first_email(text: str) -> str | None:
    matches = re.findall(EMAIL_PATTERN, text)
    if matches:
        return matches[0].lower()
    return None

def parse_smart_budget(raw: str | int | None) -> int:
    if raw is None: 
        return 0
    cleaned = str(raw).lower().replace("$","").replace("aed", "").replace("usd", "").replace(",", "").strip()
    if cleaned.endswith("k") :
        try:
            value = int(float(cleaned[:-1].strip())*1000)
            return value if value >= 0 else 0
        except ValueError:
            return 0

    try:
        value = int(cleaned)
        return value if value >= 0 else 0
    except ValueError:
        return 0

def extract_city(record: dict) -> str:
    city = (record.get("address")or {}).get("city")
    if city is None:
        return "Unknown"
    return str(city).strip().title()

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    raw_record = json.load(f)

seen_emails: set[str] = set()
clean_leads: list[dict] = []
duplicates_skipped = 0
invalid_skipped = 0

for raw in raw_record:
    company = clean_html_text(raw.get("company")).title() or "Unknown Lead"
    note = clean_html_text(raw.get("note"))
    phone = normalize_phone(raw.get("phone"))
    raw_email = raw.get("email")
    email = extract_first_email(str(raw_email)) if raw_email is not None else None
    if email is None:
      email = extract_first_email(note)

    
    if email is None and not phone:
      invalid_skipped += 1
      continue

    
    if email is not None and email in seen_emails:
      duplicates_skipped += 1
      continue

    if email is not None:
      seen_emails.add(email)

    clean_leads.append({
        "company": company,
        "email": email,
        "phone": phone,
        "city": extract_city(raw),
        "budget": parse_smart_budget(raw.get("budget")),
        "note": note,
    })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(clean_leads, f, indent=2, ensure_ascii=False)

# VERIFY (Uncomment when your script above is complete!):

assert OUTPUT_FILE.exists() is True
with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
    saved = json.load(f)
assert len(saved) == 5
assert duplicates_skipped == 1
assert invalid_skipped == 1
assert sum(item["budget"] for item in saved) == 11800
assert saved[0]["company"] == "Dubai Hills Estates"
assert saved[0]["note"] == "Need RAG bot ASAP!"
assert saved[0]["phone"] == "971501234567"
assert saved[1]["email"] == "sales@marina.ae"
assert saved[1]["budget"] == 2500
assert saved[2]["city"] == "Unknown"
assert saved[4]["budget"] == 4000
print("All assertions passed")