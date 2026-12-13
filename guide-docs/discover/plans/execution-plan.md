# Module 4 Execution Plan

## Files to Change

### 1. `claim_rules.py`
Fill in the `decide_claim()` function body. This is the only application code change. The function signature and docstring stay as given.

**Changes:**
- Parse the expense_date string to a `datetime.date` object
- Build a set of (normalized_vendor, expense_date) pairs from `earlier_claims` for duplicate detection
- Check FIN-008 (duplicate): look up (normalized_vendor, expense_date) in the set
- Check FIN-003 (deadline): compare (today - expense_date).days <= 30
- Check FIN-001 (meal limit): check if grade exists in rules["meal_limit"] and amount <= limit
- Determine decision and decided_by based on which checks passed, following priority order
- Return the structured result with all three checks

**Vendor normalization:** Strip whitespace, collapse internal spaces to single space, convert to lowercase.

## Tests to Run

### Unit tests (locked, must pass as-is)
1. `uv run pytest tests/test_module4.py` — the 11 tests for decide_claim
2. `uv run pytest` — all tests including earlier modules

### Integration test
3. `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` — should show "Approved automatically (AUTO-001)"

### Security and style check
4. `uv run check.py` — must pass every line

## What Will Not Be Done

- No changes to any other file (claim_decision.py, receipt_reader.py, receipt_flow.py, claims_store.py, handler.py, tests/test_module4.py)
- No new features beyond the three rules (FIN-001, FIN-003, FIN-008)
- No configuration or database changes
- No changes to the test file (it is locked)

## Order of Work

1. Write the implementation in `claim_rules.py`
2. Run all four test commands and verify they pass
3. If any test fails, fix and re-run
4. When all tests pass, move to Finish stage
