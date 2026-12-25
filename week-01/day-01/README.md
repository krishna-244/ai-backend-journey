# 📅 AI Backend Week 1, Day 1 — Python Core Foundations (In-Depth Reference)

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 1  
> **Daily Time Commitment**: 3 Hours (Deep Concept Study + Heavy Code Writing + Zero-AI Independent Build)  
> **Goal**: Build a rock-solid Python mental model from scratch — variables & memory labels, strict types, f-strings, lists & slicing, memory copying vs aliasing, dictionaries & safe `.get()`, Python truthiness, and `if/elif/else` control flow.

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | Deliverable |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Variables, memory labels (`id`/`type`), math operators, strings & f-strings | [01_variables_and_fstrings.py](./01_variables_and_fstrings.py) |
| **Hour 2** `(1:00 – 2:00)` | Lists, slicing, memory aliasing vs copy, dictionaries, safe `.get()`, nested AI payloads | [02_lists_and_dicts.py](./02_lists_and_dicts.py) |
| **Hour 3** `(2:00 – 3:00)` | `if/elif/else`, truthiness traps, `is None`, precedence + **Zero-AI Capstone CLI** | [03_conditionals_and_logic.py](./03_conditionals_and_logic.py) & [04_lead_triage_cli.py](./04_lead_triage_cli.py) |

---

## 1. Python Core Rules & Syntax Basics

Python reads almost like English, and its syntax relies on **clean structure and consistent indentation**:

| Rule | Python Syntax | Why It Matters |
| :--- | :--- | :--- |
| **Variable Names** | `snake_case` (`user_name`, `max_tokens`) | Standard style (PEP 8) used across FastAPI, LangChain, and Pydantic. Constants use `ALL_CAPS` (`MAX_RETRIES = 3`). |
| **Code Blocks** | Colon `:` + **4-space indentation** | Indentation defines what code belongs inside an `if`, `elif`, or `else` block. Misaligned spaces raise `IndentationError`. |
| **Booleans** | `True` / `False` | Capital `T` and `F` are required (`true` raises `NameError`). |
| **Empty / Nothing** | `None` | Capital `N`. Represents an intentionally empty or missing value. |
| **Comments** | `# your note here` | Everything after `#` on a line is ignored by Python. |
| **Printing Output** | `print(value)` | Displays text or variables in the terminal (`print("User:", name)`). |
| **String Formatting** | `f"Hello {name}"` | Prefix a string with `f` to inject variables and expressions inside `{}`. |
| **Length of Data** | `len(items)` / `len(text)` | `len()` is a built-in function — pass the list, dict, or string inside parentheses. |

---

## 2. Variables, Types & How Python Memory Works

### 2.1 Variables Are Labels (Sticky Notes), NOT Boxes
In Python:
1. **Everything is an object** living somewhere in computer memory (numbers, text, booleans, lists, dicts).
2. A variable name is just a **sticky-note label** pointing to an object in memory.

```python
score = 100
backup_score = score     # Both labels point to the SAME object `100` in memory!

print(id(score))         # Memory ID number (e.g. 140712...)
print(id(backup_score))  # Exact same ID!

score = 200              # Moves the `score` label onto a NEW object `200`
print(score)             # 200
print(backup_score)      # Still 100! (Integers cannot change in place)
```

> **Why this matters**: Reassigning `score = 200` moves the sticky note `score` to a new object. However, if two labels point to a **changeable (mutable)** container like a `list` or `dict` and you edit the contents inside it, **both variables see the edit**! (See Section 4.3.)

### 2.2 Built-in Data Types & Strict Typing
Check any value's type with `type(x)` or `isinstance(x, int)`:

