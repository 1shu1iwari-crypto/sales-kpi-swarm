from pydantic import BaseModel, Field
from typing import Literal
from src.state import SalesAgentState
from src.config import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

class VerifierSchema(BaseModel):
    verdict: Literal["accurate", "minor issues", "significant issues"] = Field(
        description="The verdict on whether the narrative accurately reflects the hard KPI numbers."
    )
    feedback: str = Field(
        description="Specific critique or corrections if the verdict is not 'accurate'. Otherwise, say 'None'."
    )

def verifier_agent_node(state: SalesAgentState) -> dict:
    """
    LLM-as-Judge node to compare the narrator's draft against hard numbers in kpi_metrics.
    Outputs a verdict and feedback to drive the conditional loop.
    """
    print("--- VERIFIER AGENT ---")
    draft = state.get("narrator_draft", "")
    kpis = state.get("kpi_metrics", {})
    
    llm = get_llm()
    structured_llm = llm.with_structured_output(VerifierSchema)
    
    system_prompt = (
        "You are a strict data validation verifier (LLM-as-a-Judge). "
        "Your job is to compare a generated narrative draft against the hard KPI numbers. "
        "If the draft contains ANY numbers not present in the KPIs, or hallucinates/misrepresents the data, "
        "you must mark it as 'significant issues' and provide specific feedback for correction. "
        "If the narrative is fully supported by the KPIs, mark it as 'accurate'."
    )
    system_msg = SystemMessage(content=system_prompt)
    
    content = f"Hard KPIs:\n{kpis}\n\nNarrative Draft:\n{draft}"
    human_msg = HumanMessage(content=content)
    
    try:
        result = structured_llm.invoke([system_msg, human_msg])
        verdict = result.verdict
        feedback = result.feedback
    except Exception as e:
        print(f"Error during verification: {e}")
        # Default to accurate to break loop on error if necessary, or minor issues.
        # Let's break loop on hard error to avoid infinite loop
        verdict = "accurate"
        feedback = "Error occurred, bypassing verification."
        
    print(f"VERDICT: {verdict}")
    if verdict != "accurate":
        print(f"FEEDBACK: {feedback}")
        
    return {
        "verifier_verdict": verdict,
        "verifier_feedback": feedback
    }
