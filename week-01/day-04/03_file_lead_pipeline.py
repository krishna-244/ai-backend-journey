# ==============================================================================
# 🛠️ DAY 4 CAPSTONE BUILD (ZERO AI HELP!): File-Driven AI Lead Pipeline
# ==============================================================================
# Target Time: ~45 mins
# Rules: Build everything yourself using README.md + terminal errors!
#
# PLAIN-ENGLISH SPECIFICATION:
# Build an automated file pipeline combining Days 1–4:
#   Input files:   data/sample_leads.csv  +  data/system_prompt.txt
#   Output files:  output/processed_leads.json  +  output/hot_leads_export.csv
#
# STEP 1 — Setup Paths with `pathlib.Path`:
#   - `BASE_DIR = Path(__file__).parent`
#   - `DATA_DIR = BASE_DIR / "data"`
#   - `OUTPUT_DIR = BASE_DIR / "output"` (call `OUTPUT_DIR.mkdir(exist_ok=True)`)
#
from pathlib import Path
import json
import csv

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# STEP 2 — Write 3 Clean, Type-Hinted Helper Functions:
#   1. `clean_services(raw: str | None) -> list[str]`
#      - Returns `[]` if `raw is None` or blank after `.strip()`.
#      - Otherwise returns stripped, lowercased, non-empty tags split on `","`.
#   2. `parse_budget(raw: str | int | None) -> int`
#      - Returns `0` if `raw is None`.
#      - Cleans `$`, `,`, whitespace; uses `try / except ValueError` to return `int`
#        (return `0` if invalid, empty, or negative!).
#   3. `load_system_prompt(path: Path) -> str`
#      - Reads UTF-8 text file and strips outer spaces.
#      - If `FileNotFoundError`, returns `"You are a helpful AI sales assistant."`.
#
def clean_services(raw: str | None) -> list[str]:
    if raw is None or not raw.strip() :
        return []

    
    return [tags.strip().lower() for tags in raw.split(",") if tags.split() ]

def parse_budget (raw: str | int | None) -> int:
    if raw is None :
        return 0
    
    cleaned = raw.replace("$", "").replace(",", "").strip()

    if not cleaned:
        return 0

    try:
        amount = int(cleaned)
        return amount if amount>0 else 0
    except ValueError:
        return 0

