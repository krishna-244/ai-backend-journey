# ==============================================================================
# 📅 AI Backend W1, Day 3 — Hour 1 Practice: Classes, `__init__` & `self`
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python ai-backend\week-01\day-03\01_classes_basics.py
# 3. Uncomment each `# VERIFY:` block as you finish its drill and save first!
# ==============================================================================

# from select import kqueue


print("--- Starting Day 3 / Hour 1 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Your First Blueprint (`AiModel`)
# ------------------------------------------------------------------------------
# Create a class named `AiModel`:
# - `__init__(self, name, price_per_1m, is_active=True)`:
#     Saves `self.name`, `self.price_per_1m`, and `self.is_active`.
# - Method `estimate_cost(self, tokens)`:
#     If `tokens <= 0`, return `0.0`.
#     Otherwise return `round((tokens / 1_000_000) * self.price_per_1m, 4)`.
#
# YOUR CODE HERE:
class AiModel:
    def __init__(self, name, price_per_1m, is_active=True):
        self.name = name 
        self.price_per_1m = price_per_1m
        self.is_active = is_active
    def estimate_cost(self, tokens) :
        if tokens <= 0:
            return 0.0
        else:
            return round((tokens/1_000_000)*self.price_per_1m,4)

# VERIFY Drill 1:
flash = AiModel("gemini-2.5-flash", 0.15)
sonnet = AiModel("claude-3.7-sonnet", 3.00, is_active=False)
assert flash.name == "gemini-2.5-flash" and flash.is_active is True
assert sonnet.is_active is False
assert flash.estimate_cost(500_000) == 0.075
assert sonnet.estimate_cost(2_000_000) == 6.0
assert flash.estimate_cost(-100) == 0.0



# ------------------------------------------------------------------------------
# DRILL 2: Independent Object State (`UsageTracker`)
# ------------------------------------------------------------------------------
# Create a class named `UsageTracker`:
# - `__init__(self, client_name, limit=10_000)`:
#     Saves `self.client_name`, `self.limit`, and sets `self.tokens_used = 0`.
# - Method `add_tokens(self, amount)`:
#     If `amount > 0`, adds `amount` to `self.tokens_used`.
# - Method `remaining(self)`:
#     Returns `self.limit - self.tokens_used` if `self.tokens_used < self.limit`, else `0`.
#
# YOUR CODE HERE:
class UsageTracker:
    def __init__(self, client_name, limit=10_000):
        self.client_name = client_name
        self.limit = limit
        self.tokens_used = 0
    def add_tokens(self, amount):
        if amount > 0:
            self.tokens_used += amount
    def remaining(self):
        if self.tokens_used < self.limit :
            return self.limit - self.tokens_used
        else:
            return 0
        

# VERIFY Drill 2:
acme = UsageTracker("Acme Dental", limit=5_000)
kerr = UsageTracker("Kerr Realty")
acme.add_tokens(1_200)
acme.add_tokens(-500)        # Negative value should be ignored!
assert acme.tokens_used == 1_200
assert acme.remaining() == 3_800
assert kerr.tokens_used == 0 # Must stay untouched!
assert kerr.remaining() == 10_000


# ------------------------------------------------------------------------------
# DRILL 3: Managing a Dictionary Inside an Object (`PromptCache`)
# ------------------------------------------------------------------------------
# Create a class named `PromptCache`:
# - `__init__(self)`:
#     Sets `self.entries = {}`.
# - Method `save(self, key, answer)`:
#     Strips & lowercases `key` (`clean_key = key.strip().lower()`).
#     If `clean_key` and `answer.strip()` are both non-empty, saves `self.entries[clean_key] = answer.strip()`.
# - Method `lookup(self, key)`:
#     Returns `self.entries.get(key.strip().lower())` (returns `None` if missing).
# - Method `count(self)`:
#     Returns `len(self.entries)`.
#
# YOUR CODE HERE:
class PromptCache:
    def __init__(self):
        self.entries = {}
    def save(self, key, answer):
        clean_key = key.strip().lower()
        if clean_key and answer.strip():
            self.entries[clean_key] = answer.strip()

    def lookup(self, key):
        return self.entries.get(key.strip().lower())

    def count(self):
        return len(self.entries)



# VERIFY Drill 3:
cache = PromptCache()
cache.save("  Refund Policy ", "  30 days full refund. ")
cache.save("   ", "ignored")
assert cache.count() == 1
assert cache.lookup("refund policy") == "30 days full refund."
assert cache.lookup("shipping") is None


# ------------------------------------------------------------------------------
# DRILL 4: Managing a List of Dicts Inside an Object (`LeadQueue`)
# ------------------------------------------------------------------------------
# Create a class named `LeadQueue`:
# - `__init__(self)`:
#     Sets `self.leads = []`.
# - Method `add_lead(self, company, budget)`:
#     Appends `{"company": company.strip().title(), "budget": budget}` to `self.leads`.
# - Method `hot_companies(self)`:
#     Uses a list comprehension to return company names where `lead["budget"] >= 3000`.
# - Method `total_budget(self)`:
#     Returns the sum of all budgets inside `self.leads`.
#
# YOUR CODE HERE:
class LeadQueue:
    def __init__(self):
        self.leads = []
    def add_lead(self, company, budget):
        self.leads.append({"company":company.strip().title() , "budget":budget})
    def hot_companies(self):
        company_names = [lead["company"] for lead in self.leads if lead["budget"] >= 3000]
        return company_names 
    def total_budget(self):
        return sum( [lead["budget"] for lead in self.leads])

# Inspect stored data and method outputs



# VERIFY Drill 4:
queue = LeadQueue()
queue.add_lead("  acme dental ", 3500)
queue.add_lead("oakley studio", 1500)
queue.add_lead("nova health", 4000)
assert queue.hot_companies() == ["Acme Dental", "Nova Health"]
assert queue.total_budget() == 9000

# Inspect stored data and method outputs
print("All stored leads:", queue.leads)
print("Hot companies ($3,000+):", queue.hot_companies())
print("Total pipeline budget:", queue.total_budget())

# Edge case: Empty queue check
empty_queue = LeadQueue()
print("Empty hot companies:", empty_queue.hot_companies())
print("Empty total budget:", empty_queue.total_budget())

# ------------------------------------------------------------------------------
# DRILL 5: Validating Settings Inside `__init__` (`ApiConfig`)
# ------------------------------------------------------------------------------
# Create a class named `ApiConfig`:
# - `__init__(self, model, temperature=0.7, max_tokens=1000)`:
#     1. Save `self.model = model.strip().lower()`.
#     2. Clamp `temperature` so it stays between `0.0` and `2.0`:
#        - If `temperature < 0.0`, save `0.0`
#        - Elif `temperature > 2.0`, save `2.0`
#        - Else save `temperature`
#     3. If `max_tokens <= 0`, save `self.max_tokens = 1000`, else save `max_tokens`.
#
# YOUR CODE HERE:
class ApiConfig:
    def __init__(self, model, temperature=0.7, max_tokens=1000):
        self.model = model.strip().lower()
        if temperature < 0.0 :
            self.temperature = 0.0
        elif temperature >2.0 :
            self.temperature = 2.0
        else:
            self.temperature = temperature
        if max_tokens <= 0 :
            self.max_tokens = 1000
        else:
            self.max_tokens = max_tokens
# VERIFY Drill 5:
cfg_bad = ApiConfig("  GPT-4o-Mini ", temperature=5.0, max_tokens=-10)
assert cfg_bad.model == "gpt-4o-mini"
assert cfg_bad.temperature == 2.0
assert cfg_bad.max_tokens == 1000
cfg_low = ApiConfig("gemini-2.5-flash", temperature=-1.5, max_tokens=500)
assert cfg_low.temperature == 0.0
assert cfg_low.max_tokens == 500


# ------------------------------------------------------------------------------
# DRILL 6: Bug-Hunt — Fix 3 Broken Beginner Classes!
# ------------------------------------------------------------------------------
# Uncomment each block, spot the OOP bug, and fix it so all assertions pass!

# --- Bug A (Missing `self.` when saving attribute in `__init__`) ---
class Greeting:
    def __init__(self, word):
        self.word = word
    def say(self):
        return f"{self.word}!"

# --- Bug B (Missing `self` parameter on a method) ---
class Counter:
    def __init__(self):
        self.value = 0
    def step(self):
        self.value += 1

# --- Bug C (Forgot parentheses `()` when creating the object!) ---
class Ping:
    def status(self):
        return "OK"
p = Ping()

# VERIFY Drill 6:
assert Greeting("Hello").say() == "Hello!"
c = Counter()
c.step()
assert c.value == 1
assert p.status() == "OK"


print("--- Day 3 / Hour 1 script finished! ---")
