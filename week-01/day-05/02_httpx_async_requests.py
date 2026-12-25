# ==============================================================================
# 📅 AI Backend W1, Day 5 — Hour 2 Practice: Async HTTP Requests with `httpx`
# ==============================================================================
# FIRST: Create your venv & install httpx in PowerShell:
#   cd d:\AI_saasDev_learning\ai-backend\week-01\day-05
#   python -m venv .venv
#   .\.venv\Scripts\Activate.ps1
#   pip install httpx
#   pip freeze > requirements.txt
#
# THEN run this script:
#   python 02_httpx_async_requests.py
#
# Note: Drills 1–5 use `httpx.MockTransport` so every test runs in milliseconds
#       with zero internet flakiness or API costs! Hour 3 hits REAL live URLs!
# ==============================================================================

import asyncio
import httpx


# --- Local mock server (DO NOT MODIFY) ---
def _mock_handler(request: httpx.Request) -> httpx.Response:
    if request.method == "GET" and request.url.path == "/leads/1":
        return httpx.Response(200, json={"id": 1, "company": "Dubai Hills", "budget": 3500})
    if request.method == "GET" and request.url.path == "/leads/2":
        return httpx.Response(200, json={"id": 2, "company": "Marina Heights", "budget": 2400})
    if request.method == "GET" and request.url.path == "/leads/999":
        return httpx.Response(404, json={"error": "Lead not found"})
    if request.method == "POST" and request.url.path == "/ai/qualify":
        body = request.content.decode("utf-8")
        return httpx.Response(201, json={"received": True, "bytes": len(body), "tier": "HOT"})
    return httpx.Response(500, json={"error": "Server error"})


MOCK_TRANSPORT = httpx.MockTransport(_mock_handler)
BASE_URL = "https://mock-api.local"

print("--- Starting Day 5 / Hour 2 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Your First Async GET Request (`AsyncClient` + `.json()`)
# ------------------------------------------------------------------------------
# Task:
# Write `async def fetch_lead_one() -> dict`:
# 1. Open `async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:`
# 2. Send `response = await client.get(f"{BASE_URL}/leads/1")`
# 3. Call `response.raise_for_status()`
# 4. Return `response.json()`
#
# YOUR CODE HERE:
async def fetch_lead_one() -> dict :
    async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:
        response = await client.get(f"{BASE_URL}/leads/1")
        response.raise_for_status()
        return response.json()

# VERIFY Drill 1:
lead_one = asyncio.run(fetch_lead_one())
assert lead_one == {"id": 1, "company": "Dubai Hills", "budget": 3500}

print(lead_one)


# ------------------------------------------------------------------------------
# DRILL 2: Safe Error Handling for HTTP 404 / Network Errors (`httpx.HTTPError`)
# ------------------------------------------------------------------------------
# Task:
# Write `async def fetch_lead_safe(client: httpx.AsyncClient, lead_id: int) -> dict | None`:
# 1. Inside `try:`:
#      - `response = await client.get(f"{BASE_URL}/leads/{lead_id}")`
#      - `response.raise_for_status()`
#      - `return response.json()`
# 2. Catch `except httpx.HTTPError:` and return `None`!
#
# YOUR CODE HERE:
async def fetch_lead_safe(client: httpx.AsyncClient, lead_id: int) -> dict | None:
    try:
        response  = await client.get(f"{BASE_URL}/leads/{lead_id}")

        response.raise_for_status()

        return response.json()

    except httpx.HTTPError:
        return None

# VERIFY Drill 2:
async def _test_d2():
    async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:
        ok = await fetch_lead_safe(client, 1)
        missing = await fetch_lead_safe(client, 999)
        return ok, missing
ok_lead, missing_lead = asyncio.run(_test_d2())
assert ok_lead is not None and ok_lead["company"] == "Dubai Hills"
assert missing_lead is None

print(ok_lead)
print(missing_lead)
# ------------------------------------------------------------------------------
# DRILL 3: Parallel Fetch Using ONE Shared `AsyncClient` + `asyncio.gather()`
# ------------------------------------------------------------------------------
# Task:
# Write `async def fetch_many_leads(lead_ids: list[int]) -> list[dict]`:
# 1. Open ONE shared `async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:`
# 2. Create tasks calling `fetch_lead_safe(client, lid)` for each `lid` in `lead_ids`.
# 3. Run all tasks together with `await asyncio.gather(*tasks)`.
# 4. Return a list containing ONLY the results that are `not None`!
#
# YOUR CODE HERE:

async def fetch_many_leads(lead_ids: list[int]) -> list[dict]:
    async with httpx.AsyncClient(transport = MOCK_TRANSPORT, timeout = 5.0) as client:
        tasks = [fetch_lead_safe(client, lid) for  lid in lead_ids]

        results = await asyncio.gather(*tasks)

        return [r for r in results if r is not None]

# VERIFY Drill 3:
many = asyncio.run(fetch_many_leads([1, 999, 2]))
assert len(many) == 2
assert [m["company"] for m in many] == ["Dubai Hills", "Marina Heights"]

print(many)
# ------------------------------------------------------------------------------
# DRILL 4: Async POST Request Sending JSON (`json=payload`)
# ------------------------------------------------------------------------------
# Every LLM API call (Gemini/OpenAI) sends a POST request with a JSON body!
# Task:
# Write `async def qualify_via_api(company: str, budget: int) -> dict`:
# 1. Build `payload = {"company": company, "budget": budget}`.
# 2. Open `async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:`
# 3. Call `response = await client.post(f"{BASE_URL}/ai/qualify", json=payload)`.
# 4. Call `response.raise_for_status()` and return `response.json()`.
#
# YOUR CODE HERE:

async def qualify_via_api(company:str, budget:int ) -> dict:
    payload = {"company": company,"budget":budget}
    async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0)as client:

        response = await client.post(f"{BASE_URL}/ai/qualify", json=payload)

        response.raise_for_status()

        return response.json()

# VERIFY Drill 4:
post_out = asyncio.run(qualify_via_api("Dubai Hills", 3500))
assert post_out["received"] is True
assert post_out["tier"] == "HOT"
assert post_out["bytes"] > 0

print(post_out)

# ------------------------------------------------------------------------------
# DRILL 5: Checking Headers & Status Codes
# ------------------------------------------------------------------------------
# Task:
# Write `async def check_endpoint_status(path: str) -> int`:
# 1. Open `async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:`
# 2. Call `response = await client.get(f"{BASE_URL}{path}")`
#    *(Do NOT call `raise_for_status()` here — we want to return the raw status code int!)*
# 3. Return `response.status_code`.
#
# YOUR CODE HERE:

async def check_endpoint_status(path:str) -> int:
    async with httpx.AsyncClient(transport=MOCK_TRANSPORT, timeout=5.0) as client:

        response = await client.get(f"{BASE_URL}{path}")

        return response.status_code

# VERIFY Drill 5:
assert asyncio.run(check_endpoint_status("/leads/1")) == 200
assert asyncio.run(check_endpoint_status("/leads/999")) == 404
assert asyncio.run(check_endpoint_status("/broken")) == 500

print(asyncio.run(check_endpoint_status("/leads/1")))
print(asyncio.run(check_endpoint_status("/leads/999")))
print(asyncio.run(check_endpoint_status("/broken")))

print("--- Day 5 / Hour 2 script finished! ---")
