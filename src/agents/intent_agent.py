from pydantic import BaseModel, Field
from typing import Optional
from src.state import SalesAgentState
from src.config import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

class IntentSchema(BaseModel):
    region: Optional[str] = Field(description="The geographic region mentioned in the query. Use 'All' if not specified.")
    product: Optional[str] = Field(description="The product category mentioned in the query. Use 'All' if not specified.")
    status: Optional[str] = Field(description="The deal status (e.g., 'Closed Won', 'Closed Lost', 'In Progress'). Use 'All' if not specified.")
    query_type: Optional[str] = Field(description="The type of information requested (e.g., 'Summary', 'Comparison', 'Trend').")

def intent_agent_node(state: SalesAgentState) -> dict:
    """
    LLM node to parse the user query into structured intent filters.
    """
    print("--- INTENT AGENT ---")
    query = state.get("user_query", "")
    
    llm = get_llm()
    structured_llm = llm.with_structured_output(IntentSchema)
    
    system_msg = SystemMessage(content="You are an intent extractor for a sales KPI dashboard. Extract filtering criteria from the user's query.")
    human_msg = HumanMessage(content=query)
    
    # Invoke LLM
    try:
        result = structured_llm.invoke([system_msg, human_msg])
        filters = result.model_dump()
    except Exception as e:
        print(f"Error extracting intent: {e}")
        # Default filters on failure
        filters = {"region": "All", "product": "All", "status": "All", "query_type": "Summary"}
        
    return {"intent_filters": filters}
