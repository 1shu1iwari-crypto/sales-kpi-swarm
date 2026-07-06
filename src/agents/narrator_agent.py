from src.state import SalesAgentState
from src.config import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

def narrator_agent_node(state: SalesAgentState) -> dict:
    """
    LLM node to draft a 2-4 sentence analytical summary based on KPIs.
    Ingests verifier_feedback if this is a retry attempt.
    """
    print("--- NARRATOR AGENT ---")
    kpis = state.get("kpi_metrics", {})
    query = state.get("user_query", "")
    feedback = state.get("verifier_feedback", "")
    
    llm = get_llm()
    
    system_prompt = (
        "You are an expert sales analyst. Write a concise, 2-4 sentence analytical summary "
        "of the provided KPI metrics in the context of the user's query. "
        "Focus on the numbers and their implications. Do not hallucinate data."
    )
    
    if feedback:
        system_prompt += f"\n\nCRITICAL FEEDBACK FROM PREVIOUS DRAFT: {feedback}\nYou MUST address this feedback and correct any errors in your new draft."
        
    system_msg = SystemMessage(content=system_prompt)
    
    content = f"User Query: {query}\nKPIs Computed: {kpis}"
    human_msg = HumanMessage(content=content)
    
    try:
        result = llm.invoke([system_msg, human_msg])
        draft = result.content
    except Exception as e:
        print(f"Error drafting narrative: {e}")
        draft = "Unable to generate summary due to an error."
        
    return {"narrator_draft": draft}
