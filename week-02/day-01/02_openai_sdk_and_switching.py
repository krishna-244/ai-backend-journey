# ==============================================================================
# 📅 AI Backend W2, Day 1 — Hour 2 Practice: OpenAI SDK + Multi-Turn Messages
# ==============================================================================
# GOAL: Learn the industry-standard `openai` SDK using your FREE Gemini key via
# Google's OpenAI-compatible `base_url` — zero extra cost!
#
# Run inside `week-02\day-01\.venv`:
#   python 02_openai_sdk_and_switching.py
# ==============================================================================

import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env", override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
    raise RuntimeError("Please set a real GEMINI_API_KEY in week-02/day-01/.env!")

GEMINI_OPENAI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
MODEL = os.getenv("DEFAULT_MODEL", "gemini-2.5-flash")

print("--- Starting Week 2 / Day 1 / Hour 2 ---")

# ------------------------------------------------------------------------------
# DRILL 1: Initialize `OpenAI` Client Pointing at Gemini Free Tier
# ------------------------------------------------------------------------------
# Task:
# Create `client = OpenAI(api_key=GEMINI_API_KEY, base_url=GEMINI_OPENAI_BASE_URL)`.
# Call `client.chat.completions.create(...)` with:
#   - `model=MODEL`
#   - `temperature=0.2`
#   - `messages=[{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]`
#     asking it to classify this lead in 1 short sentence:
#     "Hi, looking for a 3-bed villa in Dubai Hills within 1 month, budget AED 3M+."
# Print the reply (`response.choices[0].message.content`).
#
# YOUR CODE HERE:
client = OpenAI(api_key=GEMINI_API_KEY, base_url=GEMINI_OPENAI_BASE_URL)
response = client.chat.completions.create(
    model = MODEL,
    temperature = 0.2,
    messages = [{"role":"system","content":"You are a lead classification agent who classifies leads in 1 short sentance"},
                {"role":"user", "content":"Hi, looking for a 3-bed villa in Dubai Hills within 1 month, budget AED 3M+."},],
)
print(response.choices[0].message.content)
# ------------------------------------------------------------------------------
# DRILL 2: Inspect OpenAI-Format Token Usage (`response.usage`)
# ------------------------------------------------------------------------------
# Task:
# Using `response` from Drill 1, print:
#   - `response.usage.prompt_tokens`
#   - `response.usage.completion_tokens`
#   - `response.usage.total_tokens`
# (Compare with Hour 1's `prompt_token_count` / `candidates_token_count`!)
#
# YOUR CODE HERE:
print(response.usage.prompt_tokens)
print(response.usage.completion_tokens)
print(response.usage.total_tokens)

# ------------------------------------------------------------------------------
# DRILL 3: Prove LLMs Are Stateless (Then Fix It With `messages` History!)
# ------------------------------------------------------------------------------
# Task:
# 1. Turn 1: Send ONLY `[{"role": "user", "content": "My name is Ahmed and I want a villa in Marina."}]`
#    Save the assistant's reply text.
# 2. Turn 2 (BROKEN — stateless): Send ONLY `[{"role": "user", "content": "What is my name and area?"}]`
#    Print the reply! Notice the model does NOT know!
# 3. Turn 2 (FIXED — send full history!): Send:
    #  [
    #      {"role": "user", "content": "My name is Ahmed and I want a villa in Marina."},
    #      {"role": "assistant", "content": turn1_reply},
    #      {"role": "user", "content": "What is my name and area?"},
    #  ]
#    Print the reply! Now it remembers Ahmed & Marina!
#
# YOUR CODE HERE:
messages = [{"role": "user", "content": "My name is Ahmed and I want a villa in Marina."}]
response_0 = client.chat.completions.create(
    model = MODEL,
    temperature = 0.2,
    messages = messages,
)
turn1_reply = response_0.choices[0].message.content
print("reply_1:", turn1_reply)
response_1 = client.chat.completions.create(
    model = MODEL,
    temperature = 0.2,
    messages = [{"role": "user", "content": "What is my name and area?"}]
)
turn2_reply = response_1.choices[0].message.content
print("reply_2:", turn2_reply)

response_2 = client.chat.completions.create(
    model = MODEL,
    temperature = 0.2,
    messages =      [
         {"role": "user", "content": "My name is Ahmed and I want a villa in Marina."},
         {"role": "assistant", "content": turn1_reply},
         {"role": "user", "content": "What is my name and area?"},
     ],
)
turn3_reply = response_2.choices[0].message.content
print("reply_3", turn3_reply)
# ------------------------------------------------------------------------------
# DRILL 4: Crash-Safe Reusable `ask_llm(...)` Helper Function
# ------------------------------------------------------------------------------
# Task:
# Write `ask_llm(client: OpenAI, messages: list[dict], model: str = MODEL, temperature: float = 0.2) -> dict`:
#   - Inside `try:`:
#       - Call `client.chat.completions.create(model=model, messages=messages, temperature=temperature)`
#       - Return `{ "ok": True, "reply": response.choices[0].message.content, "total_tokens": response.usage.total_tokens if response.usage else 0 }`
#   - Catch `except OpenAIError as err:`:
#       - Return `{ "ok": False, "reply": "", "error": str(err), "total_tokens": 0 }`
#
# Test it once with a valid question AND once with `model="fake-nonexistent-model"`
# to prove your error handler catches API errors cleanly instead of crashing!
#
# YOUR CODE HERE:
def ask_llm(client: OpenAI, messages: list[dict], model: str = MODEL, temperature: float = 0.2)->dict:
    try:
        response = client.chat.completions.create(model=model, messages=messages, temperature=temperature)
        return { "ok": True, "reply": response.choices[0].message.content, "total_tokens": response.usage.total_tokens if response.usage else 0 }
    except OpenAIError as err:
        return { "ok": False, "reply": "", "error": str(err), "total_tokens": 0 }

valid_question = ask_llm(client=client, messages=[{"role": "user", "content": "What is my name and area?"}])
print("Valid question:-",valid_question)

err_question = ask_llm(client=client,
                       messages=[{"role": "user", "content": "What is my name and area?"}],
                       model = "fake-nonexistent-model",)

print("error question :-",err_question)
print("--- Week 2 / Day 1 / Hour 2 finished! ---")
