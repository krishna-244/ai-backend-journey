# ==============================================================================
# 📅 AI Backend W1, Day 2 — Hour 1 Practice: Loops & Functions
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python ai-backend\week-01\day-02\01_loops_and_functions.py
# 3. Uncomment each `# VERIFY:` block as you finish its drill.
# ==============================================================================

print("--- Starting Day 2 / Hour 1 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: `for` Loop Cleaning Pipeline (Fixing Day 1's Comma-Space Problem!)
# ------------------------------------------------------------------------------
# Remember Day 1 when `"rag,  whatsapp-bot, crm ".split(",")` left ugly spaces?
# Task:
# Loop through `raw_services.split(",")` using a `for` loop.
# For each item:
#   - `.strip().lower()` it
#   - ONLY if it is non-empty, `.append()` it to `cleaned_services`!
#
raw_services = "  RAG ,  whatsapp-bot,  , CRM  ,  lead-scoring "
cleaned_services = []

   

# YOUR CODE HERE:

for tags in raw_services.split(","):
    cleaned = tags.strip().lower()
    if cleaned:
        cleaned_services.append(cleaned)

print(cleaned_services)
# VERIFY Drill 1:
assert cleaned_services == ["rag", "whatsapp-bot", "crm", "lead-scoring"]


# ------------------------------------------------------------------------------
# DRILL 2: `enumerate()` — Numbered Conversation Log
# ------------------------------------------------------------------------------
# Given a list of messages:
chat_log = ["Hi, need a quote.", "Sure! What is your budget?", "Around $2,500."]
#
# Task:
# Loop using `enumerate(chat_log, start=1)` to build `numbered_lines` list where
# each string looks like: `"1. Hi, need a quote."`, `"2. Sure! What is your budget?"`, etc.
#
numbered_lines = []

# YOUR CODE HERE:
for number , msg in enumerate (chat_log, start=1):
    numbered_lines.append(f"{number}. {msg}")
print(numbered_lines)

# VERIFY Drill 2:
assert numbered_lines == [
    "1. Hi, need a quote.",
    "2. Sure! What is your budget?",
    "3. Around $2,500.",
]


# ------------------------------------------------------------------------------
# DRILL 3: Looping Over a Dictionary with `.items()`
# ------------------------------------------------------------------------------
# Given token usage per client company:
client_tokens = {
    "Acme Dental": 450_000,
    "Kerr Realty": 2_200_000,
    "Oakley Co": 80_000,
    "Nova Health": 1_500_000,
}
#
# Task:
# Loop with `for company, tokens in client_tokens.items():`
# Add every `company` using >= 1_000_000 tokens into `heavy_users` list,
# AND accumulate the sum of ALL tokens into `total_platform_tokens`.
#
heavy_users = []
total_platform_tokens = 0

# YOUR CODE HERE:
for company, tokens in client_tokens.items():
    if tokens >= 1_000_000 :
        heavy_users.append(company)
    total_platform_tokens += tokens

print(heavy_users)
print(total_platform_tokens)

# VERIFY Drill 3:
assert heavy_users == ["Kerr Realty", "Nova Health"]
assert total_platform_tokens == 4_230_000


# ------------------------------------------------------------------------------
# DRILL 4: First Function (`def`), Default Parameter & `return` (NOT `print`!)
# ------------------------------------------------------------------------------
# Task:
# Write a function named `estimate_api_cost(tokens, price_per_1m=0.15)` that:
# 1. If `tokens <= 0`: returns `0.0` immediately (early return!).
# 2. Otherwise calculates `(tokens / 1_000_000) * price_per_1m`
#    and returns it rounded to 4 decimal places (`round(..., 4)`).
#
# YOUR CODE HERE:
def estimate_api_cost(tokens, price_per_1m=0.15):
    if tokens<= 0:
        return 0.0
    else:
        price_calculated = (tokens/1_000_000)*price_per_1m
        return round(price_calculated, 4)
print(estimate_api_cost(-50))
print(estimate_api_cost(500_000))
print(estimate_api_cost(2_000_000, 3.00))
# VERIFY Drill 4:
assert estimate_api_cost(-50) == 0.0
assert estimate_api_cost(500_000) == 0.075
assert estimate_api_cost(2_000_000, 3.00) == 6.0


# ------------------------------------------------------------------------------
# DRILL 5: Reusable Function Returning a Structured Dict
# ------------------------------------------------------------------------------
# Task:
# Write a function named `classify_lead(company, budget, is_urgent=False)` that:
# 1. Cleans `company`: if `not company.strip()`, use `"Unknown Lead"`,
#    else `company.strip().title()`.
# 2. Determines `tier`:
#    - `"HOT"` if `budget >= 3000` or (`budget >= 2000` and `is_urgent`)
#    - `"WARM"` if `1000 <= budget < 3000`
#    - `"COLD"` otherwise
# 3. Returns a dictionary: `{"company": cleaned_company, "budget": budget, "tier": tier}`
#
# YOUR CODE HERE:
def classify_lead(company, budget, is_urgent=False):
    if not company.strip():
      clean_company =   "Unknown Lead"
    else:
        clean_company = company.strip().title()
    if budget >= 3000 or (budget >= 2000 and is_urgent):
        tier = "HOT"
    elif 1000 <= budget < 3000:
        tier = "WARM"
    else :
        tier = "COLD"
    dictionary = {"company": clean_company, "budget": budget, "tier": tier}
    return dictionary

print(classify_lead("  acme dental ", 2200, is_urgent=True))
print(classify_lead("   ", 500))
# VERIFY Drill 5:
assert classify_lead("  acme dental ", 2200, is_urgent=True) == {
    "company": "Acme Dental",
    "budget": 2200,
    "tier": "HOT",
}
assert classify_lead("   ", 500) == {
    "company": "Unknown Lead",
    "budget": 500,
    "tier": "COLD",
}


# ------------------------------------------------------------------------------
# DRILL 6: `while` Loop + `break` (Simulating API Retry Counter)
# ------------------------------------------------------------------------------
# Suppose an API fails on attempt 1 and attempt 2, then succeeds on attempt 3.
# Given:
server_responses = ["503_ERROR", "429_RATE_LIMIT", "200_OK", "200_OK"]
#
# Task:
# Write a `while` loop starting at `attempt = 0` that loops while `attempt < len(server_responses)`:
#   - Check `status = server_responses[attempt]`
#   - Increase `attempt += 1`
#   - If `status == "200_OK"`: set `final_status = "SUCCESS"` and `break` out!
#   - If the loop finishes all responses without `"200_OK"`, `final_status` should be `"FAILED"`
#     (initialize `final_status = "FAILED"` before the loop!).
#
final_status = "FAILED"
attempt = 0

# YOUR CODE HERE:
while attempt < len(server_responses):
    status = server_responses[attempt]
    attempt += 1
    if status == "200_OK" :
        final_status = "SUCCESS"
        break

print(final_status)
print(attempt) 

# VERIFY Drill 6:
assert final_status == "SUCCESS"
assert attempt == 3


print("--- Day 2 / Hour 1 script finished! ---")
