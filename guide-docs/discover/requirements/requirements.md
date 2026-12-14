# Module 5 requirements: signed links and "first click wins"

## Goal

Build four functions in `links.py` that enable the manager to approve or reject expense claims through cryptographically signed links. Each link can only be used once (first click wins), and links cannot be forged or altered.

## Functional requirements

**R1: Sign payloads with HMAC-SHA256**
`sign(payload, key)` creates an HMAC-SHA256 signature of the payload using the secret key, returned as 64 lowercase hexadecimal characters.
- **Test:** `test_the_signature_is_hmac_sha256_in_hex()` verifies the signature format is 64 hex chars, different inputs produce different signatures, and different keys produce different signatures.

**R2: Create valid approval tokens**
`make_token(claim_id, decision, expires_at, key)` builds a token in the format `claim_id.decision.expires_at.signature` where the signature covers the first three parts.
- **Test:** `test_a_good_link_works()` verifies a token has the correct structure (four parts with three dots) and passes validation.

**R3: Reject forged or altered tokens**
`check_token(token, key, now)` returns `("invalid", "", "")` if the token has the wrong form (bad claim ID pattern, invalid decision, non-numeric expiry, wrong signature length) or if the signature doesn't match the payload.
- **Test:** `test_a_changed_letter_is_refused()` verifies that changing any part of the token (signature, decision, claim ID, or expiry) results in "invalid". `test_a_link_signed_with_another_key_is_refused()` and `test_a_badly_formed_token_is_refused()` verify other invalid cases.

**R4: Reject expired tokens**
`check_token(token, key, now)` returns `("expired", claim_id, decision)` when the current time is at or after the token's expiry timestamp (when `now >= expires_at`).
- **Test:** `test_an_expired_link_is_refused()` verifies that tokens at or past their expiry time return "expired" with the parsed claim_id and decision.

**R5: Accept valid tokens**
`check_token(token, key, now)` returns `("ok", claim_id, decision)` for a well-formed token with a valid signature that hasn't expired yet.
- **Test:** `test_a_good_link_works()` verifies this happy path.

**R6: Record decisions atomically (first click wins)**
`record_decision(conn, claim_id, new_status)` updates the claim's status to `new_status` and sets `decided_by` to `"manager"` only if the claim's current status is `"manager_review"`. It returns `True` if the update succeeded (this was the first click), or `False` if the status was already changed (a previous click won).
- **Test:** `test_the_first_click_records_the_decision()` verifies the first call updates the status and decided_by. `test_a_second_click_changes_nothing()` verifies the second call returns False and doesn't change the status. `test_a_claim_that_is_not_waiting_is_never_changed()` verifies claims not in `manager_review` status are never modified.

## Guardrails (what must never happen)

**G1: Timing attacks must not reveal signature contents**
Signature comparison must use `hmac.compare_digest()`, not `==`. Direct comparison would reveal how many characters matched by the time the comparison takes, allowing attackers to forge signatures character by character.
- **Enforcement:** Use `hmac.compare_digest(computed_signature, provided_signature)` in `check_token()`.
- **Test:** Code review (checked in checklist).

**G2: Race conditions must not allow double-approval**
Two simultaneous clicks on different decisions (Approve and Reject) must not both succeed. Only the first click to reach the database wins.
- **Enforcement:** Use a single atomic UPDATE with `WHERE claim_id = ? AND status = 'manager_review'`. The row count tells us if we were first. Never read status and then write in separate statements.
- **Test:** `test_a_second_click_changes_nothing()` verifies this by calling `record_decision()` twice.

**G3: The secret key must never be exposed**
The signing key must never appear in logs, error messages, function return values, or version control.
- **Enforcement:** Only `approvals.py` loads the key, and it never prints it. `links.py` receives the key as a parameter and uses it only for cryptographic operations. The key file `data/approval.key` is already in `.gitignore`.
- **Test:** Code review and key check at Finish stage (checked in checklist): `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` finds nothing staged.

**G4: Transactions must be managed by the caller**
`record_decision()` must not commit the transaction. The caller (`approvals.py`) runs it inside a managed transaction that also updates the `approval_requests` table, so both updates succeed or fail together.
- **Enforcement:** `record_decision()` does not call `conn.commit()` or `conn.rollback()`.
- **Test:** `approvals.py` calls `record_decision()` inside a `BEGIN IMMEDIATE...COMMIT` block and updates `approval_requests` in the same transaction.

## How requirements will be tested

1. **Unit tests:** `uv run pytest tests/test_module5.py` runs all locked tests covering R1-R6.
2. **Regression tests:** `uv run pytest` ensures earlier modules still work.
3. **Integration test:** `uv run approvals.py list` shows waiting claims with links; `uv run approvals.py decide "<link>"` records a decision and prints "Decision recorded: approved", then prints "Decision already recorded" on the second run.
4. **Code quality:** `uv run check.py` checks formatting, imports, and type hints.
5. **Security check:** Key scan confirms no secrets in staged files.

(About 290 words)
