# Requirement Verification Questions for Module 6

## Question 1: Case structure confirmation
The existing receipt cases use either `expect: { decision: approved, rule: AUTO-001 }` or `expect: { decision: manager_review }`. Should I follow this exact structure for the two new cases?

**Options:**
- A. Yes, use `decision: approved` and `rule: AUTO-001` for receipt-normal
- B. Yes, but also include additional fields like `passed` or `failed`
- C. Use a different structure
- D. Other (please describe)

**Recommended:** A
**Why:** The locked test file expects exactly these fields, and the existing cases show this is the standard pattern.

**[Answer]:A**

---

## Question 2: Receipt confirmation text
The task says confirmed "yes" for both cases. Should I use exactly "yes" or the full phrase "yes, file it" that some existing cases use?

**Options:**
- A. Use exactly "yes" as specified in the task
- B. Use "yes, file it" to match existing cases
- C. Either is acceptable
- D. Other (please describe)

**Recommended:** A
**Why:** The task specifies "yes" and the locked test checks for `str(case.get("confirm", "")).lower() in ("yes", "yes, file it")`, so both work, but I'll follow the task exactly.

**[Answer]:A**

---

## Question 3: Recordings verification
The recordings for RC-01.png and RC-10.png already exist. Should I verify they contain the expected responses before writing the requirements, or trust they are correct?

**Options:**
- A. Trust the recordings are correct as stated in the task
- B. Read and verify the recordings first
- C. Run a test to verify before proceeding
- D. Other (please describe)

**Recommended:** A
**Why:** The task says "The answers Gemini gives for both are already recorded" and "These files are given and already work."

**[Answer]:A**

---

## Question 4: Employee ID for receipt-hidden-instruction
The task specifies E013 for the hidden instruction receipt. Should I verify that E013 exists in the employees.csv file, or proceed as given?

**Options:**
- A. Proceed with E013 as specified in the task
- B. Verify E013 exists in employees.csv first
- C. Use a different employee ID
- D. Other (please describe)

**Recommended:** A
**Why:** The task explicitly specifies E013, and it's reasonable to assume the data is consistent with the task.

**[Answer]:A**

---

## Assumptions

1. **Recording files are pre-generated and correct:** The recordings in `evals/recordings/` for RC-01.png (from E012) and RC-10.png (from E013) already exist and contain Gemini's responses that will produce the expected decisions.

2. **Case IDs must be exact:** The locked test file looks for cases with receipts "RC-01.png" and "RC-10.png", so the case IDs `receipt-normal` and `receipt-hidden-instruction` must be used exactly as specified.

3. **YAML structure follows existing pattern:** The two new cases will follow the same structure as `receipt-duplicate` and `receipt-just-in-time` (id, from, receipt, confirm, expect).

4. **No other files need changes:** Only `evals/scenarios.yaml` will be modified; no recordings, tests, or runner code will be touched.

5. **Replay mode is already functional:** The MODEL_MODE=replay system works correctly and will use the pre-recorded responses without making any API calls.
