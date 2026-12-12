# Requirements Verification Questions - Module 1

## Question 1: Error Types for Retry
When Gemini is busy or has an issue, what exceptions might it raise?

**Options:**
- A) Retry on all exceptions (any error triggers a retry)
- B) Retry only on RuntimeError (as shown in the test)
- C) Retry on specific exceptions like `ResourceExhausted`, `ServiceUnavailable`, plus generic exceptions
- D) Other (please describe)

**Recommended:** A - Retry on all exceptions, because network issues, rate limits, and temporary failures can show up as different exception types. The test uses RuntimeError, and production Gemini might raise others. The retry limit (3 attempts) prevents infinite loops.

**[Answer]: A**

---

## Question 2: Empty Response Handling
If Gemini returns a response but the text is empty, should that be an error?

**Options:**
- A) Return an empty string as the reply (the response is valid, just empty)
- B) Raise GeminiAPIError (empty response is a failure)
- C) Return a default message like "No response"
- D) Other (please describe)

**Recommended:** A - Return the empty string. The response is valid; Gemini chose to say nothing. The handler can decide what to show the user.

**[Answer]: A**

---

## Question 3: Duration Measurement
Should the duration include all retry attempts, or only the final successful call?

**Options:**
- A) Include all attempts (the total time the user waited)
- B) Only the successful call (the time Gemini took to answer)
- C) Other (please describe)

**Recommended:** A - Include all attempts. The user cares about the full wait time, and LangSmith tracing benefits from seeing the real latency.

**[Answer]:A**

---

## Question 4: Logging
Should the function log each retry attempt or failure?

**Options:**
- A) Log every attempt and every error
- B) Log only the final success or final failure
- C) No logging at all (tenacity can log if configured)
- D) Other (please describe)

**Recommended:** C - No logging. The function already has a logger set up, but adding logs here would clutter output during tests. If needed later, tenacity has built-in retry logging that can be enabled.

**[Answer]:A**

---

## Assumptions

1. **The API key is always present in .env** - `check.py` validates this, so the function doesn't need to check again.

2. **The model name is correct** - `MODEL_NAME` is given as "gemini-3.5-flash-lite" and shouldn't be changed.

3. **The @traceable decorator is correctly configured** - It's given and shouldn't be modified; it reads the usage_metadata from the returned dict.

4. **Test coverage is sufficient** - The locked tests define the contract; no additional test file is needed unless requested.

5. **System instruction is optional in the API** - The function always receives it from the handler, but the Gemini API treats it as optional config.
