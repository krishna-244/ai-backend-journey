# ==============================================================================
# 📅 AI Backend W1, Day 3 — Hour 2 Practice: Safety, Dunders & Inheritance
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python ai-backend\week-01\day-03\02_inheritance_and_dunders.py
# 3. Uncomment each `# VERIFY:` block as you finish its drill and save first!
# ==============================================================================

print("--- Starting Day 3 / Hour 2 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Fix the Shared-List & Mutable-Default Bug (`AgentMemory`)
# ------------------------------------------------------------------------------
# Look at the broken class below (commented out so the script runs cleanly).
# It has TWO famous Python bugs that cause User A and User B to share data:
#   1. `history = []` is at class level instead of inside `__init__`.
#   2. `tags=[]` is a mutable default parameter.
#
# Task: Write the FIXED `AgentMemory` class below with:
# - `__init__(self, owner, tags=None)` creating separate `self.history` and `self.tags`
#   (if `tags is None`, `self.tags = []`, else `self.tags = tags.copy()`).
# - Method `remember(self, note)` appending `note` to `self.history`.
#
# Broken version for reference:
# class AgentMemory:
#     history = []
#     def __init__(self, owner, tags=[]):
#         self.owner = owner
#         self.tags = tags
#
# YOUR CODE HERE:
class AgentMemory:
    def __init__(self, owner, tags= None):
        self.owner = owner
        self.history = []
        self.tags = [] if tags is None else tags.copy()

    
    def remember(self, note):
        self.history.append(note)

# VERIFY Drill 1:
m1 = AgentMemory("Alice")
m2 = AgentMemory("Bob")
m1.remember("Likes concise replies")
m1.tags.append("vip")
assert m1.history == ["Likes concise replies"]
assert m2.history == []          # Must NOT contain Alice's note!
assert m2.tags == []             # Must NOT contain Alice's tag!
print(m1.history)

# ------------------------------------------------------------------------------
# DRILL 2: Class Attribute vs Instance Attribute (`AiTool`)
# ------------------------------------------------------------------------------
# Create a class named `AiTool`:
# - Class attribute (shared read-only label): `category = "automation"`
# - `__init__(self, name)`: saves `self.name` and sets `self.call_count = 0`
# - Method `run(self)`: increments `self.call_count += 1` and returns `f"Ran {self.name}"`
#
# YOUR CODE HERE:
class AiTool:
    category = "automation"
    def __init__(self, name):
        self.name = name
        self.call_count = 0

    def run(self):
        self.call_count += 1
        return f"Ran {self.name}"


search_tool = AiTool("WebSearch")


print(search_tool.run())        
print(search_tool.call_count) 
print(search_tool.category) 

# VERIFY Drill 2:
search = AiTool("web_search")
calc = AiTool("calculator")
assert search.category == "automation" and calc.category == "automation"
assert search.run() == "Ran web_search"
assert search.call_count == 1
assert calc.call_count == 0


# ------------------------------------------------------------------------------
# DRILL 3: Dunder Methods `__len__` and `__str__` (`PromptBatch`)
# ------------------------------------------------------------------------------
# Create a class named `PromptBatch`:
# - `__init__(self, name)`: saves `self.name` and initializes `self.prompts = []`
# - Method `add(self, prompt)`: appends `prompt` to `self.prompts`
# - `__len__(self)`: returns `len(self.prompts)`
# - `__str__(self)`: returns `f"PromptBatch('{self.name}', {len(self.prompts)} prompts)"`
#
# YOUR CODE HERE:
class PromptBatch:
    def __init__(self, name):
        self.name = name
        self.prompt = []


    def add(self, prompt):
        self.prompt.append(prompt)

    def __len__(self):
        return len(self.prompt)

    def __str__(self):
        return f"PromptBatch('{self.name}', {len(self.prompt)} prompts)"




# VERIFY Drill 3:
batch = PromptBatch("Onboarding")
batch.add("Welcome email")
batch.add("Follow-up SMS")
assert len(batch) == 2
assert str(batch) == "PromptBatch('Onboarding', 2 prompts)"


# ------------------------------------------------------------------------------
# DRILL 4: Inheritance & `super().__init__()` (`BaseAgent` -> `ResearchAgent`)
# ------------------------------------------------------------------------------
# 1. Create `BaseAgent`:
#    - `__init__(self, name, model)`: saves `self.name` and `self.model`.
#    - Method `describe(self)`: returns `f"{self.name} ({self.model})"`.
# 2. Create `ResearchAgent(BaseAgent)`:
#    - `__init__(self, name, model, max_sources=5)`:
#        Calls `super().__init__(name, model)` and saves `self.max_sources = max_sources`.
#    - Method `research(self, topic)`:
#        Returns `f"{self.name} researched '{topic}' using up to {self.max_sources} sources"`.
#
# YOUR CODE HERE:
class BaseAgent:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    def describe(self):
        return f"{self.name} ({self.model})"

class ResearchAgent(BaseAgent):
    def __init__(self, name, model, max_sources=5):
        super().__init__(name,model)
        self.max_sources = max_sources

    def research(self, topic):
        return f"{self.name} researched '{topic}' using up to {self.max_sources} sources"

# VERIFY Drill 4:
scout = ResearchAgent("Scout", "gemini-2.5-flash", max_sources=8)
assert scout.describe() == "Scout (gemini-2.5-flash)"
assert scout.research("Dubai real estate") == "Scout researched 'Dubai real estate' using up to 8 sources"
assert isinstance(scout, BaseAgent) is True


# ------------------------------------------------------------------------------
# DRILL 5: Overriding a Method + Reusing Parent Logic (`CostTracker` -> `StrictCostTracker`)
# ------------------------------------------------------------------------------
# 1. Create `CostTracker`:
#    - `__init__(self, budget_limit)`: saves `self.budget_limit` and sets `self.spent = 0.0`.
#    - Method `record(self, cost)`: adds `cost` to `self.spent` and returns `True`.
# 2. Create `StrictCostTracker(CostTracker)`:
#    - Inherits `__init__` automatically (no need to rewrite `__init__`!).
#    - Overrides `record(self, cost)`:
#        - If `self.spent + cost > self.budget_limit`: do NOT add cost, return `False`!
#        - Otherwise call `return super().record(cost)`.
#
# YOUR CODE HERE:
class CostTracker:
    def __init__(self, budget_limit):
        self.budget_limit = budget_limit
        self.spent = 0.0

    def record(self, cost):
        self.spent += cost
        return True

class StrictCostTracker(CostTracker):
    def record(self, cost):
        if (self.spent +cost > self.budget_limit):
            return False
         
        return super().record(cost)

# VERIFY Drill 5:
tracker = StrictCostTracker(10.0)
assert tracker.record(6.0) is True
assert tracker.record(5.0) is False    # 6 + 5 > 10, so blocked!
assert tracker.spent == 6.0            # Must remain 6.0!
assert tracker.record(4.0) is True     # 6 + 4 == 10, allowed!
assert tracker.spent == 10.0


# ------------------------------------------------------------------------------
# DRILL 6: Serializing Objects with `to_dict()` (Pattern Behind FastAPI & Pydantic)
# ------------------------------------------------------------------------------
# Create a class named `LeadProfile`:
# - `__init__(self, company, budget)`:
#     Saves `self.company = company.strip().title()` and `self.budget = budget`.
# - Method `to_dict(self)`:
#     Returns a dictionary: `{"company": self.company, "budget": self.budget, "is_hot": self.budget >= 3000}`.
#
# YOUR CODE HERE:
class LeadProfile:
    def __init__(self, company, budget):
        self.company = company.strip().title()
        self.budget = budget 

    def to_dict(self):
        return {"company":self.company, "budget":self.budget, "is_hot": self.budget >= 3000}

# VERIFY Drill 6:
p1 = LeadProfile("  acme dental ", 3500)
p2 = LeadProfile("oakley", 1200)
assert p1.to_dict() == {"company": "Acme Dental", "budget": 3500, "is_hot": True}
assert p2.to_dict() == {"company": "Oakley", "budget": 1200, "is_hot": False}
assert isinstance(p1, LeadProfile) is True
print(p1.to_dict())
print(p2.to_dict())

print("--- Day 3 / Hour 2 script finished! ---")
