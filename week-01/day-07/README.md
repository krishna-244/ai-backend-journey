# 🛠️ AI Backend Week 1, Day 7 — Capstone Project: CLI Business Lead Processor

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 7  
> **Target Time**: ~3 Hours (Zero-AI Independent Build — use ONLY this README, past Days 1–6 READMEs, and terminal errors!)  
> **Goal**: Build a **multi-file, real-world Python CLI tool** that reads a messy business lead CSV, loads thresholds from `.env`, cleans/validates/deduplicates leads with OOP + regex + `try/except`, optionally filters by `--min-budget`, and writes structured JSON + HOT CSV exports!

---

## 🏗️ Project Architecture (Multi-File Like Real Backends!)

```text
day-07/
├── .env.example          # Threshold & model config template (copy to .env)
├── data/
│   └── dubai_leads.csv   # 10 messy Dubai real estate agency leads
├── cleaners.py           # Module 1: Pure cleaning functions (HTML, phone, email, budget, services)
├── models.py             # Module 2: OOP `Lead` class + `LeadPipeline` class (tier logic, dedupe, export dicts)
├── main.py               # Module 3: `argparse` CLI + `.env` loader + CSV read + JSON/CSV write + summary report
└── test_project.py       # Automated self-check script to verify all 3 modules!
```

### How Python Imports Your Own Modules
When files sit in the same folder (`day-07/`), `main.py` can import your own functions and classes directly:
```python
from cleaners import clean_html_text, normalize_phone, extract_first_email, parse_smart_budget, clean_services
from models import Lead, LeadPipeline
```
*(Always wrap executable script startup code in `if __name__ == "__main__":` so importing a file never runs it accidentally!)*

---

## 🧰 One New Standard-Library Tool: `argparse` (5-Minute Guide)

`argparse` lets users pass options straight from the terminal (zero installs needed!):

```python
import argparse

parser = argparse.ArgumentParser(description="Clean, score, and export business leads.")
parser.add_argument("--input", default="data/dubai_leads.csv", help="Path to input CSV")
parser.add_argument("--output-json", default="output/leads_report.json", help="Path to output JSON")
parser.add_argument("--output-csv", default="output/hot_leads.csv", help="Path to HOT CSV export")
parser.add_argument("--min-budget", type=int, default=None, help="Filter out leads below this budget")

args = parser.parse_args()
# Use args.input, args.output_json, args.output_csv, args.min_budget!
```

**How you run it:**
```powershell
# Default run (all leads):
python main.py

# Filtered run (keep only leads with budget >= 1000):
python main.py --min-budget 1000
```

---

## ⏱️ Recommended 3-Hour Build Plan

| Time Block | Build Step | Check |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Setup `.venv` (`python-dotenv`) + copy `.env.example` ➔ `.env` + build **[cleaners.py](./cleaners.py)** | Uncomment Step 1 tests in `test_project.py` |
| **Hour 2** `(1:00 – 2:00)` | Build **[models.py](./models.py)** (`Lead` class + `LeadPipeline` class) | Uncomment Step 2 tests in `test_project.py` |
| **Hour 3** `(2:00 – 3:00)` | Build **[main.py](./main.py)** (`argparse` + `.env` + CSV read + JSON/CSV write + summary table) + test `--min-budget 1000`! | Uncomment Step 3 tests in `test_project.py` |

### Environment Setup (PowerShell)
```powershell
cd d:\AI_saasDev_learning\ai-backend\week-01\day-07
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install python-dotenv
pip freeze > requirements.txt
Copy-Item .env.example .env
```

---

## ✅ Bonus Stretch Challenge (Optional — If You Finish Early!)
Add an optional `--enrich` flag (`action="store_true"` in `argparse`) that runs an `async def enrich_leads(...)` check using `httpx` + `asyncio.Semaphore(3)` (e.g., classifying each lead's email domain as `"corporate"` vs `"free_provider"` or simulating an async CRM webhook lookup) before saving the JSON report!
