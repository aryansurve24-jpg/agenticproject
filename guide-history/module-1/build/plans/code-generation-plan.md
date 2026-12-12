# Code Generation Plan - Module 1: The Gemini Call

## Implementation Steps

### Step 1: Create the retry wrapper function
- [x] Define an internal function that will be wrapped with the tenacity retry decorator
- [x] Apply `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` to handle retries
- [x] Log each attempt with the message text (truncated to first 50 chars)
- [x] This function will contain the actual Gemini API call

**Why this approach:** Tenacity's retry decorator needs to wrap the code that might fail. We'll create an inner function so we can measure the total time (including retries) from the outer function.

---

### Step 2: Set up timing and client
- [x] Record the start time using `time.time()`
- [x] Create the Gemini client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`

**Why:** The client creation happens once per call. The start time is captured before any retries so we measure the full duration.

---

### Step 3: Call Gemini with retry wrapper
- [x] Call the retry-wrapped function with the message text and system instruction
- [x] Inside the wrapper, call `client.models.generate_content()` with:
  - `model=MODEL_NAME`
  - `contents=message_text`
  - `config=types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Log any exception before tenacity re-raises it for retry
- [x] After all retries are exhausted, catch the exception and raise `GeminiAPIError` with a descriptive message

**Why:** The retry decorator automatically catches exceptions and retries. We need to convert the final failure into our custom `GeminiAPIError` for the handler.

---

### Step 4: Extract the response data
- [x] Get the reply text from `response.text`, using empty string `""` if the attribute doesn't exist or is None
- [x] Extract token counts from `response.usage_metadata`:
  - `prompt_token_count` → `input_tokens`
  - `candidates_token_count` → `output_tokens`
  - `total_token_count` → `total_tokens`

**Why:** Gemini's response object has these exact fields. We rename them to match what `handler.py` expects and what LangSmith traces.

---

### Step 5: Calculate duration and return
- [x] Record the end time using `time.time()`
- [x] Calculate duration: `end_time - start_time`
- [x] Log the successful call with token count
- [x] Return the dict with keys: `reply`, `usage_metadata` (dict with the three token counts), and `duration`

**Why:** The return format is defined by the tests and expected by `handler.py`. Duration includes all retry attempts.

---

## Implementation Notes

**Tenacity retry behavior:** The decorator will catch any exception, wait according to the exponential backoff (1s, 2s, 4s), and retry up to 3 times total. After the third failure, it re-raises the last exception, which we catch and convert to `GeminiAPIError`.

**Logging points:**
1. At the start of each attempt (before calling Gemini)
2. When an exception occurs (before retry)
3. After successful completion (with token count)

**Error handling:** We only need to catch exceptions after all retries are done, not on each individual attempt. Tenacity handles the retry logic.