def load_system_prompt(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return "You are a helpful AI sales assistant."

# STEP 3 — Write `process_row(row: dict[str, str], system_prompt: str) -> dict`:
#   - Create a fresh `warnings: list[str] = []` INSIDE the function!
#   - Safely read `"company"`, `"email"`, `"budget"`, `"services"`, `"urgent"` with `.get()`.
#   - Clean `company`: if `None` or blank after `.strip()`, set `"Unknown Lead"` + append warning.
#     Otherwise `.strip().title()`.
#   - Clean `email`: strip & lowercase; if empty or missing `"@"` or `"."`, append warning.
#   - Parse `budget = parse_budget(...)`, `services = clean_services(...)`,
#     `is_urgent = (row.get("urgent") or "").strip().lower() == "yes"`.
#   - Classify `tier`:
#       - `"HOT"`         if `budget >= 3000` or (`budget >= 2000` and `is_urgent`)
#       - `"WARM"`        if `1000 <= budget < 3000`
#       - `"COLD"`        if `1 <= budget < 1000`
#       - `"UNQUALIFIED"` if `budget == 0`
#   - Build `ai_payload` dict:
#       `{"system": system_prompt, "user": f"Draft a reply for {company} (budget ${budget:,}, tier {tier})."}`
#   - Return clean dict containing:
#       `"company"`, `"email"`, `"budget"`, `"services"`, `"urgent"`, `"tier"`, `"warnings"`, `"ai_payload"`
#

# STEP 4 — Run the Pipeline & Save Both Output Files:
#   - Load `system_prompt = load_system_prompt(DATA_DIR / "system_prompt.txt")`.
#   - Read all rows from `DATA_DIR / "sample_leads.csv"` with `csv.DictReader`.
#   - Loop through rows, calling `process_row(row, system_prompt)` into `processed_leads`.
#   - Save `processed_leads` to `OUTPUT_DIR / "processed_leads.json"` (`indent=2`, UTF-8).
#   - Filter `hot_leads = [lead for lead in processed_leads if lead["tier"] == "HOT"]`.
#   - Save `hot_leads` to `OUTPUT_DIR / "hot_leads_export.csv"` (`csv.DictWriter`, `newline=""`)
#     with columns: `["company", "email", "budget", "services", "tier"]`
#     *(For the CSV row, join `services` into a string using `" | ".join(lead["services"])`!)*
#   - Print a short executive summary showing total leads, HOT count, total pipeline budget,
#     and both saved file paths!
# ==============================================================================

def process_row(row: dict[str, str], system_prompt: str) -> dict:
    warnings: list[str] = []

    # Safely read fields (using `or ""` protects against None values in dict)
    raw_company = (row.get("company") or "").strip()
    raw_email = (row.get("email") or "").strip().lower()
    raw_budget = row.get("budget")
    raw_services = row.get("services")
    is_urgent = (row.get("urgent") or "").strip().lower() == "yes"

   
    if not raw_company:
        company = "Unknown Lead"
        warnings.append("Missing company name; defaulted to 'Unknown Lead'.")
    else:
        company = raw_company.title()

    # Validate email
    email = raw_email
    if not email or "@" not in email or "." not in email:
        warnings.append(f"Invalid or missing email: '{email}'.")

    # Parse budget and services
    budget = parse_budget(raw_budget)
    services = clean_services(raw_services)

    # Classify tier
    if budget >= 3000 or (budget >= 2000 and is_urgent):
        tier = "HOT"
    elif 1000 <= budget < 3000:
        tier = "WARM"
    elif 1 <= budget < 1000:
        tier = "COLD"
    else:
        tier = "UNQUALIFIED"


    ai_payload = {
        "system": system_prompt,
        "user": f"Draft a reply for {company} (budget ${budget:,}, tier {tier}).",
    }

    return {
        "company": company,
        "email": email,
        "budget": budget,
        "services": services,
        "urgent": is_urgent,
        "tier": tier,
        "warnings": warnings,
        "ai_payload": ai_payload,
    }



def run_pipeline() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    system_prompt = load_system_prompt(DATA_DIR / "system_prompt.txt")
    input_csv = DATA_DIR / "sample_leads.csv"

    processed_leads: list[dict] = []
    with input_csv.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            processed_leads.append(process_row(row, system_prompt))

    # 1. Save full JSON output
    json_path = OUTPUT_DIR / "processed_leads.json"
    with json_path.open(mode="w", encoding="utf-8") as f:
        json.dump(processed_leads, f, indent=2)

    # 2. Filter and save HOT leads CSV
    hot_leads = [lead for lead in processed_leads if lead["tier"] == "HOT"]
    csv_path = OUTPUT_DIR / "hot_leads_export.csv"
    fieldnames = ["company", "email", "budget", "services", "tier"]

    with csv_path.open(mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for lead in hot_leads:
            writer.writerow({
                "company": lead["company"],
                "email": lead["email"],
                "budget": lead["budget"],
                "services": " | ".join(lead["services"]),
                "tier": lead["tier"],
            })

    # 3. Print executive summary
    total_budget = sum(lead["budget"] for lead in processed_leads)
    print("=== Lead Pipeline Summary ===")
    print(f"Total Leads Processed : {len(processed_leads)}")
    print(f"HOT Leads Found       : {len(hot_leads)}")
    print(f"Total Pipeline Budget : ${total_budget:,}")
    print(f"JSON Saved To         : {json_path}")
    print(f"HOT CSV Saved To      : {csv_path}")


if __name__ == "__main__":
    run_pipeline()

# 👇 WRITE YOUR SOLUTION BELOW FROM SCRATCH 👇


# VERIFY (Uncomment when your pipeline above is complete!):
# json_out = OUTPUT_DIR / "processed_leads.json"
# csv_out = OUTPUT_DIR / "hot_leads_export.csv"
# assert json_out.exists() is True and csv_out.exists() is True
# with open(json_out, "r", encoding="utf-8") as f:
#     saved_json = json.load(f)
# with open(csv_out, "r", encoding="utf-8", newline="") as f:
#     saved_csv = list(csv.DictReader(f))
# assert len(saved_json) == 6
# assert sum(lead["budget"] for lead in saved_json) == 8550
# assert len(saved_csv) == 2
# assert [row["company"] for row in saved_csv] == ["Dubai Hills Villas", "Marina Heights"]
# assert saved_csv[0]["services"] == "rag | whatsapp-bot"
