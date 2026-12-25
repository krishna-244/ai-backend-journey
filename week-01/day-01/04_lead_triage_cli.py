# ==============================================================================
# 🛠️ DAY 1 CAPSTONE BUILD (ZERO AI HELP!): AI Agency Lead Triage & Prompt Builder
# ==============================================================================
# RULES FOR THIS BUILD:
#   ❌ Do NOT copy-paste code from ChatGPT/AI.
#   ❌ Do NOT ask AI to write the file for you.
#   ✅ Use ONLY your own brain + today's `README.md` reference + terminal errors!
#   ✅ Write everything from scratch below this header, run it, break it, debug it.
#
# ------------------------------------------------------------------------------
# BUSINESS SCENARIO:
# You run an AI Automation Agency. Potential clients fill out your intake form,
# and their raw submissions arrive messy (extra spaces, weird casing, missing
# budget, comma-separated services). Build a clean Python CLI script that:
#
# REQUIREMENTS (implement every single step cleanly using Day 1 concepts only):
#
# 1. COLLECT & NORMALIZE INPUTS (via `input()` OR test both `input()` & edge-case vars):
#    - `company_name` (strip outer spaces, convert to Title Case)
#    - `contact_email` (strip outer spaces, lowercase)
#    - `raw_budget` (string like `"2500"` or `""`; strip spaces)
#    - `raw_services` (comma-separated string, e.g. `"rag, whatsapp-bot, crm"`)
#    - `urgency` (`"yes"` or `"no"`, stripped + lowercased)
#    - `problem_note` (client's raw description of what they need automated)
company_name = input("Enter Your  Company Name : ").strip().title()
contact_email = input("Enter Your  Email : ").strip().lower()
raw_budget = input("Enter Your  Budget : ").replace("$", "").replace(",", "").strip()
raw_services = input("Required Services : ").strip()
urgency = input("Is this urgent? (yes/no):").strip().lower()
problem_note = input("What kind of automation you want :").strip()

#
# 2. VALIDATE INPUTS (Use Python Truthiness, `in`, `not in`, `if/elif/else`):
#    - Create a list `warnings = []`.
#    - If `company_name` is empty (`not company_name`), append a warning and set
#      `company_name = "Unknown Lead"`.
#    - If `"@"` is not in `contact_email` or `"."` is not in `contact_email`,
#      append `"Invalid or missing email address"` to `warnings`.
#    - Handle `raw_budget`: if `raw_budget` is empty -> `budget = 0` and append a
#      warning `"No budget provided"`. Otherwise convert `raw_budget` (strip `$` and
#      `,` first!) to `int` (or `float`).
#    - If `not problem_note.strip()`, append `"Missing problem description"`.
warnings = []
if not company_name:
    warnings.append("Company name was missing; defaulted to Unknown Lead")
    company_name = "Unknown Lead"

if "@" not in contact_email or "." not in contact_email:
    warnings.append("Invalid or missing email address")

if not raw_budget:  
    budget = 0
    warnings.append("No budget provided")
else:
    budget = int(raw_budget.replace("$", "").replace(",", "").strip())

if not problem_note:
    warnings.append("Missing problem description")


else:
    print(warnings)

print(warnings)#
# 3. PARSE SERVICES & CLASSIFY LEAD TIER:
#    - If `raw_services` is non-empty, split by `","` into `services_list`.
#      Otherwise set `services_list = []`.
#    - Track `service_count = len(services_list)`.
#    - Check high-value keywords in `raw_services.lower()`:
#      `wants_rag = "rag" in raw_services.lower()`
#      `wants_bot = "bot" in raw_services.lower() or "chatbot" in raw_services.lower()`
#    - Classify `lead_tier` using chained comparisons + `if/elif/else`:
#        - If `budget >= 3000` or (`budget >= 2000` and `urgency == "yes"`): -> `"HOT_ENTERPRISE"`
#        - Elif `1000 <= budget < 3000`: -> `"WARM_GROWTH"`
#        - Elif `1 <= budget < 1000`: -> `"STARTER_NURTURE"`
#        - Else: -> `"UNQUALIFIED"`
if not raw_services == "" :
    services_list = raw_services.split(",")
else:
    services_list = []

service_count = len(services_list)
wants_rag = "rag" in raw_services.lower()
wants_bot = "bot" in raw_services.lower() or "chatbot" in raw_services.lower()
if budget >= 3000 or (budget >= 2000 and urgency == "yes"):
    lead_tier = "HOT_ENTERPRISE"
elif 1000 <= budget < 3000:
    lead_tier = "WARM_GROWTH"
elif 1 <= budget < 1000:
    lead_tier = "STARTER_NURTURE"
else:
    lead_tier = "UNQUALIFIED"
