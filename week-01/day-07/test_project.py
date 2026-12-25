# ==============================================================================
# WEEK 1 PROJECT — Automated Self-Check Suite (`test_project.py`)
# ==============================================================================
# Uncomment each section as you finish its module, SAVE, and run:
#   python test_project.py
# ==============================================================================

import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

print("--- Running Week 1 Project Checks ---")

# --- STEP 1 CHECK: `cleaners.py` (uncomment after finishing cleaners.py) ---
from cleaners import (
    clean_html_text,
    normalize_phone,
    extract_first_email,
    parse_smart_budget,
    clean_services,
)
assert clean_html_text("<p><b>Dubai</b>  Hills</p>") == "Dubai Hills"
assert clean_html_text(None) == ""
assert normalize_phone("+971 (50) 123-4567") == "971501234567"
assert normalize_phone("invalid") == ""
assert extract_first_email("Mail Sales@Marina.AE!") == "sales@marina.ae"
assert extract_first_email("no email") is None
assert parse_smart_budget("$3,500") == 3500
assert parse_smart_budget("2.5k") == 2500
assert parse_smart_budget("AED 1,800") == 1800
assert parse_smart_budget("N/A") == 0
assert parse_smart_budget("-500") == 0
assert clean_services(" RAG , , crm ") == ["rag", "crm"]
assert clean_services(None) == []
print("[PASS] Step 1: cleaners.py")


# --- STEP 2 CHECK: `models.py` (uncomment after finishing models.py) ---
from models import Lead, LeadPipeline
with open(BASE_DIR / "data" / "dubai_leads.csv", "r", encoding="utf-8", newline="") as f:
    sample_rows = list(csv.DictReader(f))
pipe = LeadPipeline()
for r in sample_rows:
    pipe.ingest_row(r)
assert len(sample_rows) == 10
assert len(pipe) == 7
assert pipe.duplicates_skipped == 2
assert pipe.invalid_skipped == 1
assert len(pipe.hot_leads()) == 3
assert pipe.total_budget() == 15900
assert len(pipe.filter_by_budget(1000)) == 5
assert pipe.leads[0].company == "Dubai Hills Estates"
assert pipe.leads[0].recommended_model == "claude-3.7-sonnet"
assert pipe.leads[1].email == "sales@marina.ae"
assert pipe.leads[1].tier == "HOT"
assert "HOT" in str(pipe.leads[0])
print("[PASS] Step 2: models.py")


# --- STEP 3 CHECK: `main.py` output files (uncomment AFTER running `python main.py`) ---
json_file = BASE_DIR / "output" / "leads_report.json"
csv_file = BASE_DIR / "output" / "hot_leads.csv"
assert json_file.exists() is True
assert csv_file.exists() is True
with open(json_file, "r", encoding="utf-8") as f:
    report = json.load(f)
with open(csv_file, "r", encoding="utf-8", newline="") as f:
    hot_csv = list(csv.DictReader(f))
assert report["summary"]["raw_rows"] == 10
assert report["summary"]["clean_leads"] == 7
assert report["summary"]["duplicates_skipped"] == 2
assert report["summary"]["invalid_skipped"] == 1
assert report["summary"]["hot_count"] == 3
assert report["summary"]["total_budget"] == 15900
assert len(hot_csv) == 3
assert [row["company"] for row in hot_csv] == [
    "Dubai Hills Estates",
    "Marina Heights",
    "Downtown Luxe",
]
print("[PASS] Step 3: main.py outputs verified!")

print("--- Finished Week 1 Project Checks ---")
