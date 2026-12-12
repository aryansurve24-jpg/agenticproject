# Execution Plan - Module 1: The Gemini Call

## Files to Change

### 1. `gemini_client.py` (modify)
Fill the body of `call_gemini(message_text, system_instruction)` with:
- Create Gemini client using the API key from environment
- Measure the start time
- Apply tenacity retry decorator to the call logic (3 attempts, exponential backoff)
- Call `client.models.generate_content()` with model name, message text, and system instruction config
- Extract reply text from response (use empty string if missing)
- Extract token counts from `usage_metadata` (prompt, candidates, total)
- Measure the end time and calculate duration
- Log each attempt and each error
- Return dict with reply, usage_metadata, and duration
- Raise `GeminiAPIError` after 3 failed attempts

**Lines changed:** Approximately 25-30 lines in the function body

---

## Tests to Run

### 1. Unit tests: `uv run pytest tests/test_module1.py`
The locked test file verifies:
- Returns the answer text
- Returns real token counts from usage_metadata
- Sends correct parameters to Gemini
- Reports duration as a number
- Retries on failure
- Gives up after 3 attempts
- (Live test skipped unless RUN_LIVE=1)

**Expected:** All tests pass except the live test which is skipped

---

### 2. CLI test: `uv run ask.py "What is FinnacleDesk?" --as E012`
Tests the full integration: CLI → handler → call_gemini → Gemini API

**Expected:** JSON output with reply text and usage showing input_tokens, output_tokens, total_tokens all greater than 0

---

### 3. Full system check: `uv run check.py`
Runs 7 checks including environment settings, endpoints, Gemini call, and LangSmith tracing

**Expected:** All 7 checks PASS

---

## What I Will Not Do

- **Not changing any given files:** `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, or `tests/test_module1.py` stay as they are
- **Not adding new files:** No extra test file unless you request it
- **Not modifying the given parts of `gemini_client.py`:** The imports, `MODEL_NAME`, `GeminiAPIError`, and `@traceable` decorator remain unchanged
- **Not adding features beyond requirements:** No caching, no prompt engineering, no conversation history handling (that's Module 3)
- **Not configuring LangSmith:** The tracing is already set up and working through the decorator

---

## Work Estimate

**One unit of work:** Implement `call_gemini()` function body

The implementation requires:
1. Understanding tenacity's retry decorator syntax
2. Understanding Gemini's client API and response structure  
3. Proper time measurement across retries
4. Correct token count extraction from metadata
5. Logging at appropriate points

Estimated complexity: Small (one function, clear requirements, good test coverage)
