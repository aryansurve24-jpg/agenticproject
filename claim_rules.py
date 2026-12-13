"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

import datetime
from datetime import date


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    
    def normalize_vendor(vendor: str) -> str:
        """Normalize vendor name: strip, collapse spaces, lowercase."""
        return " ".join(vendor.split()).lower()
    
    # Step 2: Parse expense_date to datetime.date
    expense_date = datetime.datetime.strptime(claim["expense_date"], "%Y-%m-%d").date()
    
    # Step 3: Build duplicate-detection set
    earlier_set = {
        (normalize_vendor(c["vendor"]), c["expense_date"]) 
        for c in earlier_claims
    }
    
    # Step 5: Check FIN-008 (duplicate)
    normalized_vendor = normalize_vendor(claim["vendor"])
    is_duplicate = (normalized_vendor, claim["expense_date"]) in earlier_set
    duplicate_check = {
        "rule_id": "FIN-008",
        "name": "No duplicate claim",
        "checked": f"vendor '{claim['vendor']}' on {claim['expense_date']}" + 
                   (f" matches an earlier claim" if is_duplicate else " is not a duplicate"),
        "passed": not is_duplicate
    }
    
    # Step 6: Check FIN-003 (deadline)
    age_days = (today - expense_date).days
    max_age = rules["max_age_days"]
    deadline_passed = age_days <= max_age
    deadline_check = {
        "rule_id": "FIN-003",
        "name": "Within submission deadline",
        "checked": f"{age_days} days old, limit is {max_age} days",
        "passed": deadline_passed
    }
    
    # Step 7: Check FIN-001 (meal limit)
    grade = claim["grade"]
    meal_limits = rules["meal_limit"]
    amount = claim["amount"]
    
    if grade in meal_limits:
        limit = meal_limits[grade]
        limit_passed = amount <= limit
        meal_check = {
            "rule_id": "FIN-001",
            "name": "Within meal limit",
            "checked": f"₹{amount:,.2f} against limit ₹{limit:,.2f} for grade {grade}",
            "passed": limit_passed
        }
    else:
        # No known limit for this grade
        meal_check = {
            "rule_id": "FIN-001",
            "name": "Within meal limit",
            "checked": f"grade '{grade}' has no meal limit defined",
            "passed": False
        }
    
    # Step 9: Build checks list in order FIN-001, FIN-003, FIN-008
    checks = [meal_check, deadline_check, duplicate_check]
    
    # Step 8: Determine decision and decided_by (priority order)
    if is_duplicate:
        decision = "refused"
        decided_by = "FIN-008"
    elif not deadline_passed:
        decision = "refused"
        decided_by = "FIN-003"
    elif not meal_check["passed"]:
        decision = "manager_review"
        decided_by = ""
    else:
        # All three checks passed
        decision = "approved"
        decided_by = "AUTO-001"
    
    return {
        "decision": decision,
        "decided_by": decided_by,
        "checks": checks
    }
