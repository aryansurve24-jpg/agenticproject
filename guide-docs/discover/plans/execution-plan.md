# Execution plan for Module 5

## Files to change

**1. `links.py`** (the only file I will modify)
- Fill in `sign()` function (uses `hmac` and `hashlib`)
- Fill in `make_token()` function (builds the four-part token string)
- Fill in `check_token()` function (validates form, signature, and expiry)
- Fill in `record_decision()` function (atomic UPDATE with WHERE guard)

## Files that stay unchanged

- `approvals.py` (given: manages the key and transactions)
- `approval_pages.py` (given: the web UI)
- `tests/test_module5.py` (locked: cannot modify)
- All other existing files

## Tests I will run

1. **Module 5 unit tests:** `uv run pytest tests/test_module5.py -v` to verify all four functions work correctly
2. **All tests:** `uv run pytest` to ensure no regression in earlier modules
3. **Integration test 1:** `uv run approvals.py list` to see waiting claims with links
4. **Integration test 2:** `uv run approvals.py decide "<approve_link>"` to record a decision, then run it again to verify "already recorded"
5. **Code quality:** `uv run check.py` to verify formatting and style

## What I will not do

- Modify any given files (`approvals.py`, `approval_pages.py`, `tests/test_module5.py`)
- Add logging or print statements (the key must never be printed)
- Add any new files (unless I want extra tests in a separate test file, which I don't need)
- Add features beyond the four required functions
- Commit anything (that happens at Finish stage after your approval)

## Work order

1. Implement `sign()` - the foundation for all signatures
2. Implement `make_token()` - uses `sign()` to build tokens
3. Implement `check_token()` - validates tokens using `sign()` for comparison
4. Implement `record_decision()` - the atomic database UPDATE
5. Run all tests and fix any issues

This is straightforward: four functions in one file, well-defined by the docstrings and locked tests.
