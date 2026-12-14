# Code generation plan for Module 5

## Step 1: Implement `sign()` function
- [x] Import `hmac` and `hashlib` at the top of `links.py`
- [x] Create HMAC-SHA256 signature using `hmac.new(key, payload.encode('utf-8'), hashlib.sha256)`
- [x] Return the hex digest using `.hexdigest()` (produces 64 lowercase hex characters)
- [x] Verify with test: `test_the_signature_is_hmac_sha256_in_hex()`

## Step 2: Implement `make_token()` function
- [x] Build the payload string: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the full token: `f"{payload}.{signature}"`
- [x] Verify the token format has four parts separated by three dots
- [x] Verify with test: `test_a_good_link_works()`

## Step 3: Implement `check_token()` function
- [x] Import `re` at the top for pattern matching
- [x] Check if token is None or empty string → return `("invalid", "", "")`
- [x] Use regex to parse token: `TOKEN_PATTERN = r"^(EXP-\d+)\.(approve|reject)\.(\d{1,12})\.([0-9a-f]{64})$"`
- [x] If pattern doesn't match → return `("invalid", "", "")`
- [x] Extract: claim_id, decision, expires_at (as int), provided_signature
- [x] Build payload from first three parts: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Compute expected signature: `expected_sig = sign(payload, key)`
- [x] Compare signatures using `hmac.compare_digest(expected_sig, provided_signature)`
- [x] If signatures don't match → return `("invalid", "", "")`
- [x] Check expiry: if `now >= expires_at` → return `("expired", claim_id, decision)`
- [x] Otherwise → return `("ok", claim_id, decision)`
- [x] Verify with tests: `test_a_changed_letter_is_refused()`, `test_a_link_signed_with_another_key_is_refused()`, `test_a_badly_formed_token_is_refused()`, `test_an_expired_link_is_refused()`

## Step 4: Implement `record_decision()` function
- [x] Execute UPDATE with WHERE guard: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- [x] Parameters: `(new_status, claim_id)`
- [x] Get the cursor result to check row count
- [x] Return `True` if `cursor.rowcount == 1` (first click won)
- [x] Return `False` if `cursor.rowcount == 0` (already decided or not waiting)
- [x] Do NOT call `conn.commit()` or `conn.rollback()` - caller manages transaction
- [x] Verify with tests: `test_the_first_click_records_the_decision()`, `test_a_second_click_changes_nothing()`, `test_a_claim_that_is_not_waiting_is_never_changed()`

## Step 5: Run all tests
- [x] Run `uv run pytest tests/test_module5.py -v` and verify all tests pass
- [x] Run `uv run pytest` to ensure no regression
- [x] Fix any failing tests before proceeding to integration tests

## Step 6: Integration testing
- [x] Run `uv run approvals.py list` to see waiting claims
- [x] If no claims waiting, file RC-10: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`
- [x] Copy an Approve link from the output
- [x] Run `uv run approvals.py decide "<approve_link>"` and verify "Decision recorded: approved"
- [x] Run the same command again and verify "Decision already recorded"
- [x] Run `uv run check.py` and verify all checks pass

All steps follow the requirements and guardrails, particularly:
- Using `hmac.compare_digest()` for signature comparison (G1)
- Using atomic UPDATE with WHERE clause (G2)
- Never printing the key (G3)
- Not committing in `record_decision()` (G4)
