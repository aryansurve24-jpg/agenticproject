"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.


class GetMyExpenseClaimsInput(BaseModel):
    """The checked input of get_my_expense_claims.
    
    This model accepts no fields, ensuring the AI model cannot specify an employee ID.
    """
    pass


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """Get your own expense claims from the system.

    Takes no input. Returns a JSON list of your expense claims, newest first by expense_date.
    Each claim has these fields:
    - claim_id: the claim identifier (e.g. EXP-0033)
    - employee_id: your employee ID
    - expense_date: date of expense in YYYY-MM-DD format
    - vendor: who was paid
    - category: expense type (e.g. meal, local_conveyance, client_entertainment)
    - amount: expense amount in rupees
    - status: claim status (e.g. pending, approved)
    - decided_by: who approved it (may be empty for pending claims)
    - submitted_on: date submitted in YYYY-MM-DD format

    Returns only your own claims, never other employees' claims.
    """
    # Step 4: Read and validate the asker_id
    asker_id = asker_id_from(ctx)
    if not asker_id:
        raise ValueError("No asker_id in request metadata")
    
    logger.info("get_my_expense_claims called by %s", asker_id)
    
    # Step 5: Read the expense claims CSV
    csv_path = Path(__file__).parent.parent / "data" / "expense_claims.csv"
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        all_claims = list(reader)
    
    # Step 6: Filter claims for the authenticated employee
    my_claims = [row for row in all_claims if row["employee_id"] == asker_id]
    
    # Step 7: Sort claims by date, newest first
    sorted_claims = sorted(my_claims, key=lambda row: row["expense_date"], reverse=True)
    
    # Step 8: Return as JSON
    return json.dumps(sorted_claims, ensure_ascii=False)
