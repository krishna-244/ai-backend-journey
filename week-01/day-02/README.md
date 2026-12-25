# 📅 AI Backend Week 1, Day 2 — Loops, Functions, Comprehensions & `try/except`

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 2  
> **Pacing Target**: ~3 Hours (15 min read + 40 min code per hour — high signal, zero filler)  
> **Goal**: Stop repeating manual lines of code. Master `for`/`while` loops, reusable `def` functions with `return`, one-line list/dict comprehensions, and crash-proof `try/except` error handling.

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | File |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | `for` loops, `enumerate()`, `.items()`, `while` + `def` functions, `return`, default args, scope | [01_loops_and_functions.py](./01_loops_and_functions.py) |
| **Hour 2** `(1:00 – 2:00)` | List & dict comprehensions + `try / except / else / finally` error handling | [02_comprehensions_and_try_except.py](./02_comprehensions_and_try_except.py) |
| **Hour 3** `(2:00 – 3:00)` | **Zero-AI Capstone**: Reusable Batch Lead Processor (`clean_tags`, `safe_budget`, `process_lead`) | [03_batch_lead_processor.py](./03_batch_lead_processor.py) |

---

## 1. `for` Loops — Processing Collections Without Repeating Yourself

A `for` loop walks through a list, string, or dictionary **one item at a time**.

```python
raw_tags = [" rag ", "CHATBOT ", "  crm"]
cleaned_tags = []

for tag in raw_tags:                    # `tag` holds one item per turn
    cleaned_tags.append(tag.strip().lower())

print(cleaned_tags)                     # ["rag", "chatbot", "crm"]
```

### Three Super-Useful Loop Helpers
1. **`enumerate(items, start=1)`** — gives you BOTH the counter number and the item:
   ```python
   messages = ["Hello!", "How much is Pro?"]
   for number, msg in enumerate(messages, start=1):
       print(f"{number}. {msg}")        # 1. Hello!  /  2. How much is Pro?
   ```
2. **`dict.items()`** — gives you BOTH key and value while looping over a dictionary:
   ```python
   usage = {"gpt-4o-mini": 1200, "gemini-2.5-flash": 8500}
   for model, tokens in usage.items():
       print(f"{model}: {tokens:,} tokens")
   ```
3. **`range(start, stop)`** — repeats code a fixed number of times (`stop` is excluded):
   ```python
   for attempt in range(1, 4):          # Runs with attempt = 1, 2, 3
       print(f"Attempt #{attempt}")
   ```

### `while` Loops, `break` & `continue`
Use `while` when you loop **until a condition changes** (like retrying a failed API call):
```python
attempt = 0
success = False

while attempt < 3:
    attempt += 1
    if attempt == 2:                     # Imagine attempt 2 succeeded!
        success = True
        break                            # `break` exits the loop immediately
```
- `break`: stops the entire loop immediately.
- `continue`: skips the rest of *this* turn and jumps straight to the next item.

---

## 2. Functions (`def`) — Reusable Building Blocks

A function wraps logic under a name so you write it **once** and reuse it anywhere.

```python
def calculate_cost(tokens, price_per_1m=0.15):
    """Calculate USD API cost for a given token count."""
    if tokens <= 0:
        return 0.0                       # Early return! Exits function immediately
    cost = (tokens / 1_000_000) * price_per_1m
    return round(cost, 4)

# Calling the function and saving its returned value:
bill_a = calculate_cost(500_000)         # Uses default price_per_1m = 0.15 -> 0.075
bill_b = calculate_cost(500_000, 3.00)   # Overrides default -> 1.5
```

### ⚠️ Three Golden Rules of Python Functions
1. **`return` vs `print()`**:
   `print()` only shows text on screen and gives back `None`. `return` hands the actual result back to the caller so you can store it in a variable, do math on it, or test it with `assert`.
2. **Default parameters go LAST**:
   `def greet(name, role="guest"):` ✅ — `def greet(role="guest", name):` ❌ `SyntaxError`.
3. **Local Scope**:
   Variables created *inside* a function live ONLY inside that function while it runs. Always pass needed data IN via parameters and send results OUT via `return` (never rely on modifying hidden global variables!).

---

## 3. List & Dictionary Comprehensions (Clean One-Line Loops)

Whenever you build a new list or dictionary by transforming/filtering an existing collection, Python lets you write it in **one readable line**.

### List Comprehension Pattern
```python
# Formula: [ <result_expression> for <item> in <collection> if <optional_filter> ]

# Standard loop (4 lines):
clean = []
for s in "rag,  chatbot , , crm".split(","):
    if s.strip():
        clean.append(s.strip().lower())

# Exact same logic as a comprehension (1 line):
clean = [s.strip().lower() for s in "rag,  chatbot , , crm".split(",") if s.strip()]
# Result: ["rag", "chatbot", "crm"]
```

