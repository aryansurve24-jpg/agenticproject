# Execution Plan - Module 2

## Files to Change

### 1. `build_index.py` — Fill `split_into_rules()`
**What**: Implement the function that parses the cleaned handbook text into 12 rule passages.

**How**: Use `RULE_ID_PATTERN.finditer()` to find all rule headings (each match gives the rule ID and title). For each rule, extract the text from the end of its heading to the start of the next heading (or end of file for the last rule). Strip leading and trailing whitespace from the text. Build the `full_content` as `f"{rule_id} {title}\n\n{text}"`. Return a list of dicts with `rule_id`, `title`, `text`, and `full_content`.

**Why this order**: This must work first, because the index build depends on it, and the tests need the index.

### 2. `handbook_search.py` — Fill `search()`
**What**: Implement the function that finds the TOP_K closest handbook passages for a question.

**How**: Call `embed_question(question)` to get the question's vector, then `open_collection()` to get the ChromaDB collection. Query the collection with `query(query_embeddings=[embedding], n_results=TOP_K)`. For each result, extract the metadata and calculate the score as `max(0, min(1, 1 - distance))`. Build a list of dicts with `rule_id`, `title`, `text`, `source` (from metadata), and `score`, ordered best first.

**Why this order**: After `split_into_rules()` works and the index is built, we can search it.

### 3. `handbook_search.py` — Fill `found_rule_ids()`
**What**: Implement the function that filters the reply's rule ID mentions to only those the search found.

**How**: Use `RULE_ID.findall(reply)` to extract all rule IDs from the reply, in order. Build a set of rule IDs from the passages list for fast lookup. Iterate through the found IDs, keeping only those in the passages set, and deduplicate by tracking which IDs we've already added. Return the filtered list.

**Why this order**: This can be tested independently once we have passages, even with fake data.

## Tests

All tests are in the locked file `tests/test_module2.py`. We will not add new test files for this module.

1. **Unit tests with fake index**: 6 tests run with no API key, using a throwaway ChromaDB collection and fake embeddings.
2. **Build verification**: `uv run build_index.py` to confirm 12 rules are indexed.
3. **Integration tests**: `uv run ask.py` with two questions to verify citations work end-to-end.
4. **Code quality**: `uv run check.py` for formatting, linting, and type checks.

## What We Will Not Do

- **No changes to given code**: The download, cleaning, embedding, and ChromaDB setup in `build_index.py` remain unchanged. The `open_collection()` and `embed_question()` helpers in `handbook_search.py` remain unchanged. The `handler.py` logic stays as-is.

- **No new test files**: The locked tests in `tests/test_module2.py` are sufficient. We will not create additional test files.

- **No prompt or system instruction changes**: The handbook system instruction in `handler.py` already asks Gemini to cite rule IDs. We're not changing it.

- **No UI changes**: The chat page already displays citations from Module 1 structure. No UI code changes are needed.

- **No optimization**: We use the given TOP_K=5 and don't add features like score thresholds, re-ranking, or caching.
