# Code Generation Plan - Module 2

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Find all rule headings using `RULE_ID_PATTERN.finditer(text)`
- [x] For each match, extract rule_id (group 1) and title (group 2)
- [x] Calculate text boundaries: from match.end() to the next match's start (or end of text for the last rule)
- [x] Extract and strip the rule text
- [x] Build full_content as `f"{rule_id} {title}\n\n{text}"`
- [x] Return list of dicts with rule_id, title, text, full_content

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get the query embedding
- [x] Call `open_collection()` to get the ChromaDB collection
- [x] Query with `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
- [x] Extract results: ids, distances, metadatas from the query result
- [x] For each result, calculate score as `max(0, min(1, 1 - distance))`
- [x] Build list of passage dicts with rule_id, title, text, source (from metadata) and score
- [x] Return the passages (already ordered best first by ChromaDB)

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Use `RULE_ID.findall(reply)` to extract all rule IDs mentioned in the reply
- [x] Build a set of rule IDs from the passages list: `{p["rule_id"] for p in passages}`
- [x] Filter found IDs to keep only those in the passages set
- [x] Deduplicate while preserving order: track seen IDs, only add each ID once
- [x] Return the filtered, deduplicated list

## Step 4: Run all tests
- [x] Run `uv run pytest tests/test_module2.py` and confirm all 6 tests pass
- [x] Run `uv run build_index.py` and confirm it ends with "Rules indexed: 12"
- [ ] Run `uv run ask.py "What is my meal limit?" --as E012` and verify FIN-001 is cited
- [ ] Run `uv run ask.py "What does rule FIN-099 say?" --as E012` and verify no citation for FIN-099
- [x] Run `uv run check.py` and confirm all checks pass
