# Module 3a: Requirements Verification Questions

## Questions

### 1. How should the tool handle an employee with no expense claims?
**Options:**
- A. Return an empty JSON list `[]`
- B. Return an error message
- C. Return `null`
- D. Other (please describe)

**Recommended:** A
**Why:** An empty list is cleaner than an error when the employee exists but has no data.

*[Answer]:A*

---

### 2. When reading CSV files, should the tool cache the data or read fresh each time?
**Options:**
- A. Read fresh from CSV each time (simpler, always current)
- B. Cache in memory for the MCP server's lifetime
- C. Build an index file like the handbook search
- D. Other (please describe)

**Recommended:** A
**Why:** For this module's scope, simplicity matters more than speed. Fresh reads keep the code straightforward.

*[Answer]:A*

---

### 3. What should happen if the CSV file is missing or unreadable?
**Options:**
- A. Raise an error that the tool reports to the model
- B. Log the error and return an empty list
- C. Let the exception bubble up unhandled
- D. Other (please describe)

**Recommended:** A
**Why:** The model needs to know when the data source has failed, so it can tell the user.

*[Answer]:A*

---

### 4. Should the tool validate that dates and amounts in the CSV are in the expected format?
**Options:**
- A. No, trust the CSV data as given (faster, simpler)
- B. Yes, validate and raise an error if malformed
- C. Yes, validate and skip bad rows with a log warning
- D. Other (please describe)

**Recommended:** A
**Why:** The CSV is synthetic test data under our control. Validation adds complexity for a problem we don't have.

*[Answer]:A*

---

### 5. The CSV has a `decided_by` field. Should this be included in the returned JSON?
**Options:**
- A. Yes, include all CSV fields in the result
- B. No, only include the fields the tests check
- C. Include it but rename it for clarity
- D. Other (please describe)

**Recommended:** A
**Why:** More data is better for the model; we can always remove fields later if they cause problems.

*[Answer]:A*

---

### 6. Should the tool's error message for a missing asker be technical or user-friendly?
**Options:**
- A. Technical: "No asker_id in request metadata"
- B. User-friendly: "Unable to identify who is asking for claims"
- C. Both: a user message plus technical details
- D. Other (please describe)

**Recommended:** A
**Why:** This error happens when the system misconfigures the call, not when a user does something wrong. The agent reading it needs technical details.

*[Answer]:C*

---

## Assumptions

1. **CSV format is stable:** The expense_claims.csv structure won't change during development.
2. **Employee IDs in CSV are trusted:** Every employee_id in the CSV is valid; we don't need to cross-check with employees.csv.
3. **No concurrency:** The CSV is read-only during operation; no other process writes to it.
4. **Date ordering:** "Newest first" means sorting by `expense_date` descending. If two claims share a date, any order among them is acceptable.
5. **Amount units:** All amounts in the CSV are already in rupees as integers or decimals; no currency conversion needed.
