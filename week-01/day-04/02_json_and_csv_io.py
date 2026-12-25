# ==============================================================================
# 📅 AI Backend W1, Day 4 — Hour 2 Practice: JSON & CSV File I/O
# ==============================================================================
# INSTRUCTIONS (Target: ~35 mins coding + ~10 mins venv terminal lab):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python ai-backend\week-01\day-04\02_json_and_csv_io.py
# 3. Uncomment each `# VERIFY:` block as you solve its drill and SAVE first!
# ==============================================================================

import csv
import json
from pathlib import Path

BASE_DIR: Path = Path(__file__).parent
DATA_DIR: Path = BASE_DIR / "data"
OUTPUT_DIR: Path = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

print("--- Starting Day 4 / Hour 2 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Reading a JSON File (`json.load`)
# ------------------------------------------------------------------------------
# Task:
# Open `DATA_DIR / "agent_config.json"` with `encoding="utf-8"` and load it
# into `config` using `json.load(f)`.
#
# YOUR CODE HERE:

with open(DATA_DIR/ "agent_config.json", "r", encoding="utf-8", newline="") as f:
    config = json.load(f)

print(isinstance(config, dict))
print(config["model"])
print(config["temperature"])
# VERIFY Drill 1:
assert isinstance(config, dict)
assert config["model"] == "gemini-2.5-flash"
assert config["temperature"] == 0.7


# ------------------------------------------------------------------------------
# DRILL 2: Updating & Writing Pretty JSON (`json.dump(..., indent=2)`)
# ------------------------------------------------------------------------------
# Task:
# 1. Make a copy: `updated_config = config.copy()`.
# 2. Set `"temperature"` to `0.2` and add `"max_retries": 3`.
# 3. Save `updated_config` to `OUTPUT_DIR / "updated_config.json"` with `indent=2`.
# 4. Read that saved file back into `reloaded_config` using `json.load(f)`.
#
# YOUR CODE HERE:
updated_config  = config.copy()
updated_config["temperature"] = 0.2
updated_config["max_retries"] = 3

out_file = OUTPUT_DIR / "updated_config.json" 
with open(out_file, "w", encoding="utf-8") as f:
    json.dump(updated_config, f, indent= 2)
with open(out_file, "r", encoding="utf-8") as f:
    reloaded_config = json.load(f)

print(config["temperature"])
print(reloaded_config["temperature"])
print(reloaded_config["max_retries"])
# VERIFY Drill 2:
assert config["temperature"] == 0.7             # Original stayed untouched!
assert reloaded_config["temperature"] == 0.2
assert reloaded_config["max_retries"] == 3


# ------------------------------------------------------------------------------
# DRILL 3: Parsing Raw JSON Strings Safely (`json.loads` + `JSONDecodeError`)
# ------------------------------------------------------------------------------
# Imagine an LLM returns messy/broken text instead of valid JSON!
# Task:
# Write a function `parse_json_safe(raw_text: str) -> dict`:
# - Inside `try:`, parse `data = json.loads(raw_text)`.
#   - If `isinstance(data, dict)`, return `data`, else return `{}`.
# - Catch `except json.JSONDecodeError:` and return `{}`!
#
# YOUR CODE HERE:
def parse_json_safe(raw_text: str) -> dict:
    try:
        data = json.loads(raw_text)
        if isinstance(data, dict):
            return data
        else:
            return{}

    except json.JSONDecodeError:
        return {}

# VERIFY Drill 3:
assert parse_json_safe('{"score": 9, "hot": true}') == {"score": 9, "hot": True}
assert parse_json_safe("Sorry, I cannot output JSON.") == {}
assert parse_json_safe('["not", "a", "dict"]') == {}


# ------------------------------------------------------------------------------
# DRILL 4: Reading a CSV File into Dictionaries (`csv.DictReader`)
# ------------------------------------------------------------------------------
# Task:
# Open `DATA_DIR / "sample_leads.csv"` with `encoding="utf-8"` and `newline=""`.
# Read all rows into a list of dicts named `raw_leads` using `list(csv.DictReader(f))`.
#
# YOUR CODE HERE:
with open(DATA_DIR/ "sample_leads.csv", "r", encoding="utf-8", newline="") as f:
    raw_leads = list(csv.DictReader(f))

print(len(raw_leads))
print(isinstance(raw_leads[0], dict))
print(raw_leads[0]["email"])
# VERIFY Drill 4:
assert len(raw_leads) == 6
assert isinstance(raw_leads[0], dict)
assert raw_leads[0]["email"] == "ahmed@hills.ae"
assert raw_leads[0]["budget"] == "$3,500"


# ------------------------------------------------------------------------------
# DRILL 5: Writing Filtered CSV Safely (`csv.DictWriter` + `newline=""`)
# ------------------------------------------------------------------------------
# Task:
# Filter `raw_leads` to keep only rows where `row["urgent"].strip().lower() == "yes"`.
# Write those urgent rows to `OUTPUT_DIR / "urgent_leads.csv"` with:
# - `fieldnames = ["company", "email", "budget", "services", "urgent"]`
# - `newline=""` and `encoding="utf-8"`
# - Call `writer.writeheader()` and `writer.writerows(urgent_rows)`.
# Then read `urgent_leads.csv` back into `reloaded_urgent` with `csv.DictReader`.
#
# YOUR CODE HERE:

urgent_rows = [row for row in raw_leads if row["urgent"].strip().lower() == "yes" ]

urgent_leads = OUTPUT_DIR / "urgent_leads.csv"
fieldnames = ["company", "email", "budget", "services", "urgent"]
with open (urgent_leads, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)  
    writer.writeheader()
    writer.writerows(urgent_rows)

with open(urgent_leads, "r", encoding="utf-8", newline="") as f:
    reloaded_urgent = list(csv.DictReader(f))
# VERIFY Drill 5:
assert (OUTPUT_DIR / "urgent_leads.csv").exists() is True
assert len(reloaded_urgent) == 2
assert reloaded_urgent[0]["email"] == "ahmed@hills.ae"


# ------------------------------------------------------------------------------
# DRILL 6: Persist & Reload Chat Messages as JSON
# ------------------------------------------------------------------------------
# Every real chatbot saves conversation history to disk or a database so chats
# survive script restarts!
sample_messages = [
    {"role": "system", "content": "Be concise."},
    {"role": "user", "content": "Do you have 3-bed villas in Dubai Hills?"},
    {"role": "assistant", "content": "Yes! Let me share available options."},
]
# Task:
# 1. Write `save_chat(messages: list[dict], file_path: Path) -> None` using `json.dump(..., indent=2)`.
# 2. Write `load_chat(file_path: Path) -> list[dict]` that returns `json.load(f)`
#    — and returns `[]` safely if `FileNotFoundError` or `json.JSONDecodeError` occurs!
#
# YOUR CODE HERE:
def save_chat(messages: list[dict], file_path: Path) -> None :
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)

def load_chat(file_path: Path) -> list[dict]:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    except (FileNotFoundError, json.JSONDecodeError):
        return []

# VERIFY Drill 6:
chat_file = OUTPUT_DIR / "chat_backup.json"
save_chat(sample_messages, chat_file)
assert load_chat(chat_file) == sample_messages
assert load_chat(OUTPUT_DIR / "missing_chat.json") == []


print("--- Day 4 / Hour 2 script finished! ---")
