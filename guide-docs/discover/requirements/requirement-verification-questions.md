# Requirement verification questions for Module 5

## Q1: Token encoding for HMAC signature
The docstring says the signature is made over "the first three parts joined by dots". Should the payload for signing be exactly `"{claim_id}.{decision}.{expires_at}"` (no trailing dot, three parts with two dots between them)?

Options:
- A. Yes, exactly three parts with two dots: `"EXP-0035.approve.1795755245"`
- B. Include a trailing dot: `"EXP-0035.approve.1795755245."`
- C. Use a different separator or format
- D. Other (please describe)

**Recommended:** A — the test shows `sign("EXP-0035.approve.1800172800", KEY)` with no trailing dot, and the token format is four parts separated by three dots.

*[Answer]:A* 

---

## Q2: Token validation order
When checking a token, what order should I validate things in? Should I check the signature first (to reject forgeries quickly), or check the form and expiry first (to avoid timing attacks on invalid tokens)?

Options:
- A. Check form → check expiry → check signature (avoid expensive crypto on bad input)
- B. Check signature first → then form and expiry (timing consistency)
- C. Check form → check signature → check expiry (signature only if well-formed)
- D. Other (please describe)

**Recommended:** C — checking the form first is cheap and avoids processing garbage; checking the signature before expiry means timing is consistent for both valid and expired tokens with correct signatures.

*[Answer]:A* 

---

## Q3: Expiry boundary condition
The rules say a token "at or after" its expiry is expired. If `now == expires_at` (the exact second), should the token be:

Options:
- A. Expired (at or after means `now >= expires_at`)
- B. Still valid (only strictly after means `now > expires_at`)
- C. Either is acceptable
- D. Other (please describe)

**Recommended:** A — the test shows `check_token(make_token("EXP-0035", "reject", NOW, KEY), KEY, NOW)[0] == "expired"`, confirming that `now >= expires_at` means expired.

*[Answer]:A*

---

## Q4: Claim ID format validation
Should `check_token()` validate that the claim ID looks like `EXP-\d+` (the pattern in the docstring), or accept any string as long as the token structure is correct?

Options:
- A. Validate the claim ID pattern `EXP-\d+` (e.g., "EXP-0035")
- B. Accept any non-empty string as a claim ID
- C. Only check that the claim ID doesn't contain dots (since dots are separators)
- D. Other (please describe)

**Recommended:** A — the docstring explicitly says "claim IDs look like EXP-0035", and validating the format catches more forgery attempts.

*[Answer]:A*

---

## Q5: Return values for invalid expired tokens
When a token is expired but has a valid form and correct signature, should `check_token()` return the claim_id and decision (like `("expired", "EXP-0035", "reject")`), or return empty strings (like `("expired", "", "")`)?

Options:
- A. Return the claim_id and decision: `("expired", "EXP-0035", "reject")`
- B. Return empty strings: `("expired", "", "")`
- C. Either is acceptable
- D. Other (please describe)

**Recommended:** A — the test shows `assert check_token(token, KEY, NOW) == ("expired", "EXP-0035", "reject")`, so expired tokens should still return the parsed values.

*[Answer]:A* 

---

## Q6: Database UPDATE for record_decision
The rules say "first click wins" should use `WHERE claim_id = ? AND status = 'manager_review'`. Should the UPDATE also set any other fields besides `status` and `decided_by`?

Options:
- A. Only set `status` and `decided_by`: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- B. Also set a timestamp or other audit field
- C. The WHERE clause is enough; check what approvals.py expects
- D. Other (please describe)

**Recommended:** A — the test checks that `status` and `decided_by` are set correctly, and `approvals.py` manages timestamps in the `approval_requests` table separately.

*[Answer]:A*

---

## Assumptions

1. **HMAC algorithm:** I'll use `hmac.new(key, payload.encode('utf-8'), hashlib.sha256).hexdigest()` to produce the 64-character lowercase hex signature.

2. **Signature length:** The signature must be exactly 64 hex characters (32 bytes in hex). Anything else is invalid.

3. **Decision values:** Only "approve" and "reject" are valid decisions. Any other value makes the token invalid.

4. **Expiry format:** The expiry must be a valid integer (digits only, 1-12 characters as shown in the TOKEN_PATTERN in approvals.py).

5. **Thread safety:** Since `approvals.py` uses `BEGIN IMMEDIATE` and manages transactions, I don't need extra locking in `record_decision()`.

6. **Error handling:** Invalid inputs (empty strings, None, wrong types) should return `("invalid", "", "")` from `check_token()`, not raise exceptions.

Please fill in your answers or type "continue" if the recommended options look right.
