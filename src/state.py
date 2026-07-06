import operator
from typing import Annotated, TypedDict, Any, List, Optional
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

class SalesAgentState(TypedDict):
    """
    Robust LangGraph State representing the workflow data at any point in time.
    Information is explicitly passed to prevent context window bloat.
    """
    # The original natural language prompt from the user
    user_query: str
    
    # Dictionary of structured entities (region, product, status, query type)
    intent_filters: dict
    
    # The actual Pandas DataFrame after filtering. 
    # (Stored as a dictionary/records or Any for purely in-memory graph)
    filtered_dataframe: Any
    
    # Computed deterministic metrics (revenue, win rate, etc.)
    kpi_metrics: dict
    
    # The configuration/JSON output for the chosen chart
    viz_specs: dict
    
    # The generated summary text
    narrator_draft: str
    
    # Enum/String ("accurate", "minor issues", "significant issues")
    verifier_verdict: str
    
    # Specific critique for the retry loop
    verifier_feedback: str
    
    # LangGraph standard message history
    messages: Annotated[list[AnyMessage], add_messages]
