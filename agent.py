"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import StateGraph, END
from mcp import ClientSession

from model_tools import list_tools, call_model, call_tool, tool_reply, ai_step, tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class State(TypedDict):
    """The agent's state as it loops between model and tool calls."""
    messages: list[types.Content]  # the conversation: user, model, tool results, model, ...
    reply: str  # the model's final answer text
    steps: list[dict]  # "What I did" entries in order
    ai_calls: int  # how many times we've called the model
    input_tokens: int  # summed across all AI calls
    output_tokens: int  # summed across all AI calls
    total_tokens: int  # summed across all AI calls
    tool_results: list[dict]  # [{"name": tool_name, "data": result}, ...]
    pending_tool_calls: list  # tool calls from the last model reply (for routing)


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    
    # Define the model step (calls AI, updates state)
    async def model_step(state: State) -> State:
        tools = await list_tools(session)
        result = await call_model(state["messages"], tools)
        
        # Append the model's Content to the conversation
        state["messages"].append(result["content"])
        
        # Update reply, counters, and tokens
        state["reply"] = result["text"]
        state["ai_calls"] += 1
        state["input_tokens"] += result["usage_metadata"]["input_tokens"]
        state["output_tokens"] += result["usage_metadata"]["output_tokens"]
        state["total_tokens"] += result["usage_metadata"]["total_tokens"]
        
        # Append the AI step
        state["steps"].append(ai_step(state["ai_calls"], result))
        
        # Store tool calls for routing
        state["pending_tool_calls"] = result["tool_calls"]
        
        return state
    
    # Define the tool step (calls tools, updates state)
    async def tools_step(state: State) -> State:
        calls_and_results = []
        
        for call in state["pending_tool_calls"]:
            start = time.time()
            try:
                result = await call_tool(session, call.name, call.args, asker_id)
                seconds = time.time() - start
                
                # Append tool step
                state["steps"].append(tool_step(call.name, result, seconds))
                
                # Save tool result for citations
                state["tool_results"].append({"name": call.name, "data": result})
                
                calls_and_results.append((call, result))
            except Exception as error:
                seconds = time.time() - start
                state["steps"].append(tool_step(call.name, error, seconds))
                calls_and_results.append((call, error))
        
        # Build the tool reply message and append to conversation
        state["messages"].append(tool_reply(calls_and_results))
        
        # Clear pending tool calls
        state["pending_tool_calls"] = []
        
        return state
    
    # Define the routing edge (decides where to go next)
    def route_after_model(state: State) -> str:
        # Stop if we've hit the limit
        if state["ai_calls"] >= MAX_AI_CALLS:
            return END
        
        # Go to tools if the model asked for them
        if state.get("pending_tool_calls"):
            return "tools"
        
        # Otherwise we're done (model gave an answer)
        return END
    
    # Build the graph
    graph = StateGraph(State)
    graph.add_node("model", model_step)
    graph.add_node("tools", tools_step)
    graph.add_conditional_edges("model", route_after_model, {"tools": "tools", END: END})
    graph.add_edge("tools", "model")
    graph.set_entry_point("model")
    
    compiled = graph.compile()
    
    # Initial state
    initial_state: State = {
        "messages": [types.Content(role="user", parts=[types.Part(text=text)])],
        "reply": "",
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_results": [],
        "pending_tool_calls": [],
    }
    
    # Run the graph
    final_state = await compiled.ainvoke(initial_state)
    
    # Return as plain dict (remove pending_tool_calls, it's internal)
    return {
        "reply": final_state["reply"],
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
