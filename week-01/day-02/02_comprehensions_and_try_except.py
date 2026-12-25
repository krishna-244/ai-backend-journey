# ==============================================================================
# 📅 AI Backend W1, Day 2 — Hour 2 Practice: Comprehensions & `try/except`
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python ai-backend\week-01\day-02\02_comprehensions_and_try_except.py
# 3. Uncomment each `# VERIFY:` block as you finish its drill.
# ==============================================================================

print("--- Starting Day 2 / Hour 2 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: List Comprehension — Clean Comma-Separated Tags in 1 Line
# ------------------------------------------------------------------------------
raw_tags = "  RAG , whatsapp-bot , ,  FASTAPI,  agents "
#
# Task:
# Use ONE list comprehension to split `raw_tags` by `","`, strip + lowercase
# each tag, and skip empty strings (`if tag.strip()`). Store in `clean_tags`.
#
# YOUR CODE HERE:
clean_tags = [tag.strip().lower() for tag in raw_tags.split(",") if tag.strip()]
print(clean_tags)

# VERIFY Drill 1:
assert clean_tags == ["rag", "whatsapp-bot", "fastapi", "agents"]


# ------------------------------------------------------------------------------
# DRILL 2: List Comprehension — Extract User Prompts from Chat History
# ------------------------------------------------------------------------------
messages = [
    {"role": "system", "content": "Be helpful."},
    {"role": "user", "content": "What is your refund policy?"},
    {"role": "assistant", "content": "30-day money-back guarantee."},
    {"role": "user", "content": "Do you support Stripe?"},
]
#
# Task:
# Use ONE list comprehension to extract ONLY the `"content"` strings where
# `msg["role"] == "user"`. Store in `user_questions`.
#
# YOUR CODE HERE:
user_questions = [msg ["content"] for msg in messages if msg["role"]=="user"]
print(user_questions)

# VERIFY Drill 2:
assert user_questions == ["What is your refund policy?", "Do you support Stripe?"]


# ------------------------------------------------------------------------------
# DRILL 3: Dictionary Comprehension — Build Token Cost Lookup Table
# ------------------------------------------------------------------------------
model_rates = {
    "gemini-2.5-flash": 0.075,
    "gpt-4o-mini": 0.15,
    "claude-3.7-sonnet": 3.00,
}
#
# Task:
# Assume we want the USD cost for `500_000` tokens (0.5 million) for each model.
# Use ONE dictionary comprehension over `model_rates.items()` to build `half_million_costs`
# mapping each `model` -> `round(0.5 * rate, 4)`.
#
# YOUR CODE HERE:
half_million_costs = { model : round(0.5*rate, 4) for model, rate in model_rates.items()}

# VERIFY Drill 3:
assert half_million_costs == {
    "gemini-2.5-flash": 0.0375,
    "gpt-4o-mini": 0.075,
    "claude-3.7-sonnet": 1.5,
}


# ------------------------------------------------------------------------------
# DRILL 4: Crash-Proof `try / except ValueError` (No More `int("abc")` Crashes!)
# ------------------------------------------------------------------------------
raw_budgets = ["2500", " $1,200 ", "TBD", "   ", "free", "4000"]
parsed_budgets = []
invalid_count = 0
#
# Task:
# Loop over `raw_budgets`:
# 1. Clean each string: `.replace("$", "").replace(",", "").strip()`
# 2. If empty (`not cleaned`), append `0` to `parsed_budgets` and increment `invalid_count += 1`.
# 3. Otherwise use `try: amount = int(cleaned)` and `except ValueError:`!
#    - If valid -> append `amount` to `parsed_budgets`
#    - If `ValueError` -> append `0` to `parsed_budgets` and increment `invalid_count += 1`.
#
# YOUR CODE HERE:
for i in raw_budgets :
    cleaned = i.replace("$", "").replace(",", "").strip()
    if not cleaned:
        parsed_budgets.append(0)
        invalid_count += 1
    else:
        try:
            amount = int(cleaned)
            parsed_budgets.append(amount)
        except ValueError:
            parsed_budgets.append(0)
            invalid_count += 1

print(parsed_budgets)


# VERIFY Drill 4:
assert parsed_budgets == [2500, 1200, 0, 0, 0, 4000]
assert invalid_count == 3


# ------------------------------------------------------------------------------
# DRILL 5: Specific Exceptions (`ZeroDivisionError`, `TypeError`) + `else`
# ------------------------------------------------------------------------------
# Task:
# Write a function `safe_avg_cost(total_cost, request_count)` that:
# 1. Uses `try:` to compute `avg = round(total_cost / request_count, 4)`
# 2. Catches `except ZeroDivisionError:` -> returns `0.0`
# 3. Catches `except TypeError:` -> returns `0.0`
# 4. Uses `else:` -> returns `avg`
#
# YOUR CODE HERE:
def safe_avg_cost(total_cost, request_count):
    try:
        avg = round(total_cost / request_count, 4)
    except ZeroDivisionError:
        return 0.0
    except TypeError:
        return 0.0
    else:
        return avg

print(safe_avg_cost(12.0, 4))
print(safe_avg_cost(12.0, 0))
# VERIFY Drill 5:
assert safe_avg_cost(12.0, 4) == 3.0
assert safe_avg_cost(12.0, 0) == 0.0
assert safe_avg_cost("12.0", 4) == 0.0


# ------------------------------------------------------------------------------
# DRILL 6: Safe Dict Extraction Function Combining `.get()`, `is None` & `try/except`
# ------------------------------------------------------------------------------
# Task:
# Write a function `extract_token_limit(config_dict)` that safely returns an `int`:
# 1. Read `raw = config_dict.get("max_tokens")`
# 2. If `raw is None`: return `1000` (default)
# 3. Otherwise use `try: return int(raw)` / `except (ValueError, TypeError): return 1000`
#
# YOUR CODE HERE:
def extract_token_limit(config_dict):
    raw = config_dict.get("max_tokens")
    if raw is None :
        return 1000
    try:
        return int(raw)
    except (ValueError, TypeError):
        return 1000

# VERIFY Drill 6:
assert extract_token_limit({}) == 1000
assert extract_token_limit({"max_tokens": None}) == 1000
assert extract_token_limit({"max_tokens": "4096"}) == 4096
assert extract_token_limit({"max_tokens": "unlimited"}) == 1000
assert extract_token_limit({"max_tokens": [500]}) == 1000


print("--- Day 2 / Hour 2 script finished! ---")
