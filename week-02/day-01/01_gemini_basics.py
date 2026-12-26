# ==============================================================================
# 📅 AI Backend W2, Day 1 — Hour 1 Practice: Live Gemini API Calls (`google-genai`)
# ==============================================================================
# FIRST (PowerShell):
#   cd d:\AI_saasDev_learning\ai-backend\week-02\day-01
#   python -m venv .venv
#   .\.venv\Scripts\Activate.ps1
#   pip install google-genai openai python-dotenv
#   pip freeze > requirements.txt
#   Copy-Item .env.example .env    # Then paste your free GEMINI_API_KEY!
#
# THEN run:
#   python 01_gemini_basics.py
# ==============================================================================

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env", override=True)

MODEL = os.getenv("DEFAULT_MODEL", "gemini-3.8-flash")

print("--- Starting Week 2 / Day 1 / Hour 1 ---")

# ------------------------------------------------------------------------------
# DRILL 1: Safe API Key Loader + Masked Print (Reusing Week 1 Day 6!)
# ------------------------------------------------------------------------------
# Task:
# 1. Load `api_key = os.getenv("GEMINI_API_KEY")`.
# 2. If `api_key is None` or blank or still `"your_gemini_api_key_here"`:
#    raise `RuntimeError("Please set a real GEMINI_API_KEY in week-02/day-01/.env!")`.
# 3. Print a masked version (last 4 chars only, e.g. `****abcd`).
# 4. Create `client = genai.Client(api_key=api_key)`.
#
# YOUR CODE HERE:
api_key = os.getenv("GEMINI_API_KEY")

if api_key is None or not api_key.strip() or api_key.strip() == "your_gemini_api_key_here" :
    raise RuntimeError("Please set a real GEMINI_API_KEY in week-02/day-01/.env!")

masked = f"{'*'*(len(api_key)-4)}{api_key[-4:]}"
print(masked)
client = genai.Client(api_key=api_key)
# ------------------------------------------------------------------------------
# DRILL 2: Your First Live LLM Call
# ------------------------------------------------------------------------------
# Task:
# Call `client.models.generate_content(model=MODEL, contents="...")` asking:
#   "Explain why fast reply times matter in Dubai real estate in 2 short sentences."
# Print `response.text`.
#
# YOUR CODE HERE:
response = client.models.generate_content(model = MODEL, 
                                         contents="Explain why fast reply times matter in Dubai real estate in 2 short sentences.")
print(response.text)
# ------------------------------------------------------------------------------
# DRILL 3: System Instruction Experiment (Same Prompt, Two Different Personas!)
# ------------------------------------------------------------------------------
# Task:
# Write a helper function `ask_with_persona(prompt: str, system_prompt: str, temperature: float = 0.2) -> str`:
#   - Uses `types.GenerateContentConfig(system_instruction=system_prompt, temperature=temperature, max_output_tokens=150)`
#   - Returns `(response.text or "").strip()`
#
# Call it TWICE with the exact same `prompt = "A client asks: What is your lowest price?"`:
#   1. `system_prompt` = luxury concierge (warm, premium, protects value)
#   2. `system_prompt` = ultra-brief robotic SMS assistant (max 12 words, direct)
# Print both replies and compare how `system_instruction` completely changes behavior!
#
# YOUR CODE HERE:
def ask_with_persona(prompt: str, system_prompt: str, temperature: float = 0.2) -> str:
    config = types.GenerateContentConfig(system_instruction = system_prompt, temperature = temperature, max_output_tokens = 150)
    response = client.models.generate_content(
        model=MODEL, contents=prompt, config=config
    )
    return (response.text or "").strip()

prompt = "A client asks: What is your lowest price?"

premium_output = ask_with_persona(prompt = prompt, 
                 system_prompt=("You are a luxury real estate concierge. Be warm, premium, and"
                                " protect the property's value without immediately discounting."),
                                )
robotic_output = ask_with_persona(prompt = prompt, 
                 system_prompt=("You are an ultra-brief robotic SMS assistant. Reply directly in a"
                                " maximum of 12 words."),
                                )

print("Luxury Concierge:\n", premium_output)
print("\nRobotic SMS:\n", robotic_output)
# ------------------------------------------------------------------------------
# DRILL 4: Temperature Lab (Determinism vs Creativity)
# ------------------------------------------------------------------------------
# Task:
# Prompt: "Write a 1-line tagline for a luxury perfume ad."
# Call `client.models.generate_content(...)` with `max_output_tokens=60`:
#   - Run TWICE at `temperature=0.0` (compare: are they identical/nearly identical?)
#   - Run TWICE at `temperature=1.2` (compare: how much more varied are they?)
# Print all 4 outputs clearly labeled (`TEMP 0.0 #1`, `TEMP 0.0 #2`, `TEMP 1.2 #1`, `TEMP 1.2 #2`).
#
# YOUR CODE HERE:
prompt = "Write a 1-line tagline for a luxury perfume ad."
for temp in [0.0, 1.2]:
    for i in range(1,3):
        response = client.models.generate_content(
            model = MODEL,
            contents = prompt,
            config = types.GenerateContentConfig(
                temperature = temp,
                max_output_tokens=60,
            ),
        )
        print(f"TEMP {temp} #{i}: {(response.text or '').strip()}")

# ------------------------------------------------------------------------------
# DRILL 5: Token Inspection (`usage_metadata`) & Cost Estimate
# ------------------------------------------------------------------------------
# Task:
# Write a function `inspect_usage(response, input_rate_per_1m: float = 0.30, output_rate_per_1m: float = 2.50) -> dict`:
#   - Read `meta = response.usage_metadata`
#   - `input_tokens = meta.prompt_token_count or 0`
#   - `output_tokens = meta.candidates_token_count or 0`
#   - `total_tokens = meta.total_token_count or 0`
#   - Compute `estimated_usd = (input_tokens / 1_000_000) * input_rate_per_1m + (output_tokens / 1_000_000) * output_rate_per_1m`
#   - Return a dict with `"input_tokens"`, `"output_tokens"`, `"total_tokens"`, `"estimated_usd"` (rounded to 6 decimals).
#
# Call it on your Drill 2 `response` and print the formatted token/cost breakdown!
# (Note: Gemini free tier costs $0.00; this shows what you would pay at paid production rates!)
#
# YOUR CODE HERE:
def inspect_usage(response, input_rate_per_1m: float = 0.30, output_rate_per_1m: float = 2.50) -> dict:
    meta = response.usage_metadata
    input_tokens = meta.prompt_token_count or 0
    output_tokens = meta.candidates_token_count or 0
    total_tokens = meta.total_token_count or 0

    estimated_usd = (input_tokens / 1_000_000) * input_rate_per_1m + (output_tokens / 1_000_000) * output_rate_per_1m
    return {
      "input_tokens": input_tokens,
      "output_tokens": output_tokens,
      "total_tokens": total_tokens,
      "estimated_usd": round(estimated_usd, 6),
  }

usage = inspect_usage(response)
print(f"Input tokens:  {usage['input_tokens']}")
print(f"Output tokens: {usage['output_tokens']}")
print(f"Total tokens:  {usage['total_tokens']}")
print(f"Estimated USD: ${usage['estimated_usd']:.6f}")

print("--- Week 2 / Day 1 / Hour 1 finished! ---")
