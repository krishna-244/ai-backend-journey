# 📅 AI Backend Week 1, Day 5 — Async Python (`asyncio` + `httpx`)

> **Roadmap Track**: [ai_backend_2month_roadmap.md](../../../ai_backend_2month_roadmap.md) — Week 1, Day 5  
> **Pacing Target**: ~3 Hours (15 min read + 40 min code per hour — 100% pure Python)  
> **Goal**: Stop waiting on one slow AI/API call at a time. Run multiple API requests **concurrently** with `asyncio`, `httpx`, `asyncio.gather()`, error handling, and `Semaphore` rate limits.

---

## ⏱️ 3-Hour Session Blueprint

| Time Block | Focus | Deliverable |
| :--- | :--- | :--- |
| **Hour 1** `(0:00 – 1:00)` | Sync vs async mental model, `async def`, `await`, `asyncio.run()`, `asyncio.gather()`, `Semaphore` | [01_asyncio_basics.py](./01_asyncio_basics.py) |
| **Hour 2** `(1:00 – 2:00)` | Set up `day-05\.venv` + `httpx`, async `GET`/`POST`, timeouts, `raise_for_status()`, `httpx.HTTPError` | [02_httpx_async_requests.py](./02_httpx_async_requests.py) |
| **Hour 3** `(2:00 – 3:00)` | **Zero-AI Capstone**: Parallel live API enricher + error resilience + save JSON output | [03_async_lead_enricher.py](./03_async_lead_enricher.py) |

---

## 1. Sync vs. Async (The Kitchen Analogy)

Imagine a chef cooking 3 dishes, where each dish needs 2 seconds of waiting on the stove:
- **Normal (Sync) Python** (`time.sleep(2)`): Puts Dish 1 on, **stands staring at the pot for 2 seconds**, then starts Dish 2, then Dish 3 = **6 seconds total**.
- **Async Python** (`await asyncio.sleep(2)`): Puts Dish 1 on — the moment it says **`await`**, Python switches immediately to Dish 2, then Dish 3! When each timer finishes, Python picks it right back up = **~2 seconds total**!

**Why AI Backends Use Async Everywhere:**
Calling Gemini/OpenAI or a webhook spends **99% of its time waiting on the internet** (I/O).
- 10 sequential calls × 2s = **20 seconds**
- 10 concurrent async calls = **~2 seconds**!

---

## 2. Core `asyncio` Building Blocks

```python
import asyncio
import time

# 1. `async def` defines a COROUTINE function (it does NOT run until awaited!)
async def fake_ai_call(name: str, delay: float) -> str:
    await asyncio.sleep(delay)         # Non-blocking pause — lets other tasks run!
    return f"Done: {name}"

# 2. `asyncio.gather(...)` starts multiple coroutines TOGETHER and collects results
async def main() -> None:
    start = time.perf_counter()

    results = await asyncio.gather(
        fake_ai_call("Lead A", 1.0),
        fake_ai_call("Lead B", 1.0),
        fake_ai_call("Lead C", 1.0),
    )

    elapsed = time.perf_counter() - start
    print(results)                     # Keeps the SAME order you passed in!
    print(f"Elapsed: {elapsed:.2f}s")  # ~1.00s instead of 3.00s!

# 3. `asyncio.run(...)` is the entry point that starts Python's event loop ONCE
asyncio.run(main())
```

### Handling One Failure Without Crashing All Tasks
By default, if 1 task inside `gather()` crashes, **all of `gather()` crashes**. Pass **`return_exceptions=True`** so errors are returned as items in the result list instead:
```python
results = await asyncio.gather(*tasks, return_exceptions=True)

for item in results:
    if isinstance(item, Exception):
        print(f"Task failed safely: {item}")
    else:
        print(f"Task succeeded: {item}")
```

### Limiting Concurrency with `asyncio.Semaphore(limit)`
If you have 100 leads, firing all 100 AI requests in the same millisecond will trigger `429 Rate Limit` errors! A **Semaphore** is like a bouncer letting only `N` tasks run at a time:
```python
sem = asyncio.Semaphore(3)             # Max 3 active calls at once

async def limited_fetch(item_id: int) -> str:
    async with sem:                    # Waits here if 3 calls are already running
        await asyncio.sleep(0.2)
        return f"Fetched {item_id}"
```

---

## 3. Setting Up `day-05\.venv` & Installing `httpx` (PowerShell)

```powershell
cd d:\AI_saasDev_learning\ai-backend\week-01\day-05
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install httpx
pip freeze > requirements.txt
```
*(If PowerShell blocks `Activate.ps1`, run `.venv\Scripts\pip.exe install httpx` and `.venv\Scripts\python.exe script.py` directly!)*

---

## 4. Async HTTP Requests with `httpx`

`httpx` is Python's modern HTTP client (works for both sync and async — FastAPI tests also use `httpx`!).

```python
import httpx

async def fetch_user(client: httpx.AsyncClient, url: str) -> dict:
    response = await client.get(url)
    response.raise_for_status()        # Turns 404 / 500 responses into httpx.HTTPStatusError!
    return response.json()             # Converts JSON response body into a Python dict

async def send_prompt(client: httpx.AsyncClient, url: str, prompt: str) -> dict:
    payload = {"prompt": prompt, "temperature": 0.2}
    response = await client.post(url, json=payload)   # `json=` sends JSON + proper headers!
    response.raise_for_status()
    return response.json()

async def main() -> None:
    # Always reuse ONE AsyncClient across parallel calls, and ALWAYS set a `timeout`!
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            data = await fetch_user(client, "https://jsonplaceholder.typicode.com/users/1")
            print(data["name"])
        except httpx.HTTPError as err: # Catches BOTH bad HTTP status (404/500) & network/timeout errors!
            print(f"Request failed: {err}")
```

---

## 5. Top 5 Day 5 Pitfalls Checklist
1. **Calling an `async def` function without `await`**: returns a `<coroutine object>` and prints `RuntimeWarning: coroutine '...' was never awaited` — the code never actually ran!
2. **Using `time.sleep()` inside `async def`**: freezes the entire event loop! Always use `await asyncio.sleep()`.
3. **Forgetting `timeout=...` on `AsyncClient`**: a frozen server can hang your backend forever.
4. **Forgetting `response.raise_for_status()`**: `httpx` does NOT automatically raise an error on `404` or `500` responses unless you call `raise_for_status()`.
5. **Creating a brand-new `AsyncClient()` inside every loop iteration**: reuse ONE shared client for fast connection pooling.
