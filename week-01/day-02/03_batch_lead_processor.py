# ==============================================================================
# 🛠️ DAY 2 CAPSTONE BUILD (ZERO AI HELP!): Batch AI Lead Processor
# ==============================================================================
# Target Time: ~45 mins
# Rules: Write EVERY function and loop yourself using only README.md + errors!
#
# PLAIN-ENGLISH SPECIFICATION:
# You received a batch of 6 messy lead dictionaries from a web webhook.
# Write reusable functions to clean, validate, classify, and summarize all 6
# without crashing on ANY messy input!
#
# INPUT DATA (DO NOT MODIFY THIS LIST):
RAW_LEADS = [
    {"company": "  acme dental ", "email": "CEO@Acme.com ", "budget": "$3,500", "services": "rag,  chatbot", "urgent": True},
    {"company": "kerr realty", "email": "hello@kerr.io", "budget": "2200", "services": " whatsapp-bot , crm ", "urgent": True},
    {"company": "   ", "email": "bad-email", "budget": "TBD", "services": "  , ", "urgent": False},
    {"company": "nova health", "email": "ops@nova.org", "budget": None, "services": "rag, fastapi, agents"},
    {"email": "anon@ghost.co", "budget": "800", "services": "chatbot"},
    {"company": "oakley studio", "email": "team@oakley.co", "budget": "1,500", "services": "rag"},
]
#
# STEP 1 — Helper Function `clean_services(raw_services)`:
#   - Takes `raw_services` (might be a string OR `None`).
#   - If `raw_services is None` or `not raw_services.strip()`: return `[]`.
    #   - Otherwise return a list comprehension of stripped, lowercased, non-empty tags
    #     split on `","`.
#
def clean_services(raw_services):
    if raw_services is None or not raw_services.strip() :
        return []
    return [tag.strip().lower() for tag in raw_services.split(",") if tag.strip()]
# STEP 2 — Helper Function `parse_budget(raw_budget)`:
#   - Takes `raw_budget` (could be `int`, `str` like `"$3,500"` or `"TBD"`, or `None`).
#   - If `raw_budget is None`: return `0`.
#   - If `isinstance(raw_budget, int)`: return `raw_budget` if `raw_budget > 0` else `0`.
#   - Otherwise convert to string, remove `"$"` and `","`, `.strip()`, and use
#     `try / except ValueError` to return `int(cleaned)` (or `0` if invalid/empty).
#
def parse_budget(raw_budget):
    if raw_budget is None :
        return 0
    if isinstance(raw_budget, int):
        return raw_budget if raw_budget > 0 else 0
    cleaned = str(raw_budget).replace("$","").replace(",","").strip()
    try:
        amount = int(cleaned)
        return amount if amount>0 else 0
    except ValueError:
        return 0

# STEP 3 — Main Function `process_lead(raw_lead)`:
#   - Safely read `"company"`, `"email"`, `"budget"`, `"services"`, `"urgent"` with `.get()`.
#   - Clean `company`: if `None` or blank after `.strip()`, set `"Unknown Lead"` (and add warning).
#   - Clean `email`: if `None` or `"@"` not in email or `"."` not in email, add warning `"Invalid email"`.
#   - Parse `budget = parse_budget(...)` and `services = clean_services(...)`.
#   - Classify `tier`:
#       - `"HOT"`  if `budget >= 3000` or (`budget >= 2000` and `is_urgent`)
#       - `"WARM"` if `1000 <= budget < 3000`
#       - `"COLD"` if `1 <= budget < 1000`
#       - `"UNQUALIFIED"` if `budget == 0`
#   - Return a clean dictionary:
#       {"company": ..., "email": ..., "budget": ..., "services": ..., "tier": ..., "warnings": ...}
#

def process_lead(raw_lead):
    warnings = []
    raw_company = raw_lead.get("company")
    raw_email = raw_lead.get("email")
    raw_budget = raw_lead.get("budget")
    raw_services = raw_lead.get("services")
    is_urgent = raw_lead.get("urgent", False)
    if raw_company is None or not str(raw_company).strip():
        company = "Unknown Lead"
        warnings.append("Company name was missing; defaulted to Unknown Lead")
    else:
        company = str(raw_company).strip().title()
    email = str(raw_email).strip().lower() if raw_email is not None else ""
    if not email or "@" not in email or "." not in email :
        warnings.append("Invalid or missing email address")
    budget = parse_budget(raw_budget)
    services = clean_services(raw_services)
    if budget >= 3000 or (budget >= 2000 and is_urgent):
        lead_tier = "HOT"
    elif 1000 <= budget < 3000 :
        lead_tier = "WARM"
    elif 1 <= budget < 1000 :
        lead_tier = "COLD"
    else :
        lead_tier = "UNQUALIFIED"

    return{
        "company" : company,
        "email" : email,
        "budget" : budget,
        "services" : services,
        "tier" : lead_tier,
        "warnings" : warnings
    }


# STEP 4 — Process the Entire Batch Using a `for` Loop:
#   - Create `processed_leads = []`.
#   - Loop through `RAW_LEADS`, call `process_lead(lead)` on each, and append result.
#
processed_leads = []
for leads in RAW_LEADS:
    cleaned_lead = process_lead(leads)
    processed_leads.append(cleaned_lead)
# STEP 5 — Reporting with Comprehensions & Loops:
#   - Use a list comprehension to get `hot_companies` (company names where `tier == "HOT"`).
#   - Use a list comprehension or loop to calculate `total_pipeline_budget` across all leads.
#   - Print a clean summary table showing each company, tier, budget (`$:,`), service count,
#     and warning count — then print `hot_companies` and `total_pipeline_budget`!
# ==============================================================================

# 👇 WRITE YOUR SOLUTION BELOW 👇
hot_companies = [lead["company"] for lead in processed_leads if lead["tier"] == "HOT"]
total_pipeline_budget = sum([lead["budget"] for lead in processed_leads])

print(f"{'Company':<22} | {'Tier':<11} | {'Budget':>10} | {'Services':>8} | {'Warnings':>8}")
print("-" * 70)

for lead in processed_leads:
    print(
        f"{lead['company']:<22} | "
        f"{lead['tier']:<11} | "
        f"${lead['budget']:>9,} | "
        f"{len(lead['services']):>8} | "
        f"{len(lead['warnings']):>8}"
    )

print("-" * 70)
print("Hot Companies:", hot_companies)
print(f"Total Pipeline Budget: ${total_pipeline_budget:,}")

# VERIFY (Uncomment when your code above is complete!):
assert clean_services(" RAG , , crm ") == ["rag", "crm"]
assert clean_services(None) == []
assert parse_budget("$3,500") == 3500
assert parse_budget("TBD") == 0
assert parse_budget(None) == 0
assert len(processed_leads) == 6
assert hot_companies == ["Acme Dental", "Kerr Realty"]
assert total_pipeline_budget == 8000
