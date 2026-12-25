# ==============================================================================
# WEEK 1 PROJECT — Module 2: `models.py` (OOP `Lead` & `LeadPipeline` Classes)
# ==============================================================================
# Target Time: ~50 mins
# Import your cleaning functions from `cleaners.py` at the top:
#   from cleaners import clean_html_text, normalize_phone, extract_first_email, parse_smart_budget, clean_services
#
# ------------------------------------------------------------------------------
# CLASS 1: `Lead`
# ------------------------------------------------------------------------------
# Represents ONE cleaned, validated, scored business lead!
# - `__init__(self, company: str, email: str | None, phone: str, budget: int, services: list[str], urgent: bool, note: str, tier: str, recommended_model: str, warnings: list[str] | None = None) -> None`
#   - Store every parameter on `self.` (use `[] if warnings is None else warnings.copy()`!).
# - `to_dict(self) -> dict`:
#   - Returns a JSON-ready dictionary containing all fields:
#     `"company"`, `"email"`, `"phone"`, `"budget"`, `"services"`, `"urgent"`, `"note"`, `"tier"`, `"recommended_model"`, `"warnings"`.
# - `to_csv_row(self) -> dict`:
#   - Returns a flat dictionary ready for `csv.DictWriter`:
#     `"company"`, `"email"`, `"phone"`, `"budget"`, `"services"` (joined by `" | "`), `"tier"`, `"recommended_model"`.
# - `__str__(self) -> str`:
#   - Returns `f"[{self.tier}] {self.company} | ${self.budget:,} | {len(self.services)} services"`.
#

# ------------------------------------------------------------------------------
# CLASS 2: `LeadPipeline`
# ------------------------------------------------------------------------------
# Processes an entire batch of raw CSV row dicts!
# - `__init__(self, hot_threshold: int = 3000, hot_urgent_threshold: int = 2000, warm_threshold: int = 1000, default_model: str = "gemini-2.5-flash") -> None`:
#   - Save thresholds & `default_model` on `self.`.
#   - Initialize: `self.leads: list[Lead] = []`, `self.seen_emails: set[str] = set()`,
#     `self.duplicates_skipped: int = 0`, `self.invalid_skipped: int = 0`.
#

# - `_classify_tier(self, budget: int, urgent: bool) -> str`:
#   - `"HOT"`         if `budget >= self.hot_threshold` or (`budget >= self.hot_urgent_threshold` and `urgent`)
#   - `"WARM"`        if `self.warm_threshold <= budget < self.hot_threshold`
#   - `"COLD"`        if `1 <= budget < self.warm_threshold`
#   - `"UNQUALIFIED"` otherwise
#

     
# - `_select_model(self, tier: str) -> str`:
#   - `"HOT"`  -> `"claude-3.7-sonnet"`
#   - `"WARM"` -> `"gpt-4o-mini"`
#   - Otherwise -> `self.default_model`
#


# - `ingest_row(self, row: dict[str, str]) -> Lead | None`:
#   - Create fresh `warnings: list[str] = []` inside the method!
#   - Clean `company = clean_html_text(row.get("company")).title()` (if empty: `"Unknown Lead"` + warning).
#   - Clean `note = clean_html_text(row.get("note"))`.
#   - Clean `phone = normalize_phone(row.get("phone"))`.
#   - Extract `email = extract_first_email(row.get("email"))`; if `None`, fallback to `extract_first_email(note)`.
#   - If `email is None and not phone`: increment `self.invalid_skipped += 1` and return `None`.
#   - If `email is not None and email in self.seen_emails`: increment `self.duplicates_skipped += 1` and return `None`.
#   - If `email is not None`: `self.seen_emails.add(email)`.
#   - Parse `budget = parse_smart_budget(row.get("budget"))`, `services = clean_services(row.get("services"))`,
#     `urgent = (row.get("urgent") or "").strip().lower() in ("yes", "true", "1")`.
#   - Compute `tier = self._classify_tier(budget, urgent)` and `model = self._select_model(tier)`.
#   - Build `lead = Lead(...)`, append to `self.leads`, and return `lead`.
#
# - `hot_leads(self) -> list[Lead]`:
#   - Returns `[lead for lead in self.leads if lead.tier == "HOT"]`.
#
# - `filter_by_budget(self, min_budget: int) -> list[Lead]`:
#   - Returns `[lead for lead in self.leads if lead.budget >= min_budget]`.
#

