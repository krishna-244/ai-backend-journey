# ==============================================================================
# 📅 AI Backend W1, Day 6 — Hour 1 Practice: `.env` Secrets & App Settings
# ==============================================================================
# FIRST (PowerShell):
#   cd d:\AI_saasDev_learning\ai-backend\week-01\day-06
#   python -m venv .venv
#   .\.venv\Scripts\Activate.ps1
#   pip install python-dotenv
#   pip freeze > requirements.txt
#   Copy-Item .env.example .env
#
# THEN run:
#   python 01_env_and_secrets.py
# ==============================================================================

import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env", override=True)

print("--- Starting Day 6 / Hour 1 Drills ---")

# ------------------------------------------------------------------------------
# DRILL 1: Reading & Casting Env Vars Safely (`os.getenv`)
# ------------------------------------------------------------------------------
# Task:
# Read from your `.env` file using `os.getenv(...)`:
# - `demo_model: str` from `"DEMO_MODEL"` (default `"gemini-2.5-flash"`)
# - `demo_retries: int` from `"DEMO_MAX_RETRIES"` (default `"3"`, cast to `int`!)
# - `demo_timeout: float` from `"DEMO_TIMEOUT_SEC"` (default `"10.0"`, cast to `float`!)
#
# YOUR CODE HERE:
demo_model = os.getenv("DEMO_MODEL", "gemini-2.5-flash")

demo_retries = int(os.getenv("DEMO_MAX_RETRIES", "3"))

demo_timeout = float(os.getenv("DEMO_TIMEOUT_SEC","10.0"))

print(demo_model)
print(demo_retries)
print(demo_timeout)

# VERIFY Drill 1:
assert demo_model == "gemini-2.5-flash"
assert demo_retries == 3 and isinstance(demo_retries, int)
assert demo_timeout == 12.5 and isinstance(demo_timeout, float)


# ------------------------------------------------------------------------------
# DRILL 2: Parsing Boolean Env Vars Safely
# ------------------------------------------------------------------------------
# Remember: `bool("false")` is `True` because `"false"` is a non-empty string!
# Task:
# Write `parse_bool_env(name: str, default: bool = False) -> bool`:
# - Read `raw = os.getenv(name)`
# - If `raw is None`: return `default`.
# - Return `True` if `raw.strip().lower() in ("true", "1", "yes")`, else `False`.
#
# YOUR CODE HERE:

def parse_bool_env(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    if raw.strip().lower() in ("true", "1", "yes"):
        return True
    else:
        return False

# VERIFY Drill 2:
assert parse_bool_env("DEMO_DEBUG") is True
os.environ["TEST_FLAG_FALSE"] = "false"
os.environ["TEST_FLAG_YES"] = " YES "
assert parse_bool_env("TEST_FLAG_FALSE", default=True) is False
assert parse_bool_env("TEST_FLAG_YES") is True
assert parse_bool_env("MISSING_FLAG_XYZ", default=False) is False


# ------------------------------------------------------------------------------
# DRILL 3: Fail-Fast Secret Loader (`require_env`)
# ------------------------------------------------------------------------------
# Task:
# Write `require_env(name: str) -> str`:
# - Read `value = os.getenv(name)`.
# - If `value is None` or `not value.strip()`:
#     raise `RuntimeError(f"Missing required env var: {name}")`
# - Otherwise return `value.strip()`.
#
# YOUR CODE HERE:
def require_env(name: str) -> str:
    value = os.getenv(name)

    if value is None or not value.strip():
        raise RuntimeError(f"Missing required env var: {name}")
    return value.strip()


# VERIFY Drill 3:
assert require_env("DEMO_API_KEY") == "demo_key_replace_me_1234"
try:
    require_env("DEFINITELY_NOT_SET_999")
    assert False, "Should have raised RuntimeError!"
except RuntimeError as err:
    assert "DEFINITELY_NOT_SET_999" in str(err)


# ------------------------------------------------------------------------------
# DRILL 4: Masking Secrets Before Printing/Logging (`mask_secret`)
# ------------------------------------------------------------------------------
# Task:
# Write `mask_secret(secret: str) -> str`:
# - Clean `cleaned = secret.strip()`.
# - If `len(cleaned) <= 4`: return `"****"`.
# - Otherwise return `f"****{cleaned[-4:]}"`.
#
# YOUR CODE HERE:
def mask_secret(secret:str) -> str:
    cleaned = secret.strip()
    if len(cleaned) <= 4:
        return "****"
    return f"****{cleaned[-4:]}"

# VERIFY Drill 4:
assert mask_secret("demo_key_replace_me_1234") == "****1234"
assert mask_secret("abcd") == "****"
assert mask_secret("  ") == "****"


# ------------------------------------------------------------------------------
# DRILL 5: Settings Class Pattern (`AppSettings` — Exact Pattern Used in FastAPI!)
# ------------------------------------------------------------------------------
# Task:
# Create class `AppSettings`:
# - In `__init__(self) -> None`:
#     - `self.api_key: str = require_env("DEMO_API_KEY")`
#     - `self.model: str = os.getenv("DEMO_MODEL", "gemini-2.5-flash")`
#     - `self.max_retries: int = int(os.getenv("DEMO_MAX_RETRIES", "3"))`
#     - `self.debug: bool = parse_bool_env("DEMO_DEBUG", default=False)`
# - Add `__str__(self) -> str`:
#     - Returns `f"AppSettings(model='{self.model}', api_key='{mask_secret(self.api_key)}', debug={self.debug})"`
#       *(Notice the API key is ALWAYS masked when printed!)*
#
# YOUR CODE HERE:

class AppSettings:
    def __init__(self) -> None:
        self.api_key: str = require_env("DEMO_API_KEY")
        self.model: str = os.getenv("DEMO_MODEL", "gemini-2.5-flash")
        self.max_retries: int = int(os.getenv("DEMO_MAX_RETRIES", "3"))
        self.debug: bool = parse_bool_env("DEMO_DEBUG", default=False)

    def __str__(self) ->str:
        return f"AppSettings(model='{self.model}', api_key='{mask_secret(self.api_key)}', debug={self.debug})"
    
# VERIFY Drill 5:
settings = AppSettings()
print(settings)
assert settings.model == "gemini-2.5-flash"
assert settings.max_retries == 3
assert settings.debug is True
assert "demo_key_replace_me_1234" not in str(settings)
assert "****1234" in str(settings)


print("--- Day 6 / Hour 1 script finished! ---")
