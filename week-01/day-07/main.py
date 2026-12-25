# ==============================================================================
# WEEK 1 PROJECT — Module 3: `main.py` (CLI Runner & File Exporter)
# ==============================================================================
# Target Time: ~50 mins
#
# REQUIREMENTS:
# 1. Anchor `BASE_DIR = Path(__file__).parent` and call `load_dotenv(BASE_DIR / ".env")`.
# 2. Read thresholds from `.env` safely using `os.getenv(...)` with defaults:
#    - `HOT_BUDGET_THRESHOLD` (int, default 3000)
#    - `HOT_URGENT_THRESHOLD` (int, default 2000)
#    - `WARM_BUDGET_THRESHOLD` (int, default 1000)
#    - `DEFAULT_MODEL` (str, default `"gemini-2.5-flash"`)
#    - `DEFAULT_MIN_BUDGET` (int, default 0)
# 3. Parse CLI flags with `argparse`:
#    - `--input`       (default: `str(BASE_DIR / "data" / "dubai_leads.csv")`)
#    - `--output-json` (default: `str(BASE_DIR / "output" / "leads_report.json")`)
#    - `--output-csv`  (default: `str(BASE_DIR / "output" / "hot_leads.csv")`)
#    - `--min-budget`  (`type=int`, default: `None` — falls back to `DEFAULT_MIN_BUDGET`!)
# 4. Read the input CSV with `csv.DictReader` (`encoding="utf-8"`, `newline=""`).
#    - Handle `FileNotFoundError` cleanly with a friendly error message and `return`!

# 5. Create `pipeline = LeadPipeline(...)` and call `pipeline.ingest_row(row)` for every row.
# 6. Apply `filtered = pipeline.filter_by_budget(min_budget)`.

# 7. Ensure parent output folders exist (`out_json.parent.mkdir(parents=True, exist_ok=True)`).
# 8. Save JSON report to `--output-json` (`indent=2`, `ensure_ascii=False`) shaped like:
#    {
#        "summary": {
#            "raw_rows": len(rows),
#            "clean_leads": len(pipeline),
#            "exported_leads": len(filtered),
#            "duplicates_skipped": pipeline.duplicates_skipped,
#            "invalid_skipped": pipeline.invalid_skipped,
#            "hot_count": len(pipeline.hot_leads()),
#            "total_budget": pipeline.total_budget(),
#            "exported_budget": sum(lead.budget for lead in filtered),
#        },
#        "leads": [lead.to_dict() for lead in filtered],
#    }
# 9. Save ONLY `"HOT"` leads from `filtered` to `--output-csv` using `csv.DictWriter`
#    (`newline=""`, `encoding="utf-8"`, `writeheader()`, `[l.to_csv_row() for l in filtered if l.tier == "HOT"]`).
#    Columns: `["company", "email", "phone", "budget", "services", "tier", "recommended_model"]`.
# 10. Print a crisp executive terminal summary showing every lead (`print(lead)`),
#     counts (raw, clean, duplicates, invalid, hot), total budget (`$:,`), and saved file paths!
# 11. Put startup call inside `if __name__ == "__main__": main()`.
# ==============================================================================

import argparse
import csv
import json
import os
from pathlib import Path
from dotenv import load_dotenv
from models import LeadPipeline

# 👇 WRITE YOUR CLI IMPLEMENTATION BELOW 👇
BASE_DIR = Path(__file__).parent
DATA_DIR: Path = BASE_DIR / "data"
OUTPUT_DIR: Path = BASE_DIR / "output"

load_dotenv(BASE_DIR / ".env")

HOT_BUDGET_THRESHOLD = int(os.getenv("HOT_BUDGET_THRESHOLD") or 3000)
HOT_URGENT_THRESHOLD = int(os.getenv("HOT_URGENT_THRESHOLD") or 2000)
WARM_BUDGET_THRESHOLD = int(os.getenv("WARM_BUDGET_THRESHOLD") or 1000)
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL") or "gemini-2.5-flash"
DEFAULT_MIN_BUDGET = int(os.getenv("DEFAULT_MIN_BUDGET") or 0)

def main():
    parser = argparse.ArgumentParser(description = "Process and filter the leads")
    parser.add_argument(
    "--input",
    default = str(BASE_DIR / "data" / "dubai_leads.csv"),
    help = "Path to the input csv file",
)

    parser.add_argument(
    "--output-json",
    default = str(BASE_DIR / "output" / "leads_report.json"),
    help = "Path to the output json file",
)
    parser.add_argument(
    "--output-csv",
    default = str(BASE_DIR / "output" / "hot_leads.csv"),
    help = "Path to the output csv file ",
)
    parser.add_argument(
    "--min-budget",
    type = int,
    default = None,
    help="Minimum budget filter (falls back to DEFAULT_MIN_BUDGET)",
)
    args = parser.parse_args()

    min_budget = DEFAULT_MIN_BUDGET if args.min_budget is None else args.min_budget

    input_path = Path(args.input)

    try:
        with open(input_path, "r", encoding="utf-8", newline="") as f:
            raw_leads = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Error: Input file not found at '{input_path}'. Please check the path and try again.")
        return

    pipeline = LeadPipeline(
        hot_threshold=HOT_BUDGET_THRESHOLD,
        hot_urgent_threshold=HOT_URGENT_THRESHOLD,
        warm_threshold=WARM_BUDGET_THRESHOLD,
        default_model=DEFAULT_MODEL,
    )
    for row in raw_leads:
        pipeline.ingest_row(row)

    filtered = pipeline.filter_by_budget(min_budget)

    out_json = Path(args.output_json)
    out_csv = Path(args.output_csv)

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_csv.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "summary": {
            "raw_rows": len(raw_leads),
            "clean_leads": len(pipeline),
            "exported_leads": len(filtered),
            "duplicates_skipped": pipeline.duplicates_skipped,
            "invalid_skipped": pipeline.invalid_skipped,
            "hot_count": len(pipeline.hot_leads()),
            "total_budget": pipeline.total_budget(),
            "exported_budget": sum(lead.budget for lead in filtered),
        },
        "leads": [lead.to_dict() for lead in filtered],
    }

    with open(out_json,"w",encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    csv_columns = [
        "company",
        "email",
        "phone",
        "budget",
        "services",
        "tier",
        "recommended_model",
    ]
    hot_rows = [l.to_csv_row() for l in filtered if l.tier == "HOT"]
    with open(out_csv, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_columns)
        writer.writeheader()
        writer.writerows(hot_rows)

    print("\n--- PROCESSED LEADS ---")
    for lead in filtered:
        print(lead)

    print("\n=== EXECUTIVE SUMMARY ===")
    print(f"Raw Rows:           {len(raw_leads)}")
    print(f"Clean Leads:        {len(pipeline)}")
    print(f"Duplicates Skipped: {pipeline.duplicates_skipped}")
    print(f"Invalid Skipped:    {pipeline.invalid_skipped}")
    print(f"Hot Leads:          {len(pipeline.hot_leads())}")
    print(f"Total Budget:       ${pipeline.total_budget():,}")
    print(f"JSON Report Saved:  {out_json}")
    print(f"Hot CSV Saved:      {out_csv}")

if __name__ == "__main__":
    main()
