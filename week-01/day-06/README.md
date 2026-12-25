# 📅 AI Backend Week 1, Day 6 — Environment Secrets (`.env`) & Data Cleaning

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 6  
> **Pacing Target**: ~3 Hours (15 min read + 40 min code per hour — 100% pure Python)  
> **Goal**: Keep API keys 100% out of source code using `.env` + `python-dotenv`, and clean messy real-world HTML/JSON/text data reliably using `re` (regex) and `set()`.

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | Deliverable |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Set up `day-06\.venv` + `python-dotenv`, `.env` vs `.env.example`, `os.getenv`, masking, fail-fast checks | [01_env_and_secrets.py](./01_env_and_secrets.py) |
| **Hour 2** `(1:00 – 2:00)` | `re` regex cleaning (HTML, whitespace, phones, emails), `set()` deduplication, explicit `null` traps | [02_data_cleaning.py](./02_data_cleaning.py) |
| **Hour 3** `(2:00 – 3:00)` | **Zero-AI Capstone**: Clean, extract, normalize & deduplicate `messy_scraped_leads.json` | [03_scraped_lead_sanitizer.py](./03_scraped_lead_sanitizer.py) |

---

## 1. Keeping API Keys Safe (`.env` vs `.env.example`)

**Rule #1 of real backend security**: NEVER paste an API key (`GEMINI_API_KEY="AIza..."`) directly inside a `.py` file! Bots continuously scan GitHub and steal exposed keys in seconds.

- **`.env`** ➔ holds your real private values on your machine. **Always listed in `.gitignore`!**
- **`.env.example`** ➔ holds blank/placeholder names (safe to commit to Git so teammates know what variables the project expects).

### Setting Up `day-06\.venv` & Creating Your Local `.env`
```powershell
cd d:\AI_saasDev_learning\ai-backend\week-01\day-06
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install python-dotenv
pip freeze > requirements.txt
Copy-Item .env.example .env
```

---

## 2. Loading `.env` with `python-dotenv` & `os.getenv()`

```python
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")            # Loads key=value pairs into `os.environ`

# ⚠️ EVERY environment variable arrives as a `str` (or `None` if missing)!
model: str = os.getenv("DEMO_MODEL", "gemini-2.5-flash")
max_retries: int = int(os.getenv("DEMO_MAX_RETRIES", "3"))
debug_mode: bool = os.getenv("DEMO_DEBUG", "false").strip().lower() in ("true", "1", "yes")
```

### Fail Fast + Never Print Raw Secrets!
```python
def require_env(name: str) -> str:
    value = os.getenv(name)
    if value is None or not value.strip():
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value.strip()

def mask_secret(secret: str) -> str:
    if len(secret) <= 4:
        return "****"
    return f"****{secret[-4:]}"           # Safe for logs: "****1234"
```

---

## 3. Real-World Data Cleaning Toolkit (`re` & `set`)

### 3.1 The 4 Most Useful Regex (`import re`) Patterns
Think of `re` as smart find-and-replace for messy text (always prefix patterns with **`r"..."`** raw strings so backslashes stay clean!):

```python
import re

# 1. Strip HTML tags (`<b>`, `<p>`, `<br>`):
no_html = re.sub(r"<[^>]+>", " ", "<p>Need <b>RAG</b> bot!</p>")

# 2. Collapse ALL repeated spaces, tabs, and newlines into a single space:
clean_text = re.sub(r"\s+", " ", no_html).strip()       # "Need RAG bot!"

# 3. Keep ONLY digits (phone numbers):
digits = re.sub(r"\D", "", "+971 (50) 123-4567")        # "971501234567"

# 4. Extract email addresses from free-text notes:
emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "Mail sales@marina.ae!")
# Result: ["sales@marina.ae"]
```

### 3.2 Deduplicating with `set()` (Fast Unique Tracking!)
A **`set`** stores **only unique items** and checks `"x" in seen` almost instantaneously:
```python
seen_emails: set[str] = set()
unique_leads = []

for lead in leads:
    email = lead["email"]
    if email in seen_emails:
        continue                          # Skip duplicate!
    seen_emails.add(email)
    unique_leads.append(lead)
```

### 3.3 Guarding Against Explicit JSON `null` (`None`)
```python
raw = {"company": "Palm", "address": None}

# ❌ CRASHES with AttributeError: 'NoneType' object has no attribute 'get'
# city = raw.get("address", {}).get("city")

# ✅ SAFE: `or {}` handles BOTH missing key AND explicit `None`!
city = (raw.get("address") or {}).get("city") or "Unknown"
```

---

## 4. Top 5 Day 6 Pitfalls Checklist
1. **Committing `.env` to Git**: check `.gitignore` always lists `.env` and `.env.*`!
2. **Printing raw API keys while debugging**: always pass keys through `mask_secret(...)`.
3. **Forgetting env vars are always `str`**: `"false"` as a non-empty string is **Truthy**! Always compare `.lower() in ("true", "1", "yes")`.
4. **`raw.get("address", {}).get("city")` crashing on `"address": null`**: use `(raw.get("address") or {}).get("city")`.
5. **Forgetting `r"..."` on regex patterns** or forgetting `re.sub(...)` returns a new string.