| Type | Example | Can Change In-Place? | Notes |
| :--- | :--- | :--- | :--- |
| `int` | `42`, `-7`, `1_000_000` | No (immutable) | Whole numbers of any size. Underscores (`1_000_000`) make big numbers readable. |
| `float` | `3.14`, `0.002`, `1e-5` | No (immutable) | Decimal numbers (`round(val, 4)` rounds to 4 decimal places using Banker's Rounding). |
| `str` | `"hello"`, `'ai'`, `"""..."""` | No (immutable) | Text data. String methods always return a **new** string. |
| `bool` | `True`, `False` | No (immutable) | `bool` is a special kind of `int`: `True == 1`, `False == 0`, `True + True == 2`. |
| `NoneType` | `None` | No (immutable) | Represents "no value yet" or "missing". |
| `list` | `["a", "b"]` | **Yes (mutable)** | Ordered sequence of items. |
| `dict` | `{"role": "user"}` | **Yes (mutable)** | Key-value lookup table (stores pairs of label ➔ value). |

#### Strict Typing (Python Refuses to Guess!)
Python never silently guesses how to add text and numbers together:
```python
raw_tokens = "1500"
# total = raw_tokens + 500        # 💥 TypeError: cannot mix str and int directly!

# Convert explicitly first:
total = int(raw_tokens) + 500     # 2000 (int)
price = float("0.0015")           # 0.0015 (float)
label = f"Tokens: {total}"        # "Tokens: 2000" (f-strings convert cleanly for display)
```

### 2.3 Math Operators
```python
print(10 / 2)     # 5.0   👈 Regular `/` ALWAYS returns a float (decimal), even for 10 / 2!
print(10 // 3)    # 3     👈 `//` is floor division (drops remainder, rounds DOWN)
print(-10 // 3)   # -4    👈 Rounds DOWN toward negative infinity (-3.33 -> -4)
print(10 % 3)     # 1     👈 Modulo (gives the remainder after division)
print(2 ** 10)    # 1024  👈 Exponent (2 to the power of 10)

count = 0
count += 1        # Increment by 1 (Python does NOT have `++` or `--`)
```

---

## 3. Strings & f-String Mastery

AI backends spend most of their time cleaning messy user text, constructing prompts, and formatting logs.

### 3.1 Multi-Line Strings & Immutability
Triple quotes (`"""..."""`) keep line breaks exactly as typed:
```python
system_prompt = """You are a senior B2B sales analyst.
Always answer in concise bullet points.
Never invent pricing."""
```
Because strings are **immutable**, methods like `.strip()` or `.lower()` NEVER edit the original string — you must save the result into a variable:
```python
raw = "   Sales Lead  \n"
raw.strip()         # Creates "Sales Lead", then throws it away! `raw` is unchanged!
clean = raw.strip() # Saved! `clean` is now "Sales Lead"
```

### 3.2 Essential String Methods
```python
email = "  Alex.MERCER@Company.COM  "
clean_email = email.strip().lower()          # "alex.mercer@company.com"

messy = "$2,500"
clean_num = int(messy.replace("$", "").replace(",", ""))  # 2500

tags_csv = "rag,chatbot,automation"
tags_list = tags_csv.split(",")              # ["rag", "chatbot", "automation"]

# `.join()` takes the separator string FIRST, then the list inside ():
joined = " | ".join(tags_list)               # "rag | chatbot | automation"

# Check if text contains a substring:
has_ai = "rag" in tags_csv                   # True (case-sensitive!)
starts_ok = clean_email.startswith("alex")   # True
ends_ok = clean_email.endswith(".com")       # True
```

### 3.3 f-Strings Deep Dive
Put `f` before quotes (`f"..."` or `f"""..."""`) to insert values and format numbers:

```python
model = "gemini-2.5-flash"
tokens = 142500
cost = 0.0106875
accuracy = 0.942

# 1. Basic & expressions:
print(f"Model: {model.upper()} | Next: {tokens + 500}")

# 2. Decimals (`:.Nf`) & thousands commas (`:,`):
print(f"Tokens: {tokens:,} | Cost: ${cost:.4f}")   # Tokens: 142,500 | Cost: $0.0107

# 3. Percentages (`:.1%`):
print(f"Accuracy: {accuracy:.1%}")                  # Accuracy: 94.2%

# 4. Column alignment (`<` left, `>` right):
print(f"{model:<20} | ${cost:>9.4f}")

# 5. Quick debug printing (`{var=}`):
print(f"{model=}, {tokens=}")                       # model='gemini-2.5-flash', tokens=142500
```

---

## 4. Lists (`list`) & Memory Copying

A **list** is an ordered collection of items inside square brackets `["a", "b", "c"]`. Every item has a numbered seat called an **index**.

### 4.1 Indexing & Slicing (`list[start:stop:step]`)
- **Positive index** counts forward starting at `0`: `0, 1, 2...`
- **Negative index** counts backward from the end: `-1` is last, `-2` is second-to-last!
- **Slicing** cuts out a piece into a **brand-new list** (`start` is included, `stop` is NOT included):

```python
models = ["gemini-2.5-flash", "gpt-4o-mini", "claude-3.5", "gpt-4o", "o3-mini"]
# index:        0                  1              2           3         4
# neg:         -5                 -4             -3          -2        -1

print(models[0])       # "gemini-2.5-flash" (first item)
print(models[-1])      # "o3-mini"          (last item)
print(models[-2])      # "gpt-4o"           (second from end)
print(len(models))     # 5                  (total number of items)

# Slicing (never modifies original `models`!):
print(models[0:2])     # ["gemini-2.5-flash", "gpt-4o-mini"]  (indices 0 and 1)
print(models[:3])      # First 3 items
print(models[-2:])     # Last 2 items: ["gpt-4o", "o3-mini"]
print(models[::2])     # Every 2nd item: ["gemini-2.5-flash", "claude-3.5", "o3-mini"]
print(models[::-1])    # Reversed NEW copy!
```

### 4.2 Adding, Removing & Checking Items

| Operation | Code | What It Does |
| :--- | :--- | :--- |
| Add 1 item to end | `items.append("x")` | Adds `"x"` as **one single item** at the end. |
| Add many items | `items.extend(["a", "b"])` | Unpacks `"a"` and `"b"` onto the end (keeps list flat). |
| Insert at position | `items.insert(0, "first")` | Places `"first"` at index `0`, shifting others right. |
| Remove & return item | `last = items.pop()` | Removes last item (or `items.pop(0)` for first) and gives it back. |
| Remove by value | `items.remove("x")` | Deletes the first matching `"x"` (crashes if missing). |
| Check membership | `"gpt-4o" in items` | Returns `True` or `False` (`not in` checks absence). |
| Combine into new list | `combined = a + b` | Creates a brand-new list without changing `a` or `b`. |

> ⚠️ **Two Crucial List Traps**:
> 1. **`.append()` vs `.extend()`**: `queue.append(["a", "b"])` puts a list *inside* your list (`["t1", ["a", "b"]]`). Use `queue.extend(["a", "b"])` to keep it flat (`["t1", "a", "b"]`).
> 2. **In-place methods return `None`!** Never write `new_list = items.append("x")` — `.append()` changes `items` directly and hands back `None`, wiping out `new_list`!

### 4.3 Memory Aliasing vs `.copy()` vs `copy.deepcopy()`

```python
# ❌ BUG (Aliasing — two sticky notes on the SAME list in memory!):
prod_models = ["gpt-4o", "gemini-2.5-flash"]
test_models = prod_models
test_models.append("experimental")
print(prod_models)  # ["gpt-4o", "gemini-2.5-flash", "experimental"] <-- CORRUPTED!

# ✅ FIX 1 (Shallow Copy — safe for flat lists of strings/numbers):
test_models = prod_models.copy()
test_models.append("experimental")
print(prod_models)  # ["gpt-4o", "gemini-2.5-flash"] <-- Safe!

# ✅ FIX 2 (Deep Copy — REQUIRED when a list contains nested dicts or lists!):
import copy
messages = [{"role": "user", "content": "Hi"}]
snapshot = copy.deepcopy(messages)
snapshot[0]["content"] = "Edited"
print(messages[0]["content"])  # Still "Hi"! (Shallow `.copy()` would share the inner dict!)
```

---

## 5. Dictionaries (`dict` — Key-Value Maps & AI JSON Payloads)

A **dictionary** stores labeled data inside `{}`: each entry has a **key** (the label) and a **value**. Every AI API request and response in Python works as nested dictionaries and lists.

### 5.1 Creation (Keys MUST Be Quoted!)
```python
# ❌ CRASHES with NameError: name 'role' is not defined
# msg = {role: "user", content: "Hello"}

# ✅ Correct Python dictionary — string keys always have quotes!
msg = {
    "role": "user",
    "content": "Summarize our pricing policy.",
    "tokens": 12,
}
```

### 5.2 Reading Safely: `d["key"]` vs `d.get("key", default)`
- `d["missing"]` ➔ **CRASHES with `KeyError`** if the key is not in `d`!
- `d.get("missing")` ➔ Returns `None` safely (no crash).
- `d.get("missing", "fallback")` ➔ Returns `"fallback"` when the key is missing.

```python
api_user = {"id": "u_101", "name": "Priya", "credits": None}

# Direct bracket access (use when key MUST exist):
user_id = api_user["id"]

# Safe access when key might not exist:
plan = api_user.get("plan", "Free")          # "Free" (key "plan" wasn't there)

# ⚠️ Edge Case: If the key EXISTS with value `None`, `.get("credits", 0)` returns `None`!
raw_credits = api_user.get("credits")
safe_credits = 0 if raw_credits is None else raw_credits   # 0
```

### 5.3 Nested Safe Extraction (Chaining `.get()`)
When reading messy API responses where a whole sub-dictionary might be missing, pass `{}` as the fallback for the outer `.get()`:
```python
response = {
    "model": "gemini-2.5-flash",
    "choices": [
        {"message": {"role": "assistant", "content": "Ready to help!"}}
    ]
    # Note: "usage" key is missing!
}

total_tokens = response.get("usage", {}).get("total_tokens", 0)   # 0 (no crash!)
reply_text = response["choices"][0]["message"]["content"]         # "Ready to help!"
```

### 5.4 Adding, Deleting, Merging & Inspecting
```python
config = {"model": "gemini-2.5-flash", "temperature": 0.7}

# Add new key or overwrite existing key:
config["max_tokens"] = 1000
config["temperature"] = 0.2

# Safe delete (`.pop(key, default)` removes and returns value; won't crash if missing):
old_temp = config.pop("temperature", None)
config.pop("missing_key", None)       # Safe no-op!

# Merge two dicts into a BRAND-NEW dict without changing originals (Python 3.9+):
defaults = {"model": "gpt-4o-mini", "temperature": 0.7, "stream": False}
overrides = {"temperature": 0.1, "max_tokens": 500}
final_config = defaults | overrides   # Right side (`overrides`) wins on duplicate keys!

# Membership & Views:
print("stream" in final_config)       # True  (`in` checks KEYS, never values!)
print(list(final_config.keys()))      # ["model", "temperature", "stream", "max_tokens"]
print(list(final_config.values()))    # ["gpt-4o-mini", 0.1, False, 500]
print(list(final_config.items()))     # List of (key, value) pairs
```

---

## 6. Conditionals (`if / elif / else`), Truthiness & Identity

### 6.1 Syntax & Chained Comparisons
```python
score = 82

if score >= 80:
    tier = "HOT"
elif score >= 50:          # Always `elif`, never `else if`!
    tier = "WARM"
else:
    tier = "COLD"

# Chained comparisons work cleanly in Python:
temperature = 0.7
if 0.0 <= temperature <= 2.0:
    print("Valid temperature!")
```

### 6.2 Python Truthiness Rules
Every value in Python has a built-in `True` or `False` feeling when tested inside `if value:` or `bool(value)`:

| Value | `bool(value)` | Meaning |
| :--- | :--- | :--- |
| `False`, `None` | **`False`** | Empty / off |
| `0`, `0.0` | **`False`** | Zero numbers |
| `""` (empty string) | **`False`** | No characters |
| `[]` (empty list) | **`False`** | `if messages:` means "list has at least 1 item!" |
| `{}` (empty dict) | **`False`** | `if payload:` means "dict has at least 1 key!" |
| `"   "` (spaces only) | **`True`** ⚠️ | Spaces ARE characters! Always `.strip()` text before checking! |
| `[0]`, `1`, `-5`, `"hi"` | **`True`** | Any non-empty container or non-zero number |

```python
user_prompt = "   "

# ✅ Always .strip() text before checking if it is empty:
if not user_prompt.strip():
    print("Error: Prompt cannot be blank.")

messages = []
if not messages:
    print("Conversation history is empty.")
```

### 6.3 Value Equality (`==`) vs Memory Identity (`is`) & Precedence
- `==` checks: **do these two things have equal values?**
- `is` checks: **are these two labels pointing to the EXACT SAME object in memory?**
- **Golden Rule**: ALWAYS use `is None` / `is not None` when checking for `None`. Use `==` for comparing strings and numbers.

```python
api_key = None
if api_key is None:
    print("Missing API key!")

# Precedence order: `not` -> `and` -> `or`
# ALWAYS use parentheses when combining `and` with `or`!
is_admin = True
is_owner = False
is_active = False

# ❌ BUG: `and` runs first -> `True or (False and False)` -> True!
if is_admin or is_owner and is_active:
    pass

# ✅ CLEAR & SAFE:
if (is_admin or is_owner) and is_active:
    print("Access granted")
```

### 6.4 One-Line Conditional (Ternary) & `input()`
```python
# Syntax: <value_if_true> if <condition> else <value_if_false>
badge = "ALERT" if tokens > 10_000 else "OK"

# input() ALWAYS returns a string (`str`), so .strip() it and cast if you need numbers:
# raw_budget = input("Monthly budget ($): ").strip()
```

---

## 7. Top 10 Beginner Python Bugs & Terminal Commands

1. **Unquoted dict keys**: `{name: "Ava"}` ➔ `NameError`. Always quote keys: `{"name": "Ava"}`.
2. **Crashing on missing dict key**: `d["email"]` ➔ `KeyError`. Use `d.get("email")`.
3. **Aliasing lists/dicts**: `b = a` shares memory. Use `b = a.copy()` or `copy.deepcopy(a)`.
4. **Confusing immutable strings with mutable lists**: `.strip()` returns a new string (save it!); `.append()` edits the list in place and returns `None` (never assign it!).
5. **Writing `items.len()` instead of `len(items)`**: `len()` is a global function.
6. **Mixing `str` + `int`**: `"Cost: " + 5` raises `TypeError`. Use `f"Cost: {5}"`.
7. **Spaces passing `if text:`**: `"   "` is truthy. Always `.strip()` first.
8. **Missing parentheses with `and` / `or`**: `and` evaluates before `or`. Wrap `or` groups in `(...)`.
9. **Wrong conditional syntax**: Use `elif` (not `else if`), `and`/`or`/`not`, and don't forget the colon `:`.
10. **Misaligned indentation**: Keep every line inside a block aligned at 4 spaces.

### Terminal Commands for Day 1
```powershell
# Run a Python script:
python 01_variables_and_fstrings.py

# Run a script AND inspect variables interactively afterward:
python -i 01_variables_and_fstrings.py
```
