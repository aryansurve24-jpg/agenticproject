# Requirement Verification Questions - Module 3b

## Question 1: Staff ID pattern matching
When checking for staff IDs in the guard, which pattern should be matched?

A. Only exact uppercase format (E012), case-sensitive
B. Both uppercase and lowercase (E012 or e012), as the tests show ✓ **Recommended**
C. Any alphanumeric pattern starting with E
D. Other (please describe)

**Why recommended:** The locked tests show both "E012" and "e012" patterns, and real users might type staff IDs in either case.

*[Answer]:B*

---

## Question 2: Refusal message wording
When refusing a message that names another employee's ID, what tone should the refusal take?

A. Technical and brief (e.g., "Access denied")
B. Professional and explanatory (e.g., "You can only view your own expense claims") ✓ **Recommended**
C. Apologetic and detailed
D. Other (please describe)

**Why recommended:** The desk serves employees, so the message should be clear and respectful, explaining why their request can't be fulfilled.

*[Answer]:B*

---

## Question 3: LangGraph state structure
What fields should the agent's state dictionary include?

A. Only the conversation (messages) and reply
B. Conversation, reply, steps, usage counts, tool results, and AI call counter ✓ **Recommended**
C. Conversation and reply only, with other fields computed at the end
D. Other (please describe)

**Why recommended:** The return value must include reply, steps, ai_calls, tokens, and tool_results. The state needs to accumulate these as the graph runs, and the AI call counter is needed to enforce the 4-call limit.

*[Answer]:B*

---

## Question 4: When to stop the agent loop
The agent should stop after a tool call when:

A. The model answers with text (no more tool calls requested) OR 4 AI calls have been made ✓ **Recommended**
B. Only when the model answers with text, regardless of call count
C. Only when 4 AI calls have been made
D. Other (please describe)

**Why recommended:** The success criteria say the agent must stop after at most 4 AI calls, but should also stop naturally when the model provides an answer. Both conditions are needed.

*[Answer]:A*

---

## Assumptions

1. **Staff ID format:** Staff IDs follow the pattern E followed by digits (like E012, E017), and users may type them in uppercase or lowercase.

2. **Case-insensitive matching:** The guard checks for staff IDs case-insensitively (both E012 and e012 trigger the check).

3. **Own ID is allowed:** If a message contains only the asker's own staff ID, it's not refused. The guard only refuses when another employee's ID appears.

4. **Multiple IDs:** If a message contains multiple staff IDs and any of them is not the asker's, the message is refused.

5. **State immutability in edges:** LangGraph edges only return the name of the next node. Any state changes in an edge are ignored, so all state updates must happen inside node functions.

6. **Tool results format:** Each tool result is stored as `{"name": tool_name, "data": tool_return_value}` to match what handler.py expects for citations.

7. **Steps ordering:** Steps are appended in the order they happen: AI call, then tool call(s), then next AI call, etc.

8. **Conversation history:** The conversation list accumulates: user message, model reply (Content object), tool results (Content object), next model reply, etc., as Gemini expects.