# - `total_budget(self) -> int`:
#   - Returns `sum(lead.budget for lead in self.leads)`.
#

# - `__len__(self) -> int`:
#   - Returns `len(self.leads)`.
# ==============================================================================

from cleaners import (
    clean_html_text,
    normalize_phone,
    extract_first_email,
    parse_smart_budget,
    clean_services,
)

# 👇 WRITE `Lead` AND `LeadPipeline` BELOW 👇
class Lead:
    def __init__(self, company: str, email: str | None, phone: str, budget: int, services: list[str], urgent: bool, note: str, tier: str, recommended_model: str, warnings: list[str] | None = None) -> None:
        self.company = company
        self.email = email
        self.phone = phone
        self.budget = budget
        self.services = services
        self.urgent = urgent
        self.note = note
        self.tier = tier
        self.recommended_model = recommended_model
        self.warnings = []  if warnings is None else warnings.copy()

    def to_dict(self) -> dict:
        return {
      "company": self.company,
      "email": self.email,
      "phone": self.phone,
      "budget": self.budget,
      "services": self.services,
      "urgent": self.urgent,
      "note": self.note,
      "tier": self.tier,
      "recommended_model": self.recommended_model,
      "warnings": self.warnings,
  
        }
    def to_csv_row(self) -> dict:
          return {
      "company": self.company,
      "email": self.email or "",
      "phone": self.phone,
      "budget": self.budget,
      "services": " | ".join(self.services),
      "tier": self.tier,
      "recommended_model": self.recommended_model,
          }

    def __str__(self) -> str:
        return f"[{self.tier}] {self.company} | ${self.budget:,} | {len(self.services)} services"


class LeadPipeline:
    def __init__(self, hot_threshold: int = 3000, hot_urgent_threshold: int = 2000, warm_threshold: int = 1000, default_model: str = "gemini-2.5-flash") -> None:
            self.hot_threshold = hot_threshold  
            self.hot_urgent_threshold = hot_urgent_threshold 
            self.warm_threshold = warm_threshold 
            self.default_model = default_model
            
            self.leads: list[Lead] = []
            self.seen_emails: set[str] = set()
            self.duplicates_skipped: int = 0
            self.invalid_skipped: int = 0

    def _classify_tier(self, budget: int, urgent: bool) -> str:
        if budget >= self.hot_threshold or (budget >= self.hot_urgent_threshold and urgent ):
            return "HOT"
        elif self.warm_threshold <= budget < self.hot_threshold:
            return "WARM"
        elif 1 <= budget < self.warm_threshold:
            return "COLD"
        else:
            return "UNQUALIFIED"

    def _select_model(self, tier: str) -> str:
     if tier == "HOT" :
            return "claude-3.7-sonnet"
     if tier == "WARM" :
            return "gpt-4o-mini"
     else:
            return self.default_model

    def ingest_row(self, row: dict[str, str]) -> Lead | None:
        warnings: list[str] = []
        company = clean_html_text(row.get("company")).title()
        if not company:
            company = "Unknown Lead"
            warnings.append("Missing company name; defaulted to 'Unknown Lead'")

        note = clean_html_text(row.get("note"))
        phone = normalize_phone(row.get("phone"))

        email = extract_first_email(row.get("email"))
        if email is None:
            email = extract_first_email(note)

        if email is None and not phone:
            self.invalid_skipped += 1
            return None

        if email is not None and email in self.seen_emails:
            self.duplicates_skipped += 1
            return None

        if email is not None:
            self.seen_emails.add(email)

        budget = parse_smart_budget(row.get("budget"))
        services = clean_services(row.get("services"))
        urgent = (row.get("urgent") or "").strip().lower() in ("yes", "true", "1")
        tier = self._classify_tier(budget, urgent)
        model = self._select_model(tier)

        lead = Lead(
            company=company,
            email=email,
            phone=phone,
            budget=budget,
            services=services,
            urgent=urgent,
            note=note,
            tier=tier,
            recommended_model=model,
            warnings=warnings,
        )
        self.leads.append(lead)
        return lead

    def __len__(self) -> int:
        return len(self.leads)

    def hot_leads(self) -> list[Lead]:
        return [lead for lead in self.leads if lead.tier == "HOT"]

    def total_budget(self) -> int:
        return sum(lead.budget for lead in self.leads)

    def filter_by_budget(self, min_budget: int) -> list[Lead]:
        return [lead for lead in self.leads if lead.budget >= min_budget]