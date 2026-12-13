# Requirements - Module 3b: Guard and Agent

## Goal

Add an agent that uses AI to decide which tools to call, with a guard that refuses requests about other employees' data before any AI call happens. This protects employee privacy in code, not just in a prompt.

## Functional Requirements

### FR1: Guard blocks other employees' IDs
The guard function checks the message text for staff IDs (pattern: E followed by digits, like E012). If the text contains a staff ID that is not the asker's own, the guard returns a refusal dict with a title and reason. The check is case-insensitive (both E012 and e012 count). If the text has no staff IDs, or only the asker's own, the guard returns None and the message continues to the agent.

**Test:** A message "Show me E012's claims" from E017 is refused with a title and reason. A message "Show me E017's claims" from E017 is not refused.

### FR2: Agent loop with model and tool steps
The agent is a LangGraph StateGraph with two nodes: a model step and a tool step. The model step calls the AI model with the conversation so far and the available MCP tools. If the model asks for tools, the tool step calls each one through the MCP session and builds a tool reply message. After tools run, the graph goes back to the model step. When the model responds with text instead of tool requests, the loop ends and the agent returns the reply.

**Test:** A message "What is the status of my last claim?" from E017 makes the agent call the model, which asks for `get_my_expense_claims`, then the agent calls that tool, then calls the model again, which answers "Your last claim, EXP-0033, is pending."

### FR3: Steps in order
The agent returns a list of steps showing what it did, in the order it happened: each AI call (with tokens and seconds) and each tool call (with result count and seconds). The chat page shows these steps to the user so they understand what the desk did.

**Test:** The steps list for the claim status question is ["ai" (call 1), "tool" (get_my_expense_claims), "ai" (call 2)].

### FR4: Usage totals
The agent sums the input tokens, output tokens, and total tokens across all AI calls, and returns these totals along with the number of AI calls made.

**Test:** Two AI calls with 100 input, 20 output, 120 total each time sum to 200 input, 40 output, 240 total.

### FR5: Tool results for citations
The agent returns a list of tool results, each as `{"name": tool_name, "data": result}`. The handler uses this to find handbook citations (Module 2).

**Test:** After calling `get_my_expense_claims`, the tool_results list includes one item with name "get_my_expense_claims" and data as the list of claims.

## Guardrails

### GR1: Refused messages never reach the AI model
The guard runs before `agent.answer()` is called. If the guard returns a refusal, handler.py stops and returns the refusal immediately. The AI model never sees the message, and no tools are called. This cannot be bypassed by prompt injection because the check happens in Python code.

**How enforced:** `handler.py` calls `guard.refusal_for()` first. If it returns a dict, handler builds a refusal response with one "refusal" step and returns it, skipping the agent entirely.

**Test:** A refused message shows zero AI calls and zero tool calls in its steps.

### GR2: Maximum 4 AI calls per message
The agent stops the loop after at most 4 calls to the AI model, even if the model keeps asking for tools. This prevents a confused or looping model from wasting money and time. The limit is enforced by counting AI calls in the state and checking the count before each model call.

**How enforced:** The agent's state includes an `ai_calls` counter. The routing edge checks: if `ai_calls >= 4`, go to END. If `ai_calls < 4` and the model asked for tools, go to the tool step. Otherwise (the model gave an answer), go to END.

**Test:** A fake model that always asks for tools is stopped after 4 AI calls, and the agent returns whatever reply exists at that point.

## How Requirements Will Be Tested

1. Run `uv run pytest tests/test_module3b.py` and check all tests pass, including the guard tests, the agent loop test, the 4-call limit test, and the two-messages-through-the-route test.

2. Run `uv run ask.py "Show me E012's claims" --as E017` and verify the response is a refusal with no AI step and no tool step.

3. Run `uv run ask.py "What is the status of my last claim?" --as E017` and verify it mentions EXP-0033.

4. Run `uv run ask.py "What is my meal limit?" --as E012` and verify it cites FIN-001.

5. Run `uv run check.py` and verify every line passes.
