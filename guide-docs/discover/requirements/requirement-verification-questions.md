# Module 4: Requirement Verification Questions

## Questions

### 1. If a claim fails the meal limit check (FIN-001), should it be "manager_review" or immediate "refused"?

The tests show over-the-limit goes to "manager_review", which makes sense because a manager might approve an exception (the handbook mentions FIN-011 allows over-limit items with manager approval and a reason).

**Recommended:** A. "manager_review" (lets a person decide on exceptions)

Options:
- A. "manager_review" — over the limit needs a person to decide
- B. "refused" — over the limit is automatic rejection
- C. Other (please describe)

**[Answer]: A**

### 2. When the grade has no limit in the rule card (empty grade or grade not found), what decision?

The tests show grade "" should go to "manager_review". This means we can't approve something we don't have a limit for.

**Recommended:** A. "manager_review" (can't approve without a known limit)

Options:
- A. "manager_review" — no approval without a known limit
- B. "refused" — missing data means rejection
- C. Other (please describe)

**[Answer]: A**

### 3. For the "checked" field in each check result, what level of detail?

The tests verify that `check["checked"]` is not empty and that `check["passed"]` is a boolean. I need to know what you want to see in the "checked" field.

**Recommended:** B. Show the comparison clearly (e.g., "₹2,600 against limit ₹2,500 for grade 3")

Options:
- A. Brief (e.g., "amount vs limit")
- B. Show the comparison clearly (e.g., "₹2,600 against limit ₹2,500 for grade 3")
- C. Other (please describe)

**[Answer]: B**

### 4. Should the duplicate check use the vendor exactly as given, or normalized?

The task says "comparing vendors without regard to capitals or extra spaces". The test confirms this: "CAFE AROMA" matches "Cafe  Aroma ".

**Recommended:** A. Normalize (strip, collapse spaces, lowercase)

Options:
- A. Normalize (strip, collapse spaces, lowercase) for comparison
- B. Use vendor exactly as given
- C. Other (please describe)

**[Answer]:c normalize(collapse spaces, uppercase)**

### 5. The rule order matters for the "decided_by" field. When multiple rules fail, which wins?

The docstring says "in this order" (FIN-001, FIN-003, FIN-008), and one test confirms "a duplicate wins over the deadline". This means FIN-008 is checked first even though the docstring lists it last.

**Recommended:** A. Check in reverse order: FIN-008 (duplicate), then FIN-003 (deadline), then FIN-001 (meal limit)

Options:
- A. Check in reverse order: FIN-008 (duplicate) first, then FIN-003 (deadline), then FIN-001 (meal limit)
- B. Check in the docstring order: FIN-001, then FIN-003, then FIN-008
- C. Other (please describe)

**[Answer]:B**

### 6. What should the "checked" field say for the duplicate check when no earlier claims exist?

**Recommended:** B. "No earlier claims found, not a duplicate"

Options:
- A. "0 earlier claims"
- B. "No earlier claims found, not a duplicate"
- C. Other (please describe)

**[Answer]:B**

---

## Assumptions I'm making

1. **Date comparison**: The expense_date comes in as a string "YYYY-MM-DD", and I'll parse it to `datetime.date` for comparison with `today`.

2. **Vendor normalization**: For the duplicate check, I'll normalize vendors by stripping whitespace, collapsing internal spaces to one, and converting to lowercase. So "Cafe  Aroma " becomes "cafe aroma".

3. **Set building**: I'll build the set of (normalized_vendor, expense_date) pairs once at the start, before any checks run. The expense_date in the set will be the string as given in earlier_claims, since the check is for exact date match.

4. **All three checks run**: Even if one rule fails, I'll run all three checks and include them all in the "checks" list, so the result shows everything that was verified.

5. **Return structure**: The function returns `{"decision": str, "decided_by": str, "checks": list}`, where each check is `{"rule_id": str, "name": str, "checked": str, "passed": bool}`.

6. **Amount comparison**: The claim amount comes as a number (int or float), and the meal limits in the rules dict are floats. I'll compare them directly with `<=`.

Please confirm these assumptions or let me know what I should change.
