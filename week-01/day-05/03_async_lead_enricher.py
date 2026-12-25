# ==============================================================================
# 🛠️ DAY 5 CAPSTONE BUILD (ZERO AI HELP!): Parallel Live API Lead Enricher
# ==============================================================================
# Target Time: ~45 mins
# Run inside your activated `day-05\.venv`!
#
# PLAIN-ENGLISH SPECIFICATION:
# Build a real async CLI pipeline that fetches user/company profiles from a LIVE
# public test API (https://jsonplaceholder.typicode.com/users/{id}) IN PARALLEL,
# survives a failing 404 request cleanly, limits concurrency, measures speed,
# and saves enriched clean records to `output/enriched_users.json`!
#
# INPUT IDS (Notice ID 999 does NOT exist — returns HTTP 404!):

#
# STEP 1 — Setup Paths (`pathlib.Path`):
#   - `BASE_DIR = Path(__file__).parent`
#   - `OUTPUT_DIR = BASE_DIR / "output"` (`mkdir(exist_ok=True)`)
#

# STEP 2 — Write `async def fetch_and_clean_user(client, user_id, sem) -> dict | None`:
#   - Use `async with sem:` to limit active calls (max 3 at once!).
#   - Inside `try:`:
#       - `response = await client.get(f"{API_BASE}/{user_id}")`
#       - `response.raise_for_status()`
#       - `raw = response.json()`
#       - Return a clean dictionary containing ONLY:
#         {
#             "id": raw.get("id"),
#             "name": (raw.get("name") or "").strip(),
#             "email": (raw.get("email") or "").strip().lower(),
#             "company": raw.get("company", {}).get("name", "Unknown"),
#             "city": raw.get("address", {}).get("city", "Unknown"),
#         }
#   - Catch `except httpx.HTTPError as err:` -> print a short warning & return `None`!
#

# STEP 3 — Write `async def enrich_all_users(user_ids: list[int]) -> list[dict]`:
#   - Record `start = time.perf_counter()`.
#   - Create `sem = asyncio.Semaphore(3)`.
#   - Open ONE shared `async with httpx.AsyncClient(timeout=10.0) as client:`.
#   - Run all `fetch_and_clean_user(client, uid, sem)` calls using `asyncio.gather(*tasks)`.
#   - Keep ONLY valid dict results (`[r for r in raw_results if r is not None]`).
#   - Compute `elapsed = time.perf_counter() - start` and print:
#     `f"Fetched {len(clean_users)}/{len(user_ids)} users in {elapsed:.2f}s"`.
#   - Save `clean_users` to `OUTPUT_DIR / "enriched_users.json"` (`indent=2`, UTF-8).
#   - Return `clean_users`.
#

# STEP 4 — Run via `asyncio.run(enrich_all_users(USER_IDS))` & Verify!
#   Print each enriched user cleanly: `f"- {u['name']} | {u['company']} | {u['city']}"`.
#
# BONUS CHECK (Compare with Sequential!):
#   Think: Why did fetching 6 URLs concurrently finish much faster than running
#   them one-by-one inside a normal loop?
# ==============================================================================


import asyncio
import json
import time
from pathlib import Path
import httpx

# 👇 WRITE YOUR SOLUTION BELOW FROM SCRATCH 👇
USER_IDS = [1, 2, 3, 4, 5, 999]
API_BASE = "https://jsonplaceholder.typicode.com/users"

BASE_DIR = Path(__file__).parent

OUTPUT_DIR = BASE_DIR/ "output"
OUTPUT_DIR.mkdir(exist_ok=True)

async def fetch_and_clean_user(client: httpx.AsyncClient, user_id: int, sem: asyncio.Semaphore) -> dict | None:
    async with sem:
        try:
            response = await client.get(f"{API_BASE}/{user_id}")

            response.raise_for_status()

            raw = response.json()

            return {
            "id":raw.get("id"),
            "name": (raw.get("name") or "").strip(),
            "email": (raw.get("email") or "").strip().lower(),
            "company": raw.get("company", {}).get("name", "Unknown"),
            "city": raw.get("address", {}).get("city", "Unknown"),
        }
        except httpx.HTTPError as err:
            print(f"User {user_id} failed: {err}")
            return None


async def enrich_all_users(user_ids: list[int]) -> list[dict]:
    start = time.perf_counter()

    sem = asyncio.Semaphore(3)
    async with httpx.AsyncClient(timeout=10.0) as client:
        tasks = [fetch_and_clean_user(client, uid, sem) for uid in user_ids]

        results = await asyncio.gather(*tasks)
        clean_users = [r for r in results if r is not None]
        elapsed = time.perf_counter() - start

        print(f"Fetched {len(clean_users)}/{len(user_ids)} users in {elapsed:.2f}s")

        output_path = OUTPUT_DIR / "enriched_users.json"
        with open(output_path,"w", encoding="utf-8")as f:
            json.dump(clean_users, f, indent=2)

        return clean_users

users = asyncio.run(enrich_all_users(USER_IDS))
for u in users :
    print(f"- {u['name']} | {u['company']} | {u['city']}")


# VERIFY (Uncomment when your script above is complete!):
out_file = OUTPUT_DIR / "enriched_users.json"
assert out_file.exists() is True
with open(out_file, "r", encoding="utf-8") as f:
    saved_users = json.load(f)
assert len(saved_users) == 5         # IDs 1–5 succeed, ID 999 safely skipped!
assert "company" in saved_users[0] and "city" in saved_users[0]
assert saved_users[0]["email"] == saved_users[0]["email"].lower()
