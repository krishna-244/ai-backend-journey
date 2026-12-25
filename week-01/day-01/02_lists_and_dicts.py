# ==============================================================================
# 📅 AI Backend W1, Day 1 — Hour 2 Practice: Lists, Copying, Dicts & AI Payloads
# ==============================================================================
# INSTRUCTIONS:
# 1. Write every solution yourself — NO AI code completion!
# 2. Run often:  python 02_lists_and_dicts.py
# 3. Uncomment each `# VERIFY:` block after solving its drill.
# ==============================================================================

import copy

print("--- Starting Hour 2 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: List Indexing, Negative Indexing & `len()`
# ------------------------------------------------------------------------------
models = ["gemini-2.5-flash", "gpt-4o-mini", "claude-3.5-haiku", "gpt-4o", "claude-3.7-sonnet"]
#
# Tasks:
# 1. Get `primary_model` (first item)
# 2. Get `last_model` (last item using negative indexing!)
# 3. Get `second_last_model` (using negative indexing!)
# 4. Get `total_models` using `len()`
#
# YOUR CODE HERE:
primary_model = models[0];
last_model = models[-1]
second_last_model = models[-2]
total_models = len(models)
print(total_models)

# VERIFY Drill 1:
assert primary_model == "gemini-2.5-flash"
assert last_model == "claude-3.7-sonnet"
assert second_last_model == "gpt-4o"
assert total_models == 5


# ------------------------------------------------------------------------------
# DRILL 2: Slicing Mastery (`[start:stop:step]`)
# ------------------------------------------------------------------------------
history = ["m1", "m2", "m3", "m4", "m5", "m6", "m7"]
#
# Tasks (WITHOUT mutating `history`!):
# 1. `first_three` -> ["m1", "m2", "m3"]
# 2. `last_two` -> ["m6", "m7"]
# 3. `middle_three` -> ["m3", "m4", "m5"]
# 4. `every_second` -> ["m1", "m3", "m5", "m7"]
# 5. `reversed_history` -> ["m7", "m6", "m5", "m4", "m3", "m2", "m1"]
#
# YOUR CODE HERE:

first_three = history[:3]
last_two = history[-2:]
middle_three = history[2:5]
every_second = history[::2]
reversed_history = history[::-1]
print(reversed_history)
print(every_second)
print(middle_three)
print(last_two)
# VERIFY Drill 2:
assert first_three == ["m1", "m2", "m3"]
assert last_two == ["m6", "m7"]
assert middle_three == ["m3", "m4", "m5"]
assert every_second == ["m1", "m3", "m5", "m7"]
assert reversed_history == ["m7", "m6", "m5", "m4", "m3", "m2", "m1"]
assert history == ["m1", "m2", "m3", "m4", "m5", "m6", "m7"]


# ------------------------------------------------------------------------------
# DRILL 3: `.append()`, `.extend()`, `.insert()`, `.pop()`
# ------------------------------------------------------------------------------
# Starting queue:
task_queue = ["scrape_site", "extract_faq"]
#
# Perform these mutations IN ORDER:
# 1. Append `"chunk_text"` to the end.
# 2. Extend `task_queue` with `["embed_vectors", "save_db"]` (flat, NOT nested!).
# 3. Insert `"validate_url"` at index `0`.
# 4. Pop the LAST item and store it in `removed_last`.
# 5. Pop the FIRST item (index 0) and store it in `removed_first`.
#
# YOUR CODE HERE:
task_queue.append("chunk_text")
task_queue.extend(["embed_vectors", "save_db"])
task_queue.insert(0,"validate_url")
removed_last = task_queue.pop(-1)
removed_first = task_queue.pop(0)
print(removed_last)
print(task_queue)

# VERIFY Drill 3:
assert removed_first == "validate_url"
assert removed_last == "save_db"
assert task_queue == ["scrape_site", "extract_faq", "chunk_text", "embed_vectors"]


# ------------------------------------------------------------------------------
# DRILL 4: The Memory Aliasing Bug (`.copy()`)
# ------------------------------------------------------------------------------
prod_whitelist = ["openai", "gemini"]
#
# Tasks:
# 1. First create `bad_clone = prod_whitelist`. Append `"groq"` to `bad_clone`.
#    Observe `prod_whitelist`! Did `"groq"` leak into `prod_whitelist`?
#    Now fix `prod_whitelist` back to `["openai", "gemini"]` (use `.pop()`).
# 2. Now create `safe_staging = prod_whitelist.copy()` and append `"local-ollama"` to `safe_staging`.
#    Verify `prod_whitelist` remained untouched!
#
# YOUR CODE HERE:
bad_clone = prod_whitelist
bad_clone.append("grok")
prod_whitelist.pop(2)
safe_staging = prod_whitelist.copy()
safe_staging.append("local-ollama")

print(prod_whitelist)

# VERIFY Drill 4:
assert prod_whitelist == ["openai", "gemini"]
assert safe_staging == ["openai", "gemini", "local-ollama"]


# ------------------------------------------------------------------------------
# DRILL 5: Nested Shallow Copy Trap vs `copy.deepcopy()`
# ------------------------------------------------------------------------------
base_messages = [
    {"role": "system", "content": "Be brief."},
    {"role": "user", "content": "What is RAG?"},
]
#
# Task:
# Create `cloned_messages` using `copy.deepcopy(base_messages)`.
# Change `cloned_messages[1]["content"] = "Explain ChromaDB."`
# Prove `base_messages[1]["content"]` is STILL `"What is RAG?"`!
# (Ask yourself: what would have happened if you only wrote `base_messages.copy()`?)
#
# YOUR CODE HERE:
import copy
cloned_messages = copy.deepcopy(base_messages)
cloned_messages[1]["content"] = "Explain ChromaDB."
print(cloned_messages)
print(base_messages)
#if we only used copy instead of deepcopy then the cloned_messages will be empty list because our list is nested
# VERIFY Drill 5:
assert base_messages[1]["content"] == "What is RAG?"
assert cloned_messages[1]["content"] == "Explain ChromaDB."


# ------------------------------------------------------------------------------
# DRILL 6: Dictionaries — Creation, Quoted Keys, Updates & `.pop()`
# ------------------------------------------------------------------------------
# Create a Python dictionary named `client_profile` with these exact keys & values:
#   - "id"      -> "cli_88"
#   - "company" -> "Kerr Realty"
#   - "plan"    -> "Starter"
#   - "active"  -> True
#
# Then update `client_profile`:
# 1. Change `"plan"` to `"Pro"`.
# 2. Add a new key `"monthly_limit"` with value `50000`.
# 3. Safely remove `"active"` using `.pop("active", None)` and store the removed
#    value in `was_active`.
#
# YOUR CODE HERE:
client_profile = {
    "id":"cli_88",
    "company":"Kerr Realty",
    "plan":"starter",
    "active":True
}
client_profile["plan"]= "Pro"
client_profile["monthly_limit"]= 50000
was_active = client_profile.pop("active",None)
print(client_profile)

# VERIFY Drill 6:
assert client_profile == {"id": "cli_88", "company": "Kerr Realty", "plan": "Pro", "monthly_limit": 50000}
assert was_active is True


# ------------------------------------------------------------------------------
# DRILL 7: Crash-Proof `.get()` on Messy API Payloads
# ------------------------------------------------------------------------------
# Three real-world webhooks with missing or partial keys:
webhook_a = {"lead_name": "Neha", "budget": 3000, "source": "instagram"}
webhook_b = {"lead_name": "Sam"}  # missing budget and source!
webhook_c = {"lead_name": "Rohan", "budget": None, "source": "linkedin"}
#
# Tasks:
# 1. From `webhook_b`, safely extract `b_budget` (default `0`) and `b_source` (default `"unknown"`).
# 2. From `webhook_c`, notice `"budget"` IS present with value `None`!
#    `webhook_c.get("budget", 0)` returns `None`, NOT `0`!
#    Write a safe 2-line check so `c_budget` ends up as `0` when the value is `None`.
#
# YOUR CODE HERE:
b_budget = webhook_b.get("budget",0)
b_source = webhook_b.get("source","unknown")
c_budget = webhook_c.get("budget",0)
if c_budget is None :
    c_budget = 0


# VERIFY Drill 7:
assert b_budget == 0
assert b_source == "unknown"
assert c_budget == 0


# ------------------------------------------------------------------------------
# DRILL 8: Non-Mutating Dict Merge (`|`, Python 3.9+)
# ------------------------------------------------------------------------------
default_llm_config = {
    "model": "gemini-2.5-flash",
    "temperature": 0.7,
    "max_tokens": 1024,
    "stream": False,
}
client_overrides = {
    "temperature": 0.1,
    "stream": True,
    "client_id": "cli_99",
}
#
# Task:
# Merge `default_llm_config` and `client_overrides` into `effective_config` using `|`.
# Make sure `default_llm_config["temperature"]` is STILL `0.7`!
#
# YOUR CODE HERE:
effective_config = default_llm_config | client_overrides
print(effective_config)
print(default_llm_config)

# VERIFY Drill 8:
assert effective_config == {
    "model": "gemini-2.5-flash",
    "temperature": 0.1,
    "max_tokens": 1024,
    "stream": True,
    "client_id": "cli_99",
}
assert default_llm_config["temperature"] == 0.7


# ------------------------------------------------------------------------------
# DRILL 9: Dict Membership (`in`), `.keys()`, `.values()`
# ------------------------------------------------------------------------------
# Using `effective_config` from Drill 8:
# 1. Check if `"stream"` is a key in `effective_config` -> `has_stream_key`
# 2. Check if `"gemini-2.5-flash"` is in `effective_config` vs `effective_config.values()`:
#    Store `in_dict_directly` and `in_dict_values`! (Understand WHY they differ!)
# 3. Store `config_keys = list(effective_config.keys())`.
#
# YOUR CODE HERE:
has_stream_key = "stream" in effective_config
in_dict_directly = "gemini-2.5-flash" in effective_config
in_dict_values = "gemini-2.5-flash" in effective_config.values()
config_keys = list(effective_config.keys())

# VERIFY Drill 9:
assert has_stream_key is True
assert in_dict_directly is False
assert in_dict_values is True
assert "client_id" in config_keys


# ------------------------------------------------------------------------------
# DRILL 10: Nested OpenAI / Gemini Chat Payload Surgery
# ------------------------------------------------------------------------------
chat_payload = {
    "model": "gpt-4o-mini",
    "generation_config": {
        "temperature": 0.3,
        "max_output_tokens": 800,
    },
    "messages": [
        {"role": "system", "content": "You are an AI support specialist."},
        {"role": "user", "content": "Do you ship to Canada?"},
        {"role": "assistant", "content": "Yes, shipping to Canada takes 4-6 business days."},
    ],
}
#
# Tasks:
# 1. Read the assistant's reply text (`assistant_reply`) by indexing into `chat_payload`.
# 2. Safely read `cached_tokens` from `chat_payload.get("usage", {}).get("cached_tokens", 0)`.
# 3. Append a new user follow-up dict `{"role": "user", "content": "How much does it cost?"}`
#    into `chat_payload["messages"]`.
# 4. Update `max_output_tokens` inside `generation_config` to `1200`.
# 5. Compute `message_count = len(chat_payload["messages"])`.
#
# YOUR CODE HERE:
assistant_reply = chat_payload["messages"][2]["content"]
cached_tokens = chat_payload.get("usage", {}).get("cached_tokens",0)
chat_payload["messages"].append({"role": "user", "content": "How much does it cost?"})
chat_payload["generation_config"].update({"max_output_tokens": 1200})
message_count = len(chat_payload["messages"])
print(assistant_reply)
print(chat_payload)
# VERIFY Drill 10:
assert assistant_reply == "Yes, shipping to Canada takes 4-6 business days."
assert cached_tokens == 0
assert message_count == 4
assert chat_payload["messages"][-1]["content"] == "How much does it cost?"
assert chat_payload["generation_config"]["max_output_tokens"] == 1200


# ------------------------------------------------------------------------------
# DRILL 11: Bug-Hunt — Fix 3 Broken Python Dict/List Snippets
# ------------------------------------------------------------------------------
# Uncomment each block, spot the Python error, and fix it!

# --- Bug A (Missing quotes around dictionary keys) ---
lead = { "name": "Karan", "status": "new" }

# --- Bug B (Wrong method & length syntax for a Python list) ---
tools = ["search", "calculator"]
tools.append("email_sender")       # Wrong method name! What adds an item to a list?
tool_count = len(tools)        # Wrong! `len` is a built-in function, not a method.

# --- Bug C (Crashing with KeyError on a missing key) ---
api_resp = {"status": "ok"}
err_msg = api_resp.get("error", "No errors")     # Should safely return "No errors" instead of crashing!

# VERIFY Drill 11:
assert lead["name"] == "Karan"
assert tools == ["search", "calculator", "email_sender"] and tool_count == 3
assert err_msg == "No errors"


print("--- Hour 2 script finished! ---")