Read it left-to-right in plain English:
> "Give me `s.strip().lower()` **for** each `s` **in** `...split(',')` **if** `s.strip()` is non-empty."

### Extracting from Nested Dictionaries (Very Common in AI Backends!)
```python
messages = [
    {"role": "system", "content": "Be brief."},
    {"role": "user", "content": "Pricing?"},
    {"role": "user", "content": "Do you have an API?"},
]
user_texts = [m["content"] for m in messages if m["role"] == "user"]
# ["Pricing?", "Do you have an API?"]
```

### Dictionary Comprehension Pattern
```python
# Formula: { <key_expr>: <value_expr> for <item> in <collection> if <optional_filter> }
models = ["gpt-4o-mini", "gemini-2.5-flash"]
name_lengths = {m: len(m) for m in models}
# {"gpt-4o-mini": 11, "gemini-2.5-flash": 16}
```

> **Readability Rule**: Use a comprehension for 1 simple transform + 1 simple filter. If you need `elif` chains, multiple steps, or `try/except`, write a normal `for` loop or a helper function!

---

## 4. Crash-Proof Error Handling (`try / except / else / finally`)

Real user inputs and external AI APIs are messy (`"TBD"` instead of a number, missing keys, `0` divisors). Without `try / except`, one bad value crashes your entire server!

```python
def safe_parse_budget(raw_value):
    cleaned = raw_value.replace("$", "").replace(",", "").strip()
    if not cleaned:
        return 0
    try:
        return int(cleaned)              # Risky line: crashes on "TBD" without `try`!
    except ValueError:
        return 0                         # Runs ONLY if ValueError occurred
```

### Full Structure & Multiple Exceptions
```python
try:
    result = 100 / count
except ZeroDivisionError:
    print("Cannot divide by zero!")
except TypeError as err:
    print(f"Wrong data type: {err}")     # `as err` captures the error message!
else:
    print(f"Success: {result}")          # Runs ONLY if NO error happened in `try`
finally:
    print("Done checking.")              # Runs ALWAYS (error or no error — e.g., closing files)
```

### Which Exception Should I Catch? (Simple Mental Model)
You never have to guess — **run a bad input once in your terminal (`python -c "int('TBD')"`) and read the exact error name on the last line!** Over time, you'll spot these 6 instantly:

| Exception | Meaning | Classic Cause |
| :--- | :--- | :--- |
| **`TypeError`** | **Wrong KIND of data** (wrong type!) | `int([500])` (list instead of str/int), `"12" / 4` (dividing text), `len(42)` |
| **`ValueError`** | **Right type, BAD value inside** | `int("TBD")` (`"TBD"` IS a `str`, just not digits!), `float("free")` |
| **`KeyError`** | **Missing dictionary key** | `user["email"]` when `"email"` isn't in `user` |
| **`IndexError`** | **Position out of range in list** | `items[10]` when `items` only has 3 items |
| **`ZeroDivisionError`** | **Dividing by `0` or `0.0`** | `total_cost / 0` |
| **`AttributeError`** | **Calling a method that doesn't exist on that object** | `None.strip()` (variable was `None`, not a string!) |

> **Memory Trick (`ValueError` vs `TypeError`)**:
> - Wrong **type** (passed a `list` or `None` instead of `str`/`int`) ➔ **`TypeError`**
> - Right **type** (passed a `str`), bad **text/content** (`"abc"`) ➔ **`ValueError`**

### ⚠️ Golden Rules for `try / except`
1. **Wrap ONLY the risky line(s)** inside `try:` — never put 50 lines in one `try:` block.
2. **Catch SPECIFIC exceptions** (`ValueError`, `KeyError`, `TypeError`, `ZeroDivisionError`), NEVER bare `except:` (bare `except:` hides typos and real bugs!).
3. **Prefer prevention first, `try` second**: Use `d.get("key", 0)` for optional dict keys rather than catching `KeyError` everywhere. Use `try/except ValueError` when parsing unpredictable text into numbers (`int(...)` / `float(...)`).

---

## 5. Common Day 2 Pitfalls Checklist
- **Forgetting `return`**: Function prints a value and returns `None` ➔ `TypeError` when you do math with the result.
- **Shadowing/mutating a list while looping**: Build a new list (or comprehension) instead of removing items from the same list you are looping over.
- **Over-complex comprehension**: If you can't read a comprehension aloud in 2 seconds, expand it into a regular `for` loop.
- **Bare `except:`**: Always name the exact error type (`except ValueError:`).