#
# 4. SELECT AI MODEL & ESTIMATE MONTHLY API COST:
#    - Route `recommended_model` and `cost_per_1m_tokens`:
#        - `"HOT_ENTERPRISE"` -> `"claude-3.7-sonnet"`, `3.00`
#        - `"WARM_GROWTH"`    -> `"gpt-4o-mini"`, `0.15`
#        - Otherwise          -> `"gemini-2.5-flash"`, `0.075`
#    - Assume `estimated_monthly_tokens = 2_500_000` if `service_count >= 2` else `1_000_000`.
#    - Calculate `estimated_api_cost = (estimated_monthly_tokens / 1_000_000) * cost_per_1m_tokens`.
#
if  lead_tier == "HOT_ENTERPRISE" :
    recommended_model = "claude-3.7-sonnet"
    cost_per_1m_tokens = 3.00
elif lead_tier == "WARM_GROWTH" :
    recommended_model = "gpt-4o-mini"
    cost_per_1m_tokens = 0.15
else:
    recommended_model= "gemini-2.5-flash"
    cost_per_1m_tokens = 0.075

if service_count >= 2 :
    estimated_monthly_tokens = 2500000
else:
    estimated_monthly_tokens = 1000000

estimated_api_cost = (estimated_monthly_tokens/1000000)*cost_per_1m_tokens

# 5. BUILD REAL AI PAYLOAD DICT & MULTI-LINE PROMPT (f-strings + `"""..."""`):
#    - Build a structured `lead_record` dictionary holding cleaned fields,
#      `services_list`, `lead_tier`, `warnings`, and `estimated_api_cost`.
#    - Build a `system_prompt` and `user_prompt` using triple-quoted f-strings.
#    - Build an `ai_request_payload` dict shaped exactly like real OpenAI/FastAPI JSON:
#      {
#          "model": recommended_model,
#          "temperature": 0.2 if lead_tier == "HOT_ENTERPRISE" else 0.5,
#          "messages": [
#              {"role": "system", "content": system_prompt},
#              {"role": "user", "content": user_prompt},
#          ]
#      }

lead_record = {
    "company_name": company_name,
    "contact_email": contact_email,
    "budget" : budget,
    "urgency": urgency,
    "problem_note" : problem_note,
    "services_list": services_list,
    "wants_rag": wants_rag,
    "wants_bot": wants_bot,
    "lead_tier": lead_tier,
    "warnings": warnings,
    "estimated_api_cost": round(estimated_api_cost, 4),
}
system_prompt = f"""You are a senior AI Automation Solutions Architect.
Your goal is to draft a concise, high-converting technical proposal for a {lead_tier} client.
Keep your tone professional, actionable, and tailored to their budget and timeline."""

user_prompt = f"""Please generate an automation proposal for the following lead:
- Company: {company_name} ({contact_email})
- Lead Tier: {lead_tier} (Urgent: {urgency})
- Budget: ${budget}
- Requested Services: {', '.join(services_list) if services_list else 'None specified'}
- RAG Required: {wants_rag} | Chatbot Required: {wants_bot}
- Problem Description: {problem_note}"""

ai_request_payload ={
    "model": recommended_model,
    "temperature": 0.2 if lead_tier == "HOT_ENTERPRISE" else 0.5,
    "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ],
}
# 6. PRINT EXECUTIVE TERMINAL SUMMARY REPORT:
#    - Use crisp f-string formatting (`:,` for tokens, `:.2f` or `:.4f` for USD).
#    - Print lead tier, company, email, number of services, warnings count,
#      selected model, estimated monthly API cost, and the generated user prompt!
#
# BONUS HARD MODE (after your `input()` CLI works cleanly):
#   Create a second test dict `messy_api_lead = {"company": "  oakley ", "tags": []}`
#   with missing `"budget"` and `"email"` keys, and extract every field safely
#   using `.get()` + `is None` guards WITHOUT crashing with KeyError!
# ==============================================================================
print(f"Lead Tier           : {lead_tier}")
print(f"Company             : {company_name}")
print(f"Email               : {contact_email}")
print(f"Services Requested  : {service_count}")
print(f"Warnings Count      : {len(warnings)}")
print(f"Selected AI Model   : {recommended_model}")
print(f"Est. Monthly Tokens : {estimated_monthly_tokens:,}")
print(f"Est. Monthly Cost   : ${estimated_api_cost:.4f}")
print("GENERATED USER PROMPT:")
print(user_prompt)

messy_api_lead = {"company": "  oakley ", "tags": []}
raw_company = messy_api_lead.get("company")
safe_company = "Unknown Lead" if raw_company is None or not raw_company.strip() else raw_company.strip().title()

raw_email = messy_api_lead.get("email")
safe_email = "no-email@provided.com" if raw_email is None or not raw_email.strip() else raw_email.strip().lower()

raw_messy_budget = messy_api_lead.get("budget")
safe_budget = 0 if raw_messy_budget is None else int(raw_messy_budget)

raw_tags = messy_api_lead.get("tags")
safe_tags = [] if raw_tags is None else raw_tags

print(f"Safe Company : {safe_company}")
print(f"Safe Email   : {safe_email}")
print(f"Safe Budget  : ${safe_budget:,}")
print(f"Safe Tags    : {safe_tags} (Count: {len(safe_tags)})")
# 👇 WRITE YOUR ENTIRE SOLUTION BELOW FROM SCRATCH 👇