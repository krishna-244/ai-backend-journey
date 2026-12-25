# ==============================================================================
# 📅 AI Backend W1, Day 4 — Hour 1 Practice: Type Hints & Text File I/O
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often (from ANY folder!):
#       python ai-backend\week-01\day-04\01_type_hints_and_text_io.py
# 3. Uncomment each `# VERIFY:` block as you solve its drill and SAVE first!
# ==============================================================================

from pathlib import Path

BASE_DIR: Path = Path(__file__).parent
DATA_DIR: Path = BASE_DIR / "data"
OUTPUT_DIR: Path = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

print("--- Starting Day 4 / Hour 1 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Variable & Function Type Hints
# ------------------------------------------------------------------------------
# Task:
# 1. Add clear Python type hints to these variables (keep the exact names & values):
#    - `provider` -> "gemini" (`str`)
#    - `retry_limit` -> 3 (`int`)
#    - `timeout_sec` -> 12.5 (`float`)
#    - `models` -> ["gemini-2.5-flash", "gpt-4o-mini"] (`list[str]`)
#    - `token_prices` -> {"gemini-2.5-flash": 0.075, "gpt-4o-mini": 0.15} (`dict[str, float]`)
# 2. Write a type-hinted function `calculate_cost(tokens: int, rate_per_1m: float = 0.15) -> float`
#    returning `round((tokens / 1_000_000) * rate_per_1m, 4)` (or `0.0` if `tokens <= 0`).
#
# YOUR CODE HERE:
provider: str = "gemini"
retry_limit: int = 3
timeout_sec: float = 12.5
models:list[str] = ["gemini-2.5-flash", "gpt-4o-mini"]
token_prices: dict[str,float] = {"gemini-2.5-flash": 0.075, "gpt-4o-mini": 0.15}

def calculate_cost(tokens: int, rate_per_1m: float = 0.15) -> float:
    if tokens <=0:
        return 0.0
    return round((tokens/1_000_000)*rate_per_1m, 4)
    


# VERIFY Drill 1:
assert provider == "gemini" and retry_limit == 3 and timeout_sec == 12.5
assert calculate_cost(1_000_000) == 0.15
assert calculate_cost(500_000, 0.075) == 0.0375
assert calculate_cost(-10) == 0.0
assert calculate_cost.__annotations__["tokens"] is int
assert calculate_cost.__annotations__["return"] is float


# ------------------------------------------------------------------------------
# DRILL 2: Optional Type Hint (`str | None`)
# ------------------------------------------------------------------------------
# Task:
# Write a typed function `clean_email(raw_email: str | None) -> str | None`:
# - If `raw_email is None`: return `None`.
# - Clean with `.strip().lower()`.
# - If empty OR `"@"` not in cleaned OR `"."` not in cleaned: return `None`.
# - Otherwise return the cleaned email string.
#
# YOUR CODE HERE:
def clean_email(raw_email: str | None) -> str|None:

    if raw_email is None:
        return None
    
    cleaned = raw_email.strip().lower()

    if not cleaned or not "@" in cleaned or not "." in cleaned:
        return None
    
    return cleaned


# VERIFY Drill 2:
assert clean_email("  CEO@Acme.AE ") == "ceo@acme.ae"
assert clean_email("not-an-email") is None
assert clean_email("   ") is None
assert clean_email(None) is None
assert "return" in clean_email.__annotations__


# ------------------------------------------------------------------------------
# DRILL 3: Type Hints Inside a Class (`TokenCounter`)
# ------------------------------------------------------------------------------
# Task:
# Create class `TokenCounter`:
# - `__init__(self, client_name: str, limit: int = 10_000) -> None`:
#     Saves `self.client_name`, `self.limit`, and `self.used: int = 0`.
# - `add(self, amount: int) -> None`:
#     If `amount > 0`, adds `amount` to `self.used`.
# - `is_over_limit(self) -> bool`:
#     Returns `True` if `self.used > self.limit`, else `False`.
#
# YOUR CODE HERE:
class TokenCounter:
    def __init__(self, client_name: str, limit: int = 10_000) -> None:
        self.client_name = client_name
        self.limit = limit
        self.used: int = 0
    def add (self, amount:int) -> None:
        if amount > 0:
            self.used += amount
            return self.used 

    def is_over_limit(self) -> bool:
        if self.used > self.limit :
            return True
        else:
            return False
        

# VERIFY Drill 3:
tc = TokenCounter("Dubai Hills", limit=1000)
tc.add(600)
assert tc.is_over_limit() is False
tc.add(500)
assert tc.is_over_limit() is True
assert tc.add.__annotations__["return"] is None


# ------------------------------------------------------------------------------
# DRILL 4: Reading a Text File Safely (`pathlib.Path` + `with open`)
# ------------------------------------------------------------------------------
# Task:
# Read `DATA_DIR / "system_prompt.txt"` using `with open(..., "r", encoding="utf-8") as f:`.
# Strip trailing whitespace/newlines and store in `system_prompt: str`.
# Also store `line_count: int` (number of lines using `system_prompt.splitlines()`).
#
# YOUR CODE HERE:
with open(DATA_DIR / "system_prompt.txt", "r", encoding="utf-8") as f:
    system_prompt: str = f.read().strip()

line_count: int = len(system_prompt.splitlines())

print("Dubai" in system_prompt)
print(line_count)

# VERIFY Drill 4:
assert "Dubai" in system_prompt
assert line_count == 3



# ------------------------------------------------------------------------------
# DRILL 5: Writing & Appending Text Logs (`"w"` then `"a"`)
# ------------------------------------------------------------------------------
# Task:
# Target file: `log_file = OUTPUT_DIR / "run_log.txt"`
# 1. Open `log_file` in write mode (`"w"`, `encoding="utf-8"`) and write:
#    `"START: Pipeline initialized\n"`
# 2. Open `log_file` again in append mode (`"a"`, `encoding="utf-8"`) and write:
#    `"DONE: 6 leads processed\n"`
# 3. Read the entire file back into `log_contents` using `with open(..., "r", ...)`.
#
# YOUR CODE HERE:
log_file = OUTPUT_DIR / "run_log.txt"
with open(log_file, "w", encoding = "utf-8" ) as f:
    f.write("START: Pipeline initialized\n")

with open(log_file, "a", encoding="utf-8" ) as f:
    f.write("DONE: 6 leads processed\n")

with open(log_file, "r", encoding="utf-8") as f:
    log_contents = f.read()

print(log_contents)
# VERIFY Drill 5:
assert log_file.exists() is True
assert log_contents == "START: Pipeline initialized\nDONE: 6 leads processed\n"


# ------------------------------------------------------------------------------
# DRILL 6: Safe File Reader Handling `FileNotFoundError`
# ------------------------------------------------------------------------------
# Task:
# Write a function `read_text_safe(file_path: Path) -> str`:
# - Inside `try:`, open `file_path` (`"r"`, `encoding="utf-8"`) and return `f.read().strip()`.
# - Catch `except FileNotFoundError:` and return `""` instead of crashing!
#
# YOUR CODE HERE:

def read_text_safe(file_path: Path) -> str:
    try:
        with open(file_path, "r", encoding= "utf-8") as f:
            return f.read().strip()

    except FileNotFoundError:
        return ""


# VERIFY Drill 6:
assert "Dubai" in read_text_safe(DATA_DIR / "system_prompt.txt")
assert read_text_safe(DATA_DIR / "does_not_exist.txt") == ""


print("--- Day 4 / Hour 1 script finished! ---")
