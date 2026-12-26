# 📅 AI Backend Week 2, Day 1 — Live LLM API Calls (Gemini Free Tier + OpenAI SDK)

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 2, Day 1  
> **Pacing Target**: ~3 Hours (100% pure Python — uses your Week 1 `.venv`, `.env`, dicts, OOP, `try/except`, and JSON!)  
> **Goal**: Understand tokens, system instructions, temperature, and `max_output_tokens` — and make real live LLM calls using **both** the native `google-genai` SDK and the standard `openai` SDK (for `$0` on Gemini Free Tier!).

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | Deliverable |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Tokens, system prompts, temperature, setup `.venv` + `.env` + free Gemini key, native `google-genai` SDK | [01_gemini_basics.py](./01_gemini_basics.py) |
| **Hour 2** `(1:00 – 2:00)` | OpenAI SDK via Gemini's compatibility URL, `messages` list anatomy, unified `ask_llm()` helper | [02_openai_sdk_and_switching.py](./02_openai_sdk_and_switching.py) |
| **Hour 3** `(2:00 – 3:00)` | **Zero-AI Capstone**: Upgrade Week 1's `ConversationManager` into a **live interactive AI CLI** + GitHub push | [03_live_ai_chat_cli.py](./03_live_ai_chat_cli.py) |

---

## 1. How LLMs Actually Work (Plain English Mental Model)

An LLM is **not** a database searching for facts — it is a **next-token predictor**.
1. **Tokens (Not Words!)**: Text is chopped into chunks called **tokens** (~4 English characters ≈ 1 token; `"AI backend"` ≈ 2–3 tokens). You are billed per **input token** (what you send) + **output token** (what the model generates).
2. **Stateless APIs (Crucial!)**: Every single API call forgets everything from before! The only reason a chatbot "remembers" your conversation is because **your Python code sends the previous `messages` list back on every turn**! *(That's why we built `ConversationManager` in Week 1 Day 3!)*
3. **Key Control Knobs**:
   - **`system_instruction` / `"system"` role**: Sets the AI's role, tone, boundaries, and rules for the whole request.
   - **`temperature` (`0.0` – `2.0`)**: Controls randomness.
     - `0.0` – `0.2`: focused, repeatable, best for classification, extraction, JSON, and business support.
     - `0.7`: balanced default for natural replies.
     - `1.0`+: creative brainstorming (more varied, higher risk of drifting!).
   - **`max_output_tokens`**: Hard ceiling on how long the reply can be (protects your budget and latency!).

---

## 2. Setup (`week-02/day-01/.venv` + Free Gemini API Key)

1. Get a free `$0` API key at **Google AI Studio**: https://aistudio.google.com/apikey
2. Run in PowerShell:
```powershell
cd d:\AI_saasDev_learning\ai-backend\week-02\day-01
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install google-genai openai python-dotenv
pip freeze > requirements.txt
Copy-Item .env.example .env
```
3. Open `.env` and paste your real key next to `GEMINI_API_KEY=...` (never commit `.env`!).

---

## 3. Native Google GenAI SDK (`google-genai`)

```python
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Picks up GEMINI_API_KEY from environment automatically!
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="What is RAG in one sentence?",
    config=types.GenerateContentConfig(
        system_instruction="You are a concise AI backend tutor.",
        temperature=0.2,
        max_output_tokens=150,
    ),
)

print(response.text)
print(response.usage_metadata.prompt_token_count)
print(response.usage_metadata.candidates_token_count)
print(response.usage_metadata.total_token_count)
```

---

## 4. Official `openai` SDK (Pointed at Gemini Free Tier!)

The `openai` SDK is the industry-standard chat format (`messages=[{"role": ..., "content": ...}]`). Point `base_url` at Google's OpenAI-compatible endpoint to run it **free with your Gemini key**:

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    temperature=0.2,
    messages=[
        {"role": "system", "content": "You are a Dubai real estate assistant."},
        {"role": "user", "content": "Draft a 1-sentence welcome for a villa buyer."},
    ],
)

print(response.choices[0].message.content)
print(response.usage.prompt_tokens)
print(response.usage.completion_tokens)
print(response.usage.total_tokens)
```

### Side-by-Side Token Field Mapping
| Meaning | `google-genai` SDK | `openai` SDK |
| :--- | :--- | :--- |
| Reply text | `response.text` | `response.choices[0].message.content` |
| Input tokens | `response.usage_metadata.prompt_token_count` | `response.usage.prompt_tokens` |
| Output tokens | `response.usage_metadata.candidates_token_count` | `response.usage.completion_tokens` |
| Total tokens | `response.usage_metadata.total_token_count` | `response.usage.total_tokens` |

---

## 5. Top 5 Day 1 Traps
1. **Using the old deprecated `google-generativeai` package**: always install & import `google-genai` (`from google import genai`).
2. **Expecting the LLM API to remember the previous call**: APIs are stateless — send the whole `messages` list each turn!
3. **Leaving `temperature=1.0` for lead scoring / JSON extraction**: always use `0.0`–`0.2` for reliable business outputs.
4. **Hardcoding `GEMINI_API_KEY` or pushing `.env`**: always load from `.env` and double-check `git status`.
5. **Forgetting `try/except` around live API calls**: free-tier rate limits (`429`) and transient network errors happen — handle them cleanly!
