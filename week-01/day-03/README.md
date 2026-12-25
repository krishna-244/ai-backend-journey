# 📅 AI Backend Week 1, Day 3 — Python OOP & Classes (In-Depth Reference)

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 3  
> **Pacing Target**: ~3 Hours (15 min read + 40 min code per hour — high signal, zero filler)  
> **Goal**: Build your own reusable Python classes with `__init__`, `self`, dunder methods, and inheritance (`super()`). Every major AI library (LangChain, CrewAI, Pydantic, FastAPI) is built out of classes.

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | File |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Blueprints vs instances, `__init__`, `self`, methods, keeping state isolated per object | [01_classes_basics.py](./01_classes_basics.py) |
| **Hour 2** `(1:00 – 2:00)` | Shared-list trap, class vs instance attributes, `__str__`/`__len__`, inheritance & `super()` | [02_inheritance_and_dunders.py](./02_inheritance_and_dunders.py) |
| **Hour 3** `(2:00 – 3:00)` | **Zero-AI Capstone**: Build `ConversationManager` & `WindowedConversationManager` | [03_conversation_manager.py](./03_conversation_manager.py) |

---

## 1. Why Classes Exist (Plain English)

Functions keep **actions** together. Dictionaries keep **data** together.  
A **class** bundles **both data (attributes) and actions (methods)** inside one blueprint so every object manages itself cleanly.

- **Class** = the blueprint (e.g., `AiBot`) — written in **`PascalCase`**
- **Instance (Object)** = one real bot created from that blueprint (e.g., `sales_bot = AiBot("Sales")`)
- **Attribute** = data stored *inside* that object (`self.name`, `self.tokens_used`)
- **Method** = a function that lives *inside* the class and works with that object's data (`def add_tokens(self, amount):`)

---

## 2. Anatomy of a Class: `__init__` and `self`

```python
class UsageTracker:
    # `__init__` runs AUTOMATICALLY once when you create a new UsageTracker(...)
    def __init__(self, client_name, limit=10_000):
        self.client_name = client_name   # Saved onto THIS object
        self.limit = limit
        self.tokens_used = 0             # Starting state for THIS object

    # Every normal method takes `self` as its FIRST parameter
    def add_tokens(self, amount):
        if amount > 0:
            self.tokens_used += amount

    def remaining(self):
        left = self.limit - self.tokens_used
        return left if left > 0 else 0

# Creating two completely INDEPENDENT objects from the same blueprint:
acme = UsageTracker("Acme Dental", limit=5_000)
kerr = UsageTracker("Kerr Realty")       # Uses default limit=10_000

acme.add_tokens(1_200)                   # Python silently passes `acme` as `self`!
print(acme.tokens_used)                  # 1200
print(kerr.tokens_used)                  # 0 (completely untouched!)
```

### What `self` Really Means
`self` simply means **"this specific object right here."**
When you call `acme.add_tokens(1_200)`, Python automatically runs `UsageTracker.add_tokens(acme, 1_200)`.
- Without `self.tokens_used = 0`, `tokens_used` is just a temporary local variable that disappears when `__init__` finishes!
- Never write `return` with a value inside `__init__` — `__init__` sets up the object and finishes automatically.

---

## 3. Class Attributes vs Instance Attributes (and the Shared-List Trap!)

```python
# ❌ DANGEROUS BUG — `history = []` placed at CLASS level!
class BrokenMemory:
    history = []                         # Shared by EVERY object created from BrokenMemory!

# ✅ SAFE — mutable lists and dicts ALWAYS live inside `__init__` on `self`!
class SafeMemory:
    provider = "gemini"                  # Class attribute: safe for read-only constants/labels

    def __init__(self, owner, tags=None):
        self.owner = owner
        self.history = []                # Brand-new list for EACH instance!
        # Never write `tags=[]` as a default parameter — use `tags=None`!
        self.tags = [] if tags is None else tags.copy()
```

> **Why `tags=None` instead of `tags=[]`?**  
> Python creates default parameter lists **once** when reading `def __init__`, NOT on every new object. Using `tags=None` guarantees every object gets its own separate list!

---

## 4. Special ("Dunder") Methods: `__str__`, `__len__`, `__repr__`

Methods wrapped in double underscores (`__name__`) connect your class to Python's built-in commands:

```python
class PromptQueue:
    def __init__(self, name):
        self.name = name
        self.prompts = []

    def add(self, text):
        self.prompts.append(text)

    def __len__(self):                   # Lets you call `len(queue)`!
        return len(self.prompts)

    def __str__(self):                   # Controls what `print(queue)` displays!
        return f"PromptQueue('{self.name}', {len(self.prompts)} prompts)"

q = PromptQueue("Daily")
q.add("Draft follow-up")
print(len(q))                            # 1
print(q)                                 # PromptQueue('Daily', 1 prompts)
```

- `__str__` ➔ friendly text for humans (`print(obj)`).
- `__repr__` ➔ developer-friendly text (used inside lists or debug prints).
- `__len__` ➔ plugs directly into Python's `len(obj)`.

---

## 5. Inheritance & `super()` — Extending an Existing Class

When a new class is a **specialized version** of an existing class, it can **inherit** all attributes and methods instead of copy-pasting them:

```python
class BaseAgent:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    def describe(self):
        return f"{self.name} (model: {self.model})"

class ResearchAgent(BaseAgent):          # Inherits from BaseAgent
    def __init__(self, name, model, max_sources=5):
        super().__init__(name, model)    # Runs BaseAgent.__init__ FIRST!
        self.max_sources = max_sources   # Adds child-only attribute

    def describe(self):                  # Overrides parent method, reusing it with super()!
        return f"{super().describe()} | max_sources={self.max_sources}"

agent = ResearchAgent("Scout", "gemini-2.5-flash", max_sources=10)
print(agent.describe())                  # Scout (model: gemini-2.5-flash) | max_sources=10
print(isinstance(agent, BaseAgent))      # True!
```

### Internal Helper Naming Convention (`_method`)
A single leading underscore like `def _trim(self):` tells other developers: *"This is an internal helper method meant to be used inside the class, not called directly from outside."*

---

## 6. Top 5 Day 3 Beginner OOP Bugs
1. **Forgetting `self` as the first method parameter** ➔ `TypeError: ... takes 1 positional argument but 2 were given`.
2. **Forgetting `self.` when reading/writing attributes** ➔ `NameError` or creating a useless local variable instead of saving state on the object.
3. **Forgetting `()` when creating an object**: `bot = AiBot` assigns the *blueprint itself* instead of creating an instance `bot = AiBot()`.
4. **Putting a mutable `[]` or `{}` at class level or in `def __init__(self, x=[])`**: causes different users/objects to corrupt each other's data!
5. **Overriding `__init__` in a child class without calling `super().__init__(...)`**: parent attributes (`self.name`, `self.messages`) never get created ➔ `AttributeError`.
