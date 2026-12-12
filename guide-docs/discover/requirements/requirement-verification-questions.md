# Requirement Verification Questions - Module 2

## Question 1: Rule text boundaries
When splitting the handbook, each rule's text runs from the end of its heading to the start of the next heading. If the handbook has content between rules (such as section introductions), how should we handle it?

A. Skip any content that doesn't belong to a rule (content before the first rule or between sections)  
B. Attach section introductions to the first rule in that section  
C. Create separate "intro" passages for section text  
D. Other (please describe)

**Recommended: A** — The tests expect 12 rules, matching the 12 rule headings in the handbook. Section introductions like "Who approves a claim" are not rules.

**[Answer]:A**

---

## Question 2: Search score edge cases
The score is "1 minus the cosine distance, kept between 0 and 1". What if Chroma returns a negative distance (shouldn't happen with cosine) or a distance greater than 2?

A. Clamp to [0, 1]: max(0, min(1, 1 - distance))  
B. Trust Chroma's distance is always valid, no clamping needed  
C. Raise an error if the distance is out of expected range  
D. Other (please describe)

**Recommended: A** — Safe and matches "kept between 0 and 1" in the task description. The clamp handles any unexpected values.

**[Answer]:A**

---

## Question 3: Rule ID matching in found_rule_ids()
When scanning the reply for rule IDs, should we match them case-sensitively? The pattern is `\b[A-Z]+-\d{3}\b`.

A. Case-sensitive: only "FIN-001" matches, not "fin-001"  
B. Case-insensitive: match any case variation  
C. Normalize the reply to uppercase before matching  
D. Other (please describe)

**Recommended: A** — The given pattern `RULE_ID` already enforces uppercase letters. The handbook uses uppercase consistently (FIN-001, AUTO-001).

**[Answer]:A**

---

## Question 4: Duplicate rule IDs in reply
If the reply mentions the same rule ID multiple times (e.g., "FIN-001 says... and FIN-001 also covers..."), should it appear once or multiple times in the returned list?

A. Return each ID only once, in the order it first appears  
B. Return each occurrence, allowing duplicates  
C. Return each ID once, sorted by the passages' scores  
D. Other (please describe)

**Recommended: A** — The docstring says "in the order the reply first names them", and handler.py builds citations from unique IDs. Duplicates would create duplicate citations.

**[Answer]:A**

---

## Question 5: Empty or whitespace-only rule text
If the handbook has a rule heading followed immediately by another heading (empty rule), what should split_into_rules() do?

A. Include the rule with empty text (empty string after stripping)  
B. Skip rules with no text content  
C. Raise an error (the handbook is malformed)  
D. Other (please describe)

**Recommended: A** — The test expects 12 rules, so we should include every heading the pattern matches, even if the text is empty. The handbook shouldn't have empty rules, but the code should be robust.

**[Answer]:A**

---

## Question 6: Whitespace handling in rule text
Should we preserve the exact whitespace in a rule's text, or normalize it (strip leading/trailing, collapse internal whitespace)?

A. Strip leading and trailing whitespace only, keep internal formatting as-is  
B. Fully normalize: strip and collapse all whitespace to single spaces  
C. Keep the text exactly as it appears, no stripping  
D. Other (please describe)

**Recommended: A** — The docstring says "with spaces trimmed", which suggests strip(). Preserving internal formatting (line breaks, indentation in lists) keeps the text readable.

**[Answer]:A**

---

## Assumptions

1. **The handbook format is stable**: Each rule heading matches `### **RULE_ID Title**` or the cleaned version `### RULE_ID Title` after `clean_markdown()` runs.

2. **Chroma's cosine distance is in [0, 2]**: For normalized vectors, cosine similarity is in [-1, 1], so cosine distance is in [0, 2]. Our score of `1 - distance` will be in [-1, 1], clamped to [0, 1].

3. **The RULE_ID pattern is complete**: The given `RULE_ID = re.compile(r"\b[A-Z]+-\d{3}\b")` correctly matches all rule IDs in the handbook (uppercase letters, hyphen, exactly three digits).

4. **TOP_K passages are always returned**: Even if the handbook has fewer rules, `search()` returns up to TOP_K (5) passages, or fewer if the index has fewer rules.

5. **No special handling for rule references in text**: If a rule's text mentions another rule (e.g., FIN-001 mentions FIN-007), that's part of the text. Only the reply is scanned for citations.
