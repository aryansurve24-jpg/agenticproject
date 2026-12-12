# Requirements - Module 2: RAG over the handbook

## Goal

Enable FinnacleDesk to answer Finance questions from the company handbook instead of from Gemini's training data. The desk must cite only real handbook rules, never made-up rule IDs, so the finance team can verify every answer.

## Functional Requirements

### FR1: Parse handbook into searchable passages
The handbook is split into 12 individual rules, one passage per rule. Each passage contains the rule ID (e.g., FIN-001), title (e.g., Meals), text (the rule's content), and full_content (the text that gets embedded). A rule's text runs from the end of its heading to the start of the next heading, with leading and trailing whitespace removed. Content that is not part of a rule (section introductions, preamble) is skipped.

**Test**: `uv run pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules` passes, and `uv run pytest tests/test_module2.py::test_each_rule_has_its_id_title_and_text` confirms FIN-001 has its title, text with "2,500", and no text from FIN-003.

### FR2: Find relevant passages by semantic similarity
Given a question, the system embeds it and searches the ChromaDB index for the TOP_K (5) closest passages, ordered best match first. Each result includes the passage's metadata (rule_id, title, text, source) and a score from 0 to 1 showing how well it matches. The score is 1 minus the cosine distance, clamped between 0 and 1.

**Test**: `uv run pytest tests/test_module2.py::test_the_closest_rule_comes_first` passes (FIN-003 is first with score > 0.99), and `uv run pytest tests/test_module2.py::test_passages_are_best_first_with_all_their_fields` confirms passages are sorted by descending score with all required fields.

### FR3: Show only real rule IDs as sources
When Gemini's reply mentions rule IDs, the system returns only those IDs that the search actually found, in the order the reply first mentions them. A rule ID that Gemini invents (e.g., FIN-099 when the search only found FIN-001 and FIN-003) never appears in the sources. Each rule ID appears at most once in the list, even if the reply mentions it multiple times.

**Test**: `uv run pytest tests/test_module2.py::test_only_rule_ids_the_search_found_are_kept` passes (FIN-099 is filtered out, FIN-001 is kept), and `uv run pytest tests/test_module2.py::test_a_made_up_rule_is_never_shown_as_a_source` confirms the full handler flow shows only FIN-001 as a citation.

## Guardrails

**G1: No hallucinated sources**: A rule ID the search didn't find is never shown as a citation. The `found_rule_ids()` function uses plain Python pattern matching against the passages list; no AI call can inject a fake ID.

**G2: No API keys in output or logs**: The `.env` file is never read or printed. The key check at Finish scans only staged files, printing file names (not content) if keys are found.

**G3: No changes to given code**: The download, cleaning, embedding, and ChromaDB storage in `build_index.py` remain unchanged. The `open_collection()` and `embed_question()` helpers in `handbook_search.py` remain unchanged. The locked test file `tests/test_module2.py` is not modified.

## How Requirements Are Tested

- **Unit tests**: `uv run pytest tests/test_module2.py` runs 6 tests with a fake index (no key needed), covering splitting, searching, and filtering rule IDs.
- **Build verification**: `uv run build_index.py` ends with "Rules indexed: 12", confirming the handbook parses correctly.
- **Integration tests**: `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, and `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for the made-up FIN-099.
- **Code quality**: `uv run check.py` passes every line (formatting, linting, type checking).
