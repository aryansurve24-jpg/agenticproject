# Requirements - Module 1: The Gemini Call

## Goal

Fill the body of `call_gemini(message_text, system_instruction)` in `gemini_client.py` so FinnacleDesk can send employee questions to Google's Gemini model and return the answer with accurate token counts. The function must retry when Gemini is temporarily unavailable, and report failures clearly after three attempts.

## Functional Requirements

### R1: Send Question and Receive Answer
The function sends the employee's question (`message_text`) and the desk's identity (`system_instruction`) to Gemini, and returns Gemini's text answer. If Gemini returns an empty response, the function returns an empty string.

**How it works:** Create a Gemini client with the API key from `.env`, then call `client.models.generate_content()` with the model name, the question text, and a config that includes the system instruction.

**Test:** `test_it_returns_the_answer` checks that the reply field contains Gemini's text.

---

### R2: Return Real Token Counts
The function reads three token counts from Gemini's response: input tokens (the question), output tokens (the answer), and total tokens (both together). It returns them in a dict with keys `input_tokens`, `output_tokens`, `total_tokens`. These numbers come directly from the response's `usage_metadata` fields (`prompt_token_count`, `candidates_token_count`, `total_token_count`), never estimated or invented.

**Why this matters:** LangSmith uses these counts to calculate the cost of each call. Wrong counts mean wrong costs.

**Test:** `test_it_returns_the_real_token_counts` checks that the returned counts match the response exactly.

---

### R3: Retry on Failure
If the call to Gemini fails (any exception), the function waits a moment and tries again. It makes at most 3 attempts in total, waiting longer between each attempt (for example 1 second, then 2, then 4). After 3 failures, it raises `GeminiAPIError` with a short message describing the problem.

**How it works:** Use tenacity's `@retry` decorator with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`. Tenacity handles all exceptions by default.

**Why this matters:** Gemini sometimes returns "503 model overloaded" or has brief network issues. Retrying with a wait usually succeeds.

**Test:** `test_a_failure_is_retried` checks that one failure leads to a second attempt. `test_it_gives_up_after_three_attempts` checks that three failures raise `GeminiAPIError` and don't trigger a fourth attempt.

---

### R4: Report Total Duration
The function measures how long the call took (in seconds as a float) and returns it in the dict as `duration`. This includes the time for all retry attempts, not just the final successful call.

**Why this matters:** The chat page shows the user how long they waited. LangSmith traces benefit from real latency numbers.

**Test:** `test_it_reports_how_long_the_call_took` checks that the duration is a number and is not negative.

---

### R5: Log Each Attempt
The function logs each attempt to call Gemini and each error that triggers a retry, using the `logger` already defined in `gemini_client.py`. This helps diagnose issues when calls fail.

**Test:** Manual observation during development; no automated test for logging.

---

## Guardrails

### G1: API Key Stays Secret
The API key is read from the environment variable `GEMINI_API_KEY` (which comes from `.env`). The key must never be printed to the console, written to a log file, or included in any application file.

**How code enforces it:** The key is passed to `genai.Client(api_key=...)` and nowhere else. No logging statements include the key.

**Test:** At Finish stage, `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` checks that no staged file contains a key pattern. Manual review confirms no logging of the key.

---

### G2: Given Code Stays Unchanged
The `@traceable` decorator, `MODEL_NAME`, `GeminiAPIError`, and all imports in `gemini_client.py` must remain unchanged. Files `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, and `tests/test_module1.py` must not be modified.

**How code enforces it:** Only the body of `call_gemini()` is written; everything else is left as given.

**Test:** Manual review before commit. The locked test file verifies the function's interface matches what `handler.py` expects.

---

### G3: No Invented Data
Token counts and duration must come from real measurements, never from default values, estimates, or placeholders.

**How code enforces it:** The function reads `usage_metadata` fields from the response object and uses Python's `time.time()` to measure duration.

**Test:** `test_it_returns_the_real_token_counts` fails if the function returns hardcoded numbers.

---

## Summary

This module implements one function, `call_gemini()`, that sends a question to Gemini, retries on failure, and returns the answer with accurate token counts and timing. The implementation is about 20-30 lines inside the function body. Success means all tests pass, the CLI tool shows real token counts, and `check.py` confirms the full desk works.
