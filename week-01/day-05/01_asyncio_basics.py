# ==============================================================================
# 📅 AI Backend W1, Day 5 — Hour 1 Practice: `asyncio` Basics & Concurrency
# ==============================================================================
# INSTRUCTIONS (Target: ~40 mins — NO external packages needed for Hour 1!):
# 1. Write every solution yourself — NO AI code generation!
# 2. Run often:  python ai-backend\week-01\day-05\01_asyncio_basics.py
# 3. Uncomment each `# VERIFY:` block as you finish its drill and SAVE first!
# ==============================================================================

import asyncio
import time

print("--- Starting Day 5 / Hour 1 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Your First Coroutine (`async def` + `await` + `asyncio.run`)
# ------------------------------------------------------------------------------
# Task:
# Write an async function `fake_qualify_lead(company: str, delay: float = 0.05) -> dict`:
# 1. Pauses non-blockingly with `await asyncio.sleep(delay)`.
# 2. Returns `{"company": company.strip().title(), "status": "qualified"}`.
#
# YOUR CODE HERE:
async def fake_qualify_lead(company : str, delay: float = 0.05) -> dict:
    await asyncio.sleep(delay)
    return {"company" : company.strip().title(), "status" : "qualified"}

# VERIFY Drill 1:
d1_result = asyncio.run(fake_qualify_lead("  acme dental ", 0.05))
assert d1_result == {"company": "Acme Dental", "status": "qualified"}
print(d1_result)


# ------------------------------------------------------------------------------
# DRILL 2: Parallel Speedup with `asyncio.gather()`
# ------------------------------------------------------------------------------
# Task:
# Write an async function `qualify_batch_parallel(companies: list[str]) -> tuple[list[dict], float]`:
# 1. Record `start = time.perf_counter()`.
# 2. Build a list of coroutines calling `fake_qualify_lead(c, 0.2)` for each company.
# 3. Run them ALL together using `results = await asyncio.gather(*tasks)`.
#    *(Notice the `*` unpacks the list of tasks as separate arguments to `gather`!)*
# 4. Calculate `elapsed = time.perf_counter() - start`.
# 5. Return `(list(results), elapsed)`.
#
# YOUR CODE HERE:
async def qualify_batch_parallel(companies: list[str]) -> tuple[list[dict], float] :
    start = time.perf_counter()

    tasks = [fake_qualify_lead(c, 0.2) for c in companies]

    results = await asyncio.gather(*tasks)

    elapsed = time.perf_counter() - start

    return (list(results), elapsed)

    

# VERIFY Drill 2:
batch_companies = ["acme", "kerr", "nova", "oakley", "marina"]  # 5 x 0.2s = 1.0s if sync!
batch_results, batch_elapsed = asyncio.run(qualify_batch_parallel(batch_companies))
assert len(batch_results) == 5
assert [r["company"] for r in batch_results] == ["Acme", "Kerr", "Nova", "Oakley", "Marina"]
assert batch_elapsed < 0.5   # Proves all 5 ran in parallel (~0.2s), NOT sequentially (1.0s)!

print(len(batch_results))
print([r["company"] for r in batch_results])
print(batch_elapsed)

# ------------------------------------------------------------------------------
# DRILL 3: One Bad Lead Must NOT Crash the Batch (`return_exceptions=True`)
# ------------------------------------------------------------------------------
# Helper coroutine (leave as-is):
async def risky_score(company: str) -> str:
    await asyncio.sleep(0.05)
    if not company.strip():
        raise ValueError("Empty company name!")
    return f"Scored: {company.strip().title()}"

# Task:
# Write an async function `score_all_safely(companies: list[str]) -> dict[str, list[str]]`:
# 1. Run `risky_score(c)` for all companies using `asyncio.gather(*tasks, return_exceptions=True)`.
# 2. Split the results into two lists:
#    - `succeeded`: items that are NOT an `Exception`
#    - `errors`: `str(item)` for items where `isinstance(item, Exception)`
# 3. Return `{"succeeded": succeeded, "errors": errors}`.
#
# YOUR CODE HERE:
async def score_all_safely(companies : list[str]) -> dict[str, list[str]] :

    tasks = [risky_score(c) for c in companies] 

    results = await asyncio.gather(*tasks, return_exceptions=True)

    succeeded = [item for item in results if not isinstance(item, Exception)]

    errors = [str(item) for item in results if isinstance(item, Exception)]

    return {"succeeded": succeeded, "errors": errors}
# VERIFY Drill 3:
safe_out = asyncio.run(score_all_safely(["acme", "   ", "kerr", ""]))
assert safe_out["succeeded"] == ["Scored: Acme", "Scored: Kerr"]
assert len(safe_out["errors"]) == 2
assert "Empty company name!" in safe_out["errors"][0]


# ------------------------------------------------------------------------------
# DRILL 4: Rate-Limiting Concurrency with `asyncio.Semaphore`
# ------------------------------------------------------------------------------
# Suppose your AI API allows at most 2 requests running at the same time!
# Task:
# Write an async function `fetch_with_limit(ids: list[int], max_concurrent: int = 2) -> list[int]`:
# 1. Create `sem = asyncio.Semaphore(max_concurrent)`.
# 2. Define a small inner `async def worker(item_id: int) -> int:` that:
#    - Uses `async with sem:`
#    - Calls `await asyncio.sleep(0.1)`
#    - Returns `item_id * 10`
# 3. Run all workers with `asyncio.gather(...)` and return `list(results)`.
#
# YOUR CODE HERE:
async def fetch_with_limit(ids: list[int], max_concurrent: int = 2) -> list[int]:

    sem = asyncio.Semaphore(max_concurrent)

    async def worker(item_id: int) -> int:
        async with sem:

            results = await asyncio.sleep(0.1)

            return item_id * 10

    tasks = [worker(i) for i in ids]

    results = await asyncio.gather(*tasks)

    return list(results)
# VERIFY Drill 4:
start_sem = time.perf_counter()
sem_results = asyncio.run(fetch_with_limit([1, 2, 3, 4], max_concurrent=2))
sem_elapsed = time.perf_counter() - start_sem
assert sem_results == [10, 20, 30, 40]
assert sem_elapsed >= 0.18   # 4 items, 2 at a time x 0.1s -> MUST take ~0.2s (not 0.1s)!


# ------------------------------------------------------------------------------
# DRILL 5: Spot & Fix the Blocking / Unawaited Bug!
# ------------------------------------------------------------------------------
# Look closely at these two classic beginner async bugs (commented out below):
#
# --- Bug A: Calling an async function WITHOUT `await` or `asyncio.run` ---
async def greet_async(name: str) -> str:
    await asyncio.sleep(0.01)
    return f"Hello, {name}"
msg = asyncio.run(greet_async("Krishna"))

print(msg)
# --- Bug B: Using `await asyncio.sleep` properly with a timeout! ---
# Complete `run_with_timeout(delay: float, limit: float) -> str` using
# `await asyncio.wait_for(asyncio.sleep(delay), timeout=limit)`:
#   - If it finishes within `limit`, return `"COMPLETED"`.
#   - Catch `except TimeoutError:` and return `"TIMED_OUT"`.
#
# YOUR CODE HERE:
async def run_with_timeout(delay: float, limit: float) -> str :
    try:
        await asyncio.wait_for(asyncio.sleep(delay), timeout=limit)
        return "COMPLETED"
    except TimeoutError:
        return "TIMED_OUT"


# VERIFY Drill 5:
assert msg == "Hello, Krishna"
assert asyncio.run(run_with_timeout(0.02, 0.2)) == "COMPLETED"
assert asyncio.run(run_with_timeout(0.5, 0.05)) == "TIMED_OUT"


print("--- Day 5 / Hour 1 script finished! ---")
