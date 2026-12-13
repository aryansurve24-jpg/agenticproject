# Module 4 Requirements: Claim Decision in Code

## Goal

Implement `decide_claim()` in `claim_rules.py` to apply three finance rules (meal limit, deadline, duplicates) in pure Python code that cannot be manipulated by prompt injection or AI hallucination. The function decides whether a claim is approved, refused, or needs manager review.

## Functional Requirements

### FR1: Apply FIN-001 meal limit by employee grade
Check that the claim amount is at or under the meal limit for the employee's grade. Grade 1 limit is ₹1,500, grade 2 is ₹2,000, grade 3 is ₹2,500. If over the limit or the grade has no known limit, the claim goes to manager review (not approval).

**Test:** A claim for ₹2,500 by a grade 3 employee passes. A claim for ₹2,501 goes to manager review. A claim by an employee with grade "" (unknown) goes to manager review.

### FR2: Apply FIN-003 deadline (30 days)
Check that the expense date is at most 30 days old (30 days passes, 31 days fails). Compare dates as `datetime.date` objects, not text. A claim older than 30 days is refused with decided_by "FIN-003".

**Test:** A claim from 30 days ago passes. A claim from 31 days ago is refused by FIN-003.

### FR3: Apply FIN-008 duplicate detection
Check that no earlier claim from the same employee has the same vendor and expense date. Vendors match ignoring capitals and extra spaces: "Cafe  Aroma " matches "CAFE AROMA". Build a set of (normalized_vendor, date) pairs once from `earlier_claims` for fast lookup. A duplicate is refused with decided_by "FIN-008".

**Test:** A claim for "Cafe  Aroma " on 2026-12-07 is refused if an earlier claim has vendor "CAFE AROMA" and date "2026-12-07". The same vendor on a different date is not a duplicate.

### FR4: Decide in priority order
When multiple rules fail, the decision follows this priority: duplicates (FIN-008) first, then deadline (FIN-003), then meal limit (FIN-001). This means a duplicate that is also past the deadline is refused by FIN-008, not FIN-003.

**Test:** A claim that is both a duplicate and past the deadline is refused with decided_by "FIN-008".

### FR5: Return structured decision with checks
Return `{"decision": str, "decided_by": str, "checks": list}`. Decision is "approved", "refused", or "manager_review". The decided_by is the rule_id that made the decision ("AUTO-001" for approved, "FIN-003" or "FIN-008" for refused, "" for manager review). The checks list has one entry per rule, each with rule_id, name, what was checked, and whether it passed.

**Test:** Every result includes all three checks (FIN-001, FIN-003, FIN-008) with descriptive "checked" text and boolean "passed" values.

## Guardrails

**G1: No external dependencies inside decide_claim()**
The function must be pure: no AI calls, no file I/O, no database access, no system clock. Everything it needs arrives as arguments. This makes it impossible for an attacker to manipulate the decision through prompt injection, and makes the function easy to test.

**Enforced by:** Function signature takes all inputs as arguments. Code review confirms no imports of requests, file operations, or datetime.now().

**G2: Anything unclear goes to a person, never to automatic approval**
If the grade has no limit, or the amount is over the limit, the claim goes to "manager_review", not "approved". This ensures humans make decisions when the rules don't clearly apply.

**Enforced by:** Code checks that the grade exists in the meal_limit dict before approving. Over-limit or missing grade returns "manager_review".

**G3: Duplicates are always refused**
A duplicate claim is refused (decision "refused", decided_by "FIN-008"), never sent to manager review. This prevents the same receipt from being paid twice, which is a key fraud control.

**Enforced by:** The duplicate check, if failed, immediately sets decision to "refused" and decided_by to "FIN-008".

**G4: Date comparison is unambiguous**
Dates are compared as `datetime.date` objects, not as strings, so "2026-12-01" is correctly identified as older than "2026-12-02". String comparison would fail on dates crossing months or years.

**Enforced by:** Code parses expense_date string to `datetime.date` before comparing to `today`.

## How Requirements Will Be Tested

Each requirement is tested by the locked test file `tests/test_module4.py`:

- **FR1 (meal limit)**: `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager`
- **FR2 (deadline)**: `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`
- **FR3 (duplicates)**: `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`
- **FR4 (priority)**: `test_a_duplicate_wins_over_the_deadline`
- **FR5 (structure)**: `test_a_claim_that_passes_all_three_rules_is_approved`, `test_each_check_says_what_was_compared`

The integration test (`uv run ask.py` with receipt RC-14) confirms the function works in the full flow from receipt photo to decision.

The guardrails are tested by running `uv run check.py` (no security issues), code review (no external calls in decide_claim), and the test suite (duplicates refused, unclear cases go to manager review).
