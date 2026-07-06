from pydantic import BaseModel, Field
from typing import Optional
from src.state import SalesAgentState
from src.config import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

class VizSchema(BaseModel):
    chart_type: str = Field(description="The recommended chart type (e.g., 'bar', 'line', 'pie', 'kpi_card').")
    title: str = Field(description="A descriptive title for the visualization.")
    rationale: str = Field(description="Brief explanation of why this chart type was selected.")

def viz_agent_node(state: SalesAgentState) -> dict:
    """
    LLM node to select the correct chart type based on intent and KPIs.
    """
    print("--- VIZ AGENT ---")
    query = state.get("user_query", "")
    kpis = state.get("kpi_metrics", {})
    intent = state.get("intent_filters", {})
    
    llm = get_llm()
    structured_llm = llm.with_structured_output(VizSchema)
    
    system_prompt = (
        "You are a visualization expert. Based on the user's query, intent, and available KPIs, "
        "select the best chart type to display the data. "
        "Available chart types: 'bar', 'line', 'pie', 'kpi_card'."
    )
    system_msg = SystemMessage(content=system_prompt)
    
    content = f"User Query: {query}\nExtracted Intent: {intent}\nKPIs Computed: {kpis}"
    human_msg = HumanMessage(content=content)
    
    try:
        result = structured_llm.invoke([system_msg, human_msg])
        specs = result.model_dump()
    except Exception as e:
        print(f"Error selecting viz: {e}")
        specs = {"chart_type": "kpi_card", "title": "Sales Metrics", "rationale": "Fallback selection"}
        
    return {"viz_specs": specs}
