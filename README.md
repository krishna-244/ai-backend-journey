# AI Backend & Automation Engineering

Production-focused Python AI backend builds — progressing from pure Python core fundamentals and async HTTP pipelines to LLM APIs, Pydantic structured outputs, RAG (ChromaDB + Supabase `pgvector`), LangChain, CrewAI multi-agent systems, FastAPI webhooks, and Docker deployment.

## Tech Stack
`Python 3.14` · `asyncio` · `httpx` · `Pydantic v2` · `Gemini & OpenAI APIs` · `ChromaDB` · `LlamaIndex` · `LangChain` · `CrewAI` · `FastAPI` · `Streamlit` · `PostgreSQL / pgvector` · `Docker`

---

## Completed Builds

### Week 1 — Python Core & Production Foundations
| Day | Focus | Project / Deliverable |
| :--- | :--- | :--- |
| **Day 1** | Core syntax, memory references, f-strings, lists, dicts & conditionals | [CLI Lead Triage](./week-01/day-01) |
| **Day 2** | Loops, functions, comprehensions & `try/except` error handling | [Batch AI Lead Processor](./week-01/day-02) |
| **Day 3** | OOP (`__init__`, `self`, dunder methods, inheritance & `super()`) | [ConversationManager & Windowed Memory](./week-01/day-03) |
| **Day 4** | Type hints, `pathlib`, JSON/CSV/text file I/O & `venv` | [File-Driven Lead Pipeline](./week-01/day-04) |
| **Day 5** | Async Python (`asyncio`, `gather`, `Semaphore`) & `httpx` | [Parallel Live API Lead Enricher](./week-01/day-05) |
| **Day 6** | `.env` secrets (`python-dotenv`), regex (`re`) & `set()` deduplication | [Scraped Lead Sanitizer](./week-01/day-06) |
| **Day 7** | **Week 1 Capstone** — Modular CLI (`argparse`, `.env`, OOP, CSV/JSON) | [CLI Business Lead Processor](./week-01/day-07) |

---

## Featured Project: CLI Business Lead Processor (`week-01/day-07`)
Multi-file Python CLI (`cleaners.py`, `models.py`, `main.py`, `test_project.py`) that ingests messy real estate CSV leads, strips HTML, normalizes phones/budgets (`"2.5k"`, `"AED 1,800"`), recovers emails from notes, deduplicates via `set()`, classifies tiers from `.env` thresholds, filters with `--min-budget`, and exports structured JSON + HOT CSV reports.

```powershell
cd week-01/day-07
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python main.py --min-budget 1000
python test_project.py
```

**Sample result on 10 messy rows**: `10 raw → 7 valid leads (2 duplicates, 1 invalid removed) · 3 HOT · $15,900 pipeline`
