# ==============================================================================
# 📅 AI Backend W1, Day 1 — Hour 1 Practice: Variables, Math, Strings & f-Strings
# ==============================================================================
# INSTRUCTIONS:
# 1. Read each drill carefully and write ALL the code yourself (no AI autocomplete!).
# 2. Run this file often in your terminal:
#       python 01_variables_and_fstrings.py
# 3. After solving each drill, uncomment its `# VERIFY:` assert lines and re-run.
#    If an assert fails with AssertionError, read the bug and fix your logic!
# ==============================================================================

print("--- Starting Hour 1 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: JS -> Python Translation (Variables, snake_case, None, Booleans)
# ------------------------------------------------------------------------------
# Translate these JavaScript variables into clean Pythonic variables:
#   const agentName = "Inbound Qualifier";
#   let maxRetries = 3;
#   let temperature = 0.25;
#   let isProduction = false;
#   let fallbackModel = null;
#
# YOUR CODE HERE:
agent_name = "Inbound Qualifier"
max_retries = 3
temperature = 0.25
is_production = False
fallback_model = None


# VERIFY Drill 1 (uncomment below when done):
assert agent_name == "Inbound Qualifier"
assert max_retries == 3 and isinstance(max_retries, int)
assert temperature == 0.25 and isinstance(temperature, float)
assert is_production is False
assert fallback_model is None


# ------------------------------------------------------------------------------
# DRILL 2: Memory Labels vs Boxes (`id()` & `type()`)
# ------------------------------------------------------------------------------
# 1. Create `original_limit = 5000` and `copied_limit = original_limit`.
# 2. Check and store `same_memory_initially = (id(original_limit) == id(copied_limit))`.
# 3. Reassign `original_limit = 9999`.
# 4. Print `original_limit`, `copied_limit`, and whether their `id()`s are still equal!
#
# YOUR CODE HERE:
original_limit = 5000
copied_limit = original_limit
same_memory_initially = (id(original_limit)==id(copied_limit))
original_limit= 9999
print(original_limit)
print(copied_limit)
print(same_memory_initially)

# VERIFY Drill 2:
assert same_memory_initially is True
assert original_limit == 9999 and copied_limit == 5000
assert id(original_limit) != id(copied_limit)


# ------------------------------------------------------------------------------
# DRILL 3: Strict Typing & Explicit Casting (API Billing Math)
# ------------------------------------------------------------------------------
# Raw API headers / env vars arrive as strings!
# Given:
raw_input_tokens = "125000"
raw_output_tokens = "42500"
input_price_per_million = "0.15"    # $0.15 per 1M input tokens
output_price_per_million = "0.60"   # $0.60 per 1M output tokens
#
# Tasks:
# 1. Cast token counts to `int` (`input_tokens`, `output_tokens`) and prices to `float`.
# 2. Compute `total_tokens` (int).
# 3. Compute `total_cost` (float) accurately using formula:
#       (input_tokens / 1_000_000) * input_price + (output_tokens / 1_000_000) * output_price
# 4. Create `rounded_cost` rounded to 4 decimal places using `round(..., 4)`.
#
# YOUR CODE HERE:
input_tokens = int ("125000")
output_tokens = int("42500")
input_price = float("0.15")
output_price = float("0.60")
total_tokens = int (input_tokens + output_tokens)
total_cost =( input_tokens/1000000)*input_price + (output_tokens/1000000)* output_price
rounded_cost = round (total_cost, 4)
print (rounded_cost)
# VERIFY Drill 3:
assert total_tokens == 167500
assert isinstance(total_tokens, int)
assert rounded_cost == 0.0442


# ------------------------------------------------------------------------------
# DRILL 4: Floor Division (`//`), Modulo (`%`) & Exponents (`**`)
# ------------------------------------------------------------------------------
# You have 73 business leads to send to an AI enrichment API.
# Each API request can handle at most 10 leads (`batch_size = 10`).
# Tasks:
# 1. Using `//`, calculate `full_batches` (how many full batches of 10).
# 2. Using `%`, calculate `leftover_leads` (how many leads remain in the partial batch).
# 3. Calculate `exponential_backoff_sec` for retry #4 using `2 ** 4`.
# 4. Check what `-10 // 3` evaluates to and print it so you remember Python floors down!
#
# YOUR CODE HERE:
total_leads = 73
batch_size = 10
full_batches = total_leads // batch_size 
leftover_leads = total_leads % batch_size
exponential_backoff_sec = 2**4
floor_down = -10// 3  #-4 coz python floors down 
print(floor_down)


# VERIFY Drill 4:
assert full_batches == 7
assert leftover_leads == 3
assert exponential_backoff_sec == 16


# ------------------------------------------------------------------------------
# DRILL 5: Booleans Are Integers Under the Hood
# ------------------------------------------------------------------------------
# Given 3 quality check flags:
has_email = True
has_budget = True
has_website = False
#
# Task:
# Add them directly (`passed_checks = has_email + has_budget + has_website`)
# and store `is_bool_an_int = isinstance(has_email, int)`. Print both.
#
# YOUR CODE HERE:
passed_checks = has_email + has_budget + has_website 
is_bool_an_int = isinstance(has_email, int)
print (passed_checks)
print (is_bool_an_int)
# VERIFY Drill 5:
assert passed_checks == 2
assert is_bool_an_int is True


# ------------------------------------------------------------------------------
# DRILL 6: String Cleaning Pipeline (Immutability!)
# ------------------------------------------------------------------------------
# Given messy user input from a web form:
raw_company = "   aCmE   ai  solutions   "
raw_email = "  FOUNDER@AcmeAI.IO \n"
raw_budget_str = " $2,500 / month "
#
# Tasks (remember: string methods return NEW strings — don't lose the result!):
# 1. Clean `raw_email` into `clean_email` -> "founder@acmeai.io"
# 2. Clean `raw_company` into `clean_company`: strip outer spaces, replace triple spaces
#    "   " with single " " and double spaces "  " with " ", then `.title()` -> "Acme Ai Solutions"
# 3. Clean `raw_budget_str` into integer `monthly_budget` -> 2500
#    (Hint: chain `.replace(...)` to strip `$`, `,`, `/ month`, then `.strip()` and `int(...)`)
#
# YOUR CODE HERE:
clean_email = str(raw_email.strip().lower())
clean_company = str(raw_company.strip().replace("  ", " ").replace("   ", " ").title())
monthly_budget = int (raw_budget_str.strip().replace("$","").replace(",","").replace(" / month",""))
print(monthly_budget)
print(clean_email)

# VERIFY Drill 6:
# assert clean_email == "founder@acmeai.io"
# assert clean_company == "Acme Ai Solutions"
# assert monthly_budget == 2500 and isinstance(monthly_budget, int)


# ------------------------------------------------------------------------------
# DRILL 7: `.split()` and `"sep".join()` (Notice Python's Reversed Order!)
# ------------------------------------------------------------------------------
# Given a comma-separated string of AI service tags:
raw_tags = "rag,chatbot,lead-scoring,fastapi"
#
# Tasks:
# 1. Split `raw_tags` by `","` into a list named `tag_list`.
# 2. Join `tag_list` into a single string `pretty_tags` separated by `" | "`
#    (Expected: "rag | chatbot | lead-scoring | fastapi").
# 3. Check if `"chatbot"` exists inside `raw_tags` -> store boolean in `wants_chatbot`.
#
# YOUR CODE HERE:
tag_list = raw_tags.split(",")
pretty_tags = " | ".join(tag_list)
wants_chatbot = "chatbot" in raw_tags

# VERIFY Drill 7:
assert tag_list == ["rag", "chatbot", "lead-scoring", "fastapi"]
assert pretty_tags == "rag | chatbot | lead-scoring | fastapi"
assert wants_chatbot is True


# ------------------------------------------------------------------------------
# DRILL 8: f-String Formatting Mastery (Numbers, Percentages, Alignment)
# ------------------------------------------------------------------------------
model_name = "gemini-2.5-flash"
monthly_requests = 1250000
monthly_spend = 18.74632
success_rate = 0.9845
#
# Tasks: Create these EXACT formatted strings using f-strings:
# 1. `billing_summary`: "Model: gemini-2.5-flash | Requests: 1,250,000 | Spend: $18.75"
#    (Use `:,` for requests and `:.2f` for spend!)
# 2. `health_line`: "Success Rate: 98.5%" (use `:.1%`)
# 3. `aligned_row`: Left-align `model_name` in width 20, `" | "`, right-align `$18.75`
#    in width 8 (e.g. `f"{model_name:<20} | ${monthly_spend:>7.2f}"` — make sure exact!).
#
# YOUR CODE HERE:
billing_summary = (f"Model: {model_name} | Requests: {monthly_requests:,} | Spend: ${monthly_spend:.2f}") 
health_line = (f"Success Rate: {success_rate:.1%}")
aligned_row = (f"{model_name:<20} | ${monthly_spend:>7.2f}")
print(aligned_row)

# VERIFY Drill 8:
assert billing_summary == "Model: gemini-2.5-flash | Requests: 1,250,000 | Spend: $18.75"
assert health_line == "Success Rate: 98.5%"
assert aligned_row == "gemini-2.5-flash     | $  18.75"


# ------------------------------------------------------------------------------
# DRILL 9: Debug f-Strings (`f"{var=}"`) & Multi-Line AI Prompt (`"""..."""`)
# ------------------------------------------------------------------------------
client_name = "Apex Dental"
niche = "Healthcare Clinics"
tone = "warm and concise"
#
# Tasks:
# 1. Create `debug_snapshot` using `f"{client_name=}, {niche=}"` and print it.
# 2. Build a 3-line `ai_system_prompt` using triple quotes `f"""..."""` that embeds
#    `client_name`, `niche`, and `tone`. Check `"Apex Dental" in ai_system_prompt`.
#
# YOUR CODE HERE:
debug_snapshot = (f"{client_name=}, {niche=}")
ai_system_prompt = (f"""You are a {niche} specialist. \n Your tone is {tone}.
\n And our client is {client_name}. """)
print(debug_snapshot)

# VERIFY Drill 9:
assert debug_snapshot == "client_name='Apex Dental', niche='Healthcare Clinics'"
assert "Apex Dental" in ai_system_prompt
assert "\n" in ai_system_prompt


# ------------------------------------------------------------------------------
# DRILL 10: Bug-Hunt — Fix 3 Broken JS-Style Snippets!
# ------------------------------------------------------------------------------
# Uncomment each block one by one, identify why Python rejects or misbehaves on it,
# and fix it so all assertions pass.

# --- Bug A ---
retries = "3"
max_attempts = int(retries) + 1
print (max_attempts)

# --- Bug B ---
raw_city = "  mumbai  "

clean_city = raw_city.strip().title()
print(clean_city)

# --- Bug C ---
isActive = True
score_text = f"Active: {isActive}"
print(score_text)

# VERIFY Drill 10:
assert max_attempts == 4
assert clean_city == "Mumbai"
assert score_text == "Active: True"


# ------------------------------------------------------------------------------
# DRILL 11: Interactive CLI Mini-Calculator (Uncomment when ready to test `input()`)
# ------------------------------------------------------------------------------
# Write a mini script here that:
# 1. Asks user via `input()` for:
#    - Model name (strip outer spaces)
#    - Number of prompts per day (cast to int)
#    - Average tokens per prompt (cast to int)
#    - Cost per 1,000,000 tokens in USD (cast to float)
# 2. Calculates daily tokens, monthly tokens (30 days), and monthly USD cost.
# 3. Prints a crisp formatted report using `:,` and `:.4f`!
#
# YOUR CODE HERE (keep commented until Drills 1-10 pass so tests don't pause):
model_name = input("enter model name:-")
Stripped_user = model_name.strip()
per_day_prompt = int(input("Number of prompt per day:-"))
avg_tokens = int(input("Avg tokens per prompt:-"))
cost_per_million = float(input("Enter cost per 1,000,000 tokens (USD):- "))

daily_tokens = per_day_prompt * avg_tokens
monthly_tokens = daily_tokens * 30
monthly_cost = (monthly_tokens  / 1000000 ) * cost_per_million
print (f" {daily_tokens= } used by user. and his monthly usage : {monthly_tokens:} tokens. his Bill is  ${cost_per_million:.4f} ")


print("--- Hour 1 script finished! ---")
