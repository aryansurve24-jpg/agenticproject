# Module 4: Code Generation Plan

## Steps

- [x] **Step 1:** Import `datetime` at the top of `claim_rules.py` for date parsing and comparison

- [x] **Step 2:** Parse the expense_date string to a `datetime.date` object using `datetime.datetime.strptime(claim["expense_date"], "%Y-%m-%d").date()`

- [x] **Step 3:** Build the duplicate-detection set by iterating through `earlier_claims`, normalizing each vendor (strip, collapse spaces, lowercase), and creating a set of `(normalized_vendor, expense_date)` tuples

- [x] **Step 4:** Create a helper function `normalize_vendor(vendor)` that strips whitespace, collapses internal spaces to one, and converts to lowercase

- [x] **Step 5:** Check FIN-008 (duplicate) by normalizing the claim's vendor and looking up `(normalized_vendor, claim["expense_date"])` in the set. Record the check with rule_id "FIN-008", name "No duplicate claim", checked field describing what was compared, and passed bool

- [x] **Step 6:** Check FIN-003 (deadline) by computing `(today - expense_date).days` and comparing to `rules["max_age_days"]`. The check passes if days <= max_age_days. Record the check with rule_id "FIN-003", name "Within submission deadline", checked field showing the age and limit, and passed bool

- [x] **Step 7:** Check FIN-001 (meal limit) by looking up the grade in `rules["meal_limit"]`. If grade not found, check fails. If found, check passes if `claim["amount"] <= limit`. Record the check with rule_id "FIN-001", name "Within meal limit", checked field showing the amount vs limit for the grade, and passed bool

- [x] **Step 8:** Determine the decision and decided_by based on priority: if duplicate (FIN-008 failed), return "refused" with decided_by "FIN-008". Else if deadline failed (FIN-003), return "refused" with decided_by "FIN-003". Else if meal limit failed (FIN-001), return "manager_review" with decided_by "". Else all passed, return "approved" with decided_by "AUTO-001"

- [x] **Step 9:** Build and return the result dict with keys "decision", "decided_by", and "checks" (list of the three check dicts in order FIN-001, FIN-003, FIN-008)

- [ ] **Step 10:** Run `uv run pytest tests/test_module4.py` and verify all 11 tests pass

- [ ] **Step 11:** Run `uv run pytest` and verify all tests including earlier modules pass

- [ ] **Step 12:** Run the integration test: `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` and verify it shows "Approved automatically (AUTO-001)"

- [ ] **Step 13:** Run `uv run check.py` and verify every line passes
