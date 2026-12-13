# Module 3a: Execution Plan

## Files to Add or Change

### 1. `finnacle_mcp_server/server.py` (modify)
Add the `get_my_expense_claims` tool function following the pattern of `search_handbook`.

**Changes:**
- Add a Pydantic model `GetMyExpenseClaimsInput` with no fields (empty class)
- Add the `@mcp.tool()` decorated function `get_my_expense_claims`
- Read `asker_id` from `ctx.request_context.meta` using `getattr()`
- Validate asker_id is present and non-empty; raise error if missing
- Read `data/expense_claims.csv` using Python's csv module
- Filter rows where `employee_id` matches the asker_id
- Sort by `expense_date` descending (newest first)
- Return as JSON list of dictionaries with all 8 fields
- Log activity to stderr using the existing logger

**Why this file:** This is where all MCP tools are defined; it's the only application code file that changes.

## Tests to Write

**No new tests to write.** The locked test file `tests/test_module3a.py` already covers all requirements:
- Tool exists and is discoverable
- Takes no inputs
- Returns only the asker's claims
- Sorts newest first
- Includes all required fields
- Rejects calls without asker
- Returns empty list for unknown employees

**Verification commands:**
1. `uv run pytest tests/test_module3a.py` - run all 7 locked tests
2. `uv run tools_check.py --as E017` - manual check as E017
3. `uv run tools_check.py --as E012` - manual check as E012
4. `uv run check.py` - overall system health check

## What We Will Not Do

**Not in scope for this module:**
- No changes to the chat page or agent logic (that's module 3b)
- No authentication system changes (asker_id flow already works)
- No database or caching layer (CSV is sufficient)
- No data validation of CSV contents (trust the synthetic data)
- No error handling for malformed CSV (not required by tests)
- No cross-checking employee_id against employees.csv (not required)
- No additional security beyond asker_id filtering
- No performance optimization (CSV is small enough)

## Work Units

This module has **one unit of work**: implement the `get_my_expense_claims` tool in `server.py`.

The implementation is straightforward:
1. Define empty input model
2. Add tool function with proper decorator
3. Read and validate asker_id from context
4. Read CSV file
5. Filter and sort claims
6. Return JSON

**Estimated complexity:** Low - following existing pattern with simple CSV operations.
