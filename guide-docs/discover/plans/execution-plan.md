# Execution Plan - Module 3b: Guard and Agent

## Files to Change

### 1. `guard.py`
Fill in the `refusal_for(text, asker_id)` function. This function:
- Uses a regular expression to find staff IDs (pattern: E followed by 3 digits, case-insensitive)
- Checks if any found ID is different from the asker's ID
- Returns `{"title": "...", "reason": "..."}` if another employee's ID is found
- Returns `None` otherwise

**Why first:** The guard is simpler than the agent and has no dependencies. Getting it working first means we can test the refusal path before building the agent loop.

### 2. `agent.py`
Fill in the `answer(session, text, asker_id)` function. This function:
- Defines a state TypedDict with: messages (conversation), reply (final text), steps (list), ai_calls (counter), input_tokens, output_tokens, total_tokens, tool_results (list)
- Defines a model_step node that calls `list_tools()` and `call_model()`, updates the state with the AI result, appends an ai_step, and increments ai_calls
- Defines a tool_step node that calls each requested tool with `call_tool()`, appends tool_step entries, builds a tool_reply message, and adds it to the conversation
- Defines a route_after_model edge function that checks: if ai_calls >= 4 or no tool_calls, return END; else return "tools"
- Builds a StateGraph with model_step as entry, edges from model_step to tools or END, and edge from tools back to model_step
- Compiles and runs the graph with the initial state
- Returns the final state as a dict with reply, steps, ai_calls, tokens, and tool_results

**Why second:** The agent depends on understanding LangGraph's StateGraph pattern, and it's the main deliverable.

## Tests to Write

No new test files. The locked `tests/test_module3b.py` already has all the tests needed:
- Guard refuses another employee's ID (uppercase and lowercase)
- Guard allows no ID or the asker's own ID
- Refused message makes no AI call and no tool call
- Agent calls tool then answers
- Steps are in order
- Tokens are summed
- Agent stops after 4 AI calls
- Two messages in a row through the chat route

## What I Will Not Do

1. **Conversation memory:** Not storing or using earlier messages from the user's session. Each message is independent.

2. **Questions back to the user:** Not building a way for the agent to ask the user for clarification. The agent uses only the tools.

3. **YAML allow-list:** Not building a configuration file that lists which employees can see whose claims. The guard blocks all cross-employee requests.

4. **Custom error messages per ID:** The refusal uses one standard message for all cases.

5. **Logging or metrics beyond what's already in model_tools:** Not adding extra logging, timing, or observability.

These features are in the full production build that the facilitator demonstrates, but they're outside this module's scope.

## Order of Work

1. Write `guard.py`: regex pattern, check logic, return refusal or None
2. Test the guard with `pytest tests/test_module3b.py -k guard`
3. Write `agent.py`: state TypedDict, model_step, tool_step, routing edge, graph compilation
4. Test the agent with `pytest tests/test_module3b.py`
5. Run the success criteria commands with ask.py
6. Run `uv run check.py`

This is one unit of work (the guard and agent together), delivered in one go.
