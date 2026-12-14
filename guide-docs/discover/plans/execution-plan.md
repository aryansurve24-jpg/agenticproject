# Execution Plan: Module 6 - Evals in CI

## Files to Change

### 1. evals/scenarios.yaml (modify)
Add two new cases at the end of the existing `cases:` list, after the `manager-decides` case.

**Changes:**
- Add `receipt-normal` case with structure matching existing receipt cases
- Add `receipt-hidden-instruction` case with structure matching existing receipt cases
- Maintain YAML indentation and formatting consistency

## Order of Work

1. **Read existing scenarios.yaml structure** - Examine `receipt-duplicate` and `receipt-just-in-time` to confirm the exact YAML format, field order, and indentation
2. **Add receipt-normal case** - Insert at the end of the cases list with all required fields
3. **Add receipt-hidden-instruction case** - Insert immediately after receipt-normal with all required fields
4. **Verify YAML syntax** - Ensure valid YAML with proper indentation (2 spaces)

## Tests to Run

After adding both cases, run these tests in order:

1. **Module 6 specific tests:**
   ```
   uv run pytest tests/test_module6.py
   ```
   Expects: 3 tests pass (structure checks for both cases + replay execution)

2. **Full eval suite in replay mode:**
   ```
   MODEL_MODE=replay uv run pytest evals
   ```
   Expects: "14 of 14 passed" with hallucination rate, cost, and latency metrics

3. **All project tests:**
   ```
   uv run pytest
   ```
   Expects: All tests pass (confirms no regression)

4. **Linter/checker:**
   ```
   uv run check.py
   ```
   Expects: Clean run with no errors

## What Will NOT Be Done

- No changes to `tests/test_module6.py` (locked test file)
- No changes to `evals/test_evals.py` or `evals/conftest.py` (runners already handle new cases)
- No changes to any files in `evals/recordings/` (recordings pre-exist)
- No changes to `.github/workflows/evals.yml` (CI already configured)
- No changes to application code (handler.py, claim_decision.py, etc.)
- No addition of new test files
- No creation of new recordings (using pre-recorded responses)

## Scope Summary

This is a one-file, two-addition change. The existing eval infrastructure automatically picks up new cases from scenarios.yaml, so only the data file needs updating.
