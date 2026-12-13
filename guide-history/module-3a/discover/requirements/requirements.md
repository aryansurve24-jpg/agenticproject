# Module 3a: Requirements

## Goal

Add a secure `get_my_expense_claims` tool to the FinnacleDesk MCP server that returns an employee's own expense claims, ensuring employees can never see other employees' data.

## Functional Requirements

### FR1: Return claims for the authenticated employee only
The tool returns all expense claims belonging to the employee identified in the request metadata (`asker_id`), filtered from `data/expense_claims.csv`.

**Test:** `uv run pytest tests/test_module3a.py::test_an_employee_sees_only_their_own_claims` verifies that employee E017 sees only claim EXP-0033.

### FR2: Sort claims newest first
Claims are sorted by `expense_date` in descending order (most recent date first).

**Test:** `uv run pytest tests/test_module3a.py::test_claims_come_newest_first` verifies that E012's claims appear as EXP-0031 (Dec 2) then EXP-0027 (Nov 20).

### FR3: Return complete claim data as JSON
Each claim includes all 8 fields from the CSV: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount`, `status`, `decided_by`, `submitted_on`. Dates are in YYYY-MM-DD format, amounts are in rupees.

**Test:** `uv run pytest tests/test_module3a.py::test_each_claim_has_the_described_fields` verifies all fields are present and dates are formatted correctly.

### FR4: Accept no input parameters
The tool has zero input parameters. The AI model cannot specify an employee ID or any filter.

**Test:** `uv run pytest tests/test_module3a.py::test_the_tool_takes_no_inputs` verifies the tool's input schema has no properties.

### FR5: Handle employees with no claims
If the employee exists but has no claims, return an empty JSON list `[]`.

**Test:** `uv run pytest tests/test_module3a.py::test_an_unknown_employee_gets_no_claims` verifies that E999 receives an empty list.

## Guardrails (Security Requirements)

### GR1: Asker identity comes from system metadata only
The `asker_id` **must** come from `ctx.request_context.meta.asker_id`, set by `mcp_runtime.py`. The tool **must not** accept employee ID as an input parameter. If the `asker_id` is missing, None, or an empty string, the tool **must** raise an error.

**How enforced:** 
- Use a Pydantic input model with no fields
- Read asker with `getattr(ctx.request_context.meta, "asker_id", None)`
- Validate that asker_id is present and non-empty; raise error if missing or wrong
- Never read employee ID from tool arguments

**Test:** `uv run pytest tests/test_module3a.py::test_the_tool_takes_no_inputs` confirms no input parameters exist. `test_a_call_with_no_asker_is_refused` confirms error raised when asker is missing.

### GR2: Reject calls without authentication
If `asker_id` is missing from metadata (None or empty), the tool **must** raise an error stating the asker is missing.

**How enforced:**
- Check if `asker_id` is None or empty string
- Raise a descriptive error before reading any data

**Test:** `uv run pytest tests/test_module3a.py::test_a_call_with_no_asker_is_refused` verifies the tool fails with an error mentioning "asker".

### GR3: Never leak other employees' data
The tool **must** filter claims to match only the authenticated employee's `employee_id`.

**How enforced:**
- Filter CSV rows where `employee_id == asker_id`
- Use list comprehension or CSV filtering on the authenticated ID

**Test:** `uv run pytest tests/test_module3a.py::test_an_employee_sees_only_their_own_claims` and `test_claims_come_newest_first` verify only matching claims return.

## Non-Functional Requirements

### NFR1: Clear tool description for AI model
The tool's docstring describes what it returns, the format of each field, and that it takes no input, so the AI model can use it correctly.

**Test:** Manual review of the docstring during code review.

### NFR2: Use only standard error for logging
All logging goes to `stderr` to avoid breaking the MCP protocol on `stdout`.

**Test:** `uv run check.py` and successful pytest execution confirm no stdout pollution.

### NFR3: Read CSV fresh each call
The tool reads `data/expense_claims.csv` on every invocation (no caching), keeping the implementation simple and data current.

**Test:** Implicit in all tests; the tool works without complex state management.
