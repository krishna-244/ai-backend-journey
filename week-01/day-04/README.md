# 📅 AI Backend Week 1, Day 4 — Type Hints, File I/O & Virtual Environments (`venv`)

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 4  
> **Pacing Target**: ~3 Hours (15 min read + 40 min code per hour — 100% pure Python)  
> **Goal**: Label your code cleanly with Python type hints, safely read & write text/JSON/CSV files with `pathlib` and `encoding="utf-8"`, and isolate project packages using `venv`.

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | Deliverable |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Type hints, `pathlib.Path`, reading/writing text files, `FileNotFoundError` | [01_type_hints_and_text_io.py](./01_type_hints_and_text_io.py) |
| **Hour 2** `(1:00 – 2:00)` | JSON (`load`/`dump`/`loads`/`dumps`), CSV (`DictReader`/`DictWriter`) + live `venv` terminal lab | [02_json_and_csv_io.py](./02_json_and_csv_io.py) |
| **Hour 3** `(2:00 – 3:00)` | **Zero-AI Capstone**: Read CSV + prompt `.txt` ➔ clean & classify ➔ export JSON & hot CSV | [03_file_lead_pipeline.py](./03_file_lead_pipeline.py) |

---

## 1. Python Type Hints (Clear Labels for Humans, Editors & FastAPI)

Type hints tell **you, your editor, Pydantic, and FastAPI** what kind of data each variable, parameter, and return value expects:

```python
# Variable hints:
model_name: str = "gemini-2.5-flash"
max_tokens: int = 1000
temperature: float = 0.2
is_live: bool = True
tags: list[str] = ["rag", "chatbot"]
rates: dict[str, float] = {"gemini-2.5-flash": 0.15}
fallback: str | None = None              # Can be a str OR None!

# Function hints (parameter types + `-> return_type`):
def estimate_cost(tokens: int, price_per_1m: float = 0.15) -> float:
    return round((tokens / 1_000_000) * price_per_1m, 4)

def log_message(text: str) -> None:      # Use `-> None` when a function returns nothing!
    print(text)
```

> **Crucial Fact**: Python itself **does NOT block wrong types at runtime** just because you wrote a type hint! `estimate_cost("oops")` will still run until `"oops" / 1_000_000` throws a `TypeError`. Type hints exist for **readability, autocomplete, catching mistakes early in VS Code, and powering Pydantic/FastAPI validation** in Weeks 2 & 5!

---

## 2. Safe File Paths with `pathlib.Path`

If you write `open("data/sample_leads.csv")`, Python crashes with `FileNotFoundError` whenever your terminal is in a different folder!

Always anchor paths to **the script's own folder** using `Path(__file__).parent`:
```python
from pathlib import Path

BASE_DIR = Path(__file__).parent               # Folder containing THIS .py file
DATA_DIR = BASE_DIR / "data"                   # Clean cross-platform path joining!
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)                # Creates folder safely if missing
```

---

## 3. Reading & Writing Files (`with open(...)` + `encoding="utf-8"`)

**Golden Rules for File I/O in Python:**
1. **Always use `with open(...) as f:`** — automatically closes the file even if an error happens halfway through.
2. **Always pass `encoding="utf-8"`** — prevents Windows encoding crashes on emojis, Arabic text, or currency symbols.

### 3.1 Text Files (`.txt`)
| Mode | Meaning |
| :--- | :--- |
| `"r"` | Read existing file (crashes with `FileNotFoundError` if missing). |
| `"w"` | **Create or overwrite** entire file from scratch. |
| `"a"` | **Append** new text to the end (great for logs!). |

```python
with open(DATA_DIR / "system_prompt.txt", "r", encoding="utf-8") as f:
    prompt_text = f.read().strip()

with open(OUTPUT_DIR / "run_log.txt", "a", encoding="utf-8") as f:
    f.write("Processed 6 leads.\n")
```

### 3.2 JSON Files (`.json`) — Native Format of AI APIs
Notice the difference between **`load`/`dump`** (files) and **`loads`/`dumps`** (`s` = **string**!):

```python
import json

# Read JSON file -> Python dict/list:
with open(DATA_DIR / "agent_config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

# Save Python dict/list -> pretty JSON file:
with open(OUTPUT_DIR / "updated_config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)             # `indent=2` makes it human-readable!

# Parse JSON text string safely (e.g., messy LLM response!):
try:
    parsed = json.loads('{"score": 9}')
except json.JSONDecodeError:
    parsed = {}
```

### 3.3 CSV Files (`.csv`) — Client Spreadsheets
Always pass **`newline=""`** when opening CSV files on Windows so Python doesn't insert blank extra lines!

```python
import csv

# Reading rows as dictionaries (uses row 1 headers as keys!):
with open(DATA_DIR / "sample_leads.csv", "r", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

# Writing dictionaries back to CSV:
fields = ["company", "tier", "budget"]
with open(OUTPUT_DIR / "export.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()                       # Writes column names on row 1
    writer.writerows([{"company": "Acme", "tier": "HOT", "budget": 3500}])
```

---

## 4. Virtual Environments (`venv`) & `requirements.txt`

Without `venv`, every `pip install` drops packages into one global Python folder. When Project A needs package `v1.0` and Project B needs `v2.0`, one breaks!  
A **`venv`** creates a clean, private `.venv` folder **just for one project**.

### Windows PowerShell Commands
```powershell
# 1. Create an isolated environment named `.venv`:
python -m venv .venv

# 2. Activate it (you'll see `(.venv)` appear before your prompt!):
.\.venv\Scripts\Activate.ps1

# 3. Check which Python is active:
python -c "import sys; print(sys.prefix)"

# 4. List installed packages & save them for teammates/deployment:
pip list
pip freeze > requirements.txt

# 5. Recreate the exact same packages on another machine:
pip install -r requirements.txt

# 6. Leave the virtual environment when finished:
deactivate
```

> **Windows Tip**: If PowerShell blocks `Activate.ps1`, you can run `.venv\Scripts\python.exe your_script.py` and `.venv\Scripts\pip.exe install ...` directly without changing any system policy!  
> **Git Rule**: Never commit `.venv/` to Git (keep it inside `.gitignore`) — commit `requirements.txt` instead!

---

## 5. Top 5 Day 4 Pitfalls Checklist
1. **Hardcoding `"data/file.csv"` without `Path(__file__).parent`** ➔ crashes when run from a parent directory.
2. **Forgetting `encoding="utf-8"` on Windows** ➔ `UnicodeDecodeError` on emojis/accents/non-English text.
3. **Forgetting `newline=""` on CSV writes** ➔ ugly extra blank row between every record on Windows.
4. **Confusing `json.load()` (file) with `json.loads()` (string)** (`s` = **string**!).
5. **Assuming type hints block wrong values at runtime** — they don't! Still validate messy inputs cleanly.
