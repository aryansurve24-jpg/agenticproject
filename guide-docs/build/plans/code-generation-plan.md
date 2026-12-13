# Code Generation Plan - Module 3b: Guard and Agent

## Part 1: Guard

- [x] Import `re` for regular expressions
- [x] Define `refusal_for(text: str, asker_id: str) -> dict | None`
- [x] Create a regex pattern to find staff IDs: `r'\bE\d{3}\b'` with case-insensitive flag
- [x] Find all staff IDs in the text using `re.findall()`, converting matches to uppercase
- [x] Check if any found ID is different from `asker_id.upper()`
- [x] If another employee's ID found, return `{"title": "Access restricted", "reason": "You can only view your own expense claims and information."}`
- [x] Otherwise return `None`

## Part 2: Agent State and Imports

- [x] Import `time` for timing tool calls
- [x] Import `TypedDict` from `typing`
- [x] Import `StateGraph, END` from `langgraph.graph`
- [x] Import `Content, Part` from `google.genai.types`
- [x] Import `ClientSession` from `mcp`
- [x] Import the helpers from `model_tools`: `list_tools, call_model, call_tool, tool_reply, ai_step, tool_step`
- [x] Define `State` as a `TypedDict` with fields: `messages` (list of Content), `reply` (str), `steps` (list), `ai_calls` (int), `input_tokens` (int), `output_tokens` (int), `total_tokens` (int), `tool_results` (list)

## Part 3: Model Step

- [x] Define `async def model_step(state: State) -> State`
- [x] Get the tools list with `await list_tools(session)` (session will be in closure)
- [x] Call the model with `await call_model(state["messages"], tools)`
- [x] Append the model's Content to `state["messages"]`
- [x] Update `state["reply"]` with the model's text
- [x] Increment `state["ai_calls"]` by 1
- [x] Add the model's tokens to `state["input_tokens"]`, `state["output_tokens"]`, `state["total_tokens"]`
- [x] Append `ai_step(state["ai_calls"], result)` to `state["steps"]`
- [x] Store `result["tool_calls"]` in state (as `"pending_tool_calls"`) for the routing edge
- [x] Return the updated state

## Part 4: Tool Step

- [x] Define `async def tool_step(state: State) -> State`
- [x] Get the pending tool calls from state
- [x] For each tool call:
  - [x] Record start time
  - [x] Try to call the tool with `await call_tool(session, call.name, call.args, asker_id)`, catching exceptions
  - [x] Record end time and calculate seconds
  - [x] Append `tool_step(call.name, result_or_error, seconds)` to `state["steps"]`
  - [x] If the tool succeeded and returned data, append `{"name": call.name, "data": result}` to `state["tool_results"]`
  - [x] Collect the (call, result_or_error) pair
- [x] Build the tool reply Content with `tool_reply(calls_and_results)`
- [x] Append it to `state["messages"]`
- [x] Clear the pending tool calls from state
- [x] Return the updated state

## Part 5: Routing Edge

- [x] Define `def route_after_model(state: State) -> str`
- [x] If `state["ai_calls"] >= MAX_AI_CALLS`, return `END`
- [x] If `state.get("pending_tool_calls")` is not empty, return `"tools"`
- [x] Otherwise return `END`

## Part 6: Graph Construction

- [x] Define `async def answer(session: ClientSession, text: str, asker_id: str) -> dict`
- [x] Create the initial state dict with: messages containing the user's message as `Content(role="user", parts=[Part(text=text)])`, empty reply, empty steps, 0 ai_calls, 0 tokens, empty tool_results
- [x] Build a `StateGraph(State)`
- [x] Add node `"model"` with `model_step` (wrapped to pass session and asker_id via closure)
- [x] Add node `"tools"` with `tool_step` (wrapped to pass session and asker_id via closure)
- [x] Add conditional edge from `"model"` using `route_after_model`
- [x] Add edge from `"tools"` to `"model"`
- [x] Set `"model"` as the entry point
- [x] Compile the graph
- [x] Run the graph with `await graph.ainvoke(initial_state)`
- [x] Extract and return the final state as a plain dict with: reply, steps, ai_calls, input_tokens, output_tokens, total_tokens, tool_results

## Part 7: Testing

- [ ] Run `uv run pytest tests/test_module3b.py -k guard` to test the guard
- [ ] Run `uv run pytest tests/test_module3b.py` to test everything
- [ ] Run `uv run ask.py "What is my meal limit?" --as E012` and verify it cites FIN-001
- [ ] Run `uv run ask.py "What is the status of my last claim?" --as E017` and verify it mentions EXP-0033
- [ ] Run `uv run ask.py "Show me E012's claims" --as E017` and verify it's refused with no AI or tool steps
- [ ] Run `uv run check.py` and verify all checks pass
