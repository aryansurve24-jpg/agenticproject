# Module 3a: Code Generation Plan

## Implementation Steps

### Step 1: Define the empty input model
- [x] Create `GetMyExpenseClaimsInput` class inheriting from `BaseModel`
- [x] Leave the class body empty (use `pass`) - this ensures zero input parameters
- [x] Add a docstring explaining it validates no inputs are provided

**Why:** Pydantic will validate that the tool receives no arguments, enforcing security requirement GR1.

### Step 2: Define the tool function signature
- [x] Add `@mcp.tool()` decorator
- [x] Define function `get_my_expense_claims(ctx: Context) -> str`
- [x] Note: no input parameters beyond the Context - the AI model has no way to specify an employee

**Why:** The function signature with only `ctx` and no other parameters prevents the model from passing employee information.

### Step 3: Write the tool's docstring
- [x] Describe what the tool returns: "your own expense claims"
- [x] List all 8 fields: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on
- [x] Specify date format: YYYY-MM-DD
- [x] Specify amount unit: rupees
- [x] Specify sort order: newest first by expense_date
- [x] State explicitly: "Takes no input"

**Why:** The AI model reads this description to understand when and how to use the tool.

### Step 4: Read and validate the asker_id
- [x] Call `asker_id = asker_id_from(ctx)` to get the authenticated employee
- [x] Check if `asker_id` is None or empty string
- [x] If missing, raise `ValueError("No asker_id in request metadata")`
- [x] Log to stderr: `logger.info("get_my_expense_claims called by %s", asker_id)`

**Why:** This enforces guardrails GR1 and GR2 - authentication must exist before we read any data.

### Step 5: Read the expense claims CSV
- [x] Import `csv` module at top of file
- [x] Open `data/expense_claims.csv` with UTF-8 encoding
- [x] Use `csv.DictReader` to parse into dictionaries
- [x] Convert the reader to a list to work with the data

**Why:** DictReader gives us the field names automatically, making the code cleaner.

### Step 6: Filter claims for the authenticated employee
- [x] Use list comprehension to filter: `[row for row in rows if row["employee_id"] == asker_id]`
- [x] This ensures only the asker's claims are included

**Why:** This is the core security requirement GR3 - never leak other employees' data.

### Step 7: Sort claims by date, newest first
- [x] Use `sorted()` with `key=lambda row: row["expense_date"]`
- [x] Set `reverse=True` to get descending order (newest first)

**Why:** Requirement FR2 specifies newest first, making recent claims easier to find.

### Step 8: Return as JSON
- [x] Use `json.dumps(claims, ensure_ascii=False)` to serialize
- [x] Return the JSON string

**Why:** The MCP protocol expects string results; `ensure_ascii=False` preserves Unicode characters in vendor names.

### Step 9: Verify no stdout pollution
- [x] Confirm no `print()` statements exist in the new code
- [x] Only `logger.info()` or `logger.error()` to stderr are used

**Why:** Requirement NFR2 - stdout is reserved for MCP protocol messages.

## Code Location

All code goes in `finnacle_mcp_server/server.py`, after the existing comment:
```python
# Module 3a: add the get_my_expense_claims tool below this line.
```

## Checklist Before Moving to Code Writing

- [ ] All 9 steps have checkboxes
- [ ] Each step has a "Why" explanation
- [ ] Pattern matches existing `search_handbook` tool
- [ ] Security validations happen before data access
- [ ] No changes to other files
