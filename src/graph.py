from langgraph.graph import StateGraph, END, START
from src.state import SalesAgentState
from src.agents.intent_agent import intent_agent_node
from src.agents.viz_agent import viz_agent_node
from src.agents.narrator_agent import narrator_agent_node
from src.agents.verifier_agent import verifier_agent_node
from src.tools.data_agent import data_agent_node
from src.tools.kpi_agent import kpi_agent_node

def verifier_router(state: SalesAgentState):
    """
    Conditional edge router for the Verifier Agent.
    Routes back to the Narrator Agent if significant issues are found,
    otherwise routes to END.
    """
    verdict = state.get("verifier_verdict", "accurate")
    if verdict == "significant issues":
        print(">> ROUTING: Significant issues detected. Looping back to Narrator.")
        return "narrator_agent"
    
    print(">> ROUTING: Narrative is accurate (or minor issues). Ending graph.")
    return END

def build_graph():
    """
    Compiles the LangGraph DAG, defining the state, nodes, and control flow.
    """
    # 1. Initialize StateGraph
    workflow = StateGraph(SalesAgentState)
    
    # 2. Add Nodes
    workflow.add_node("intent_agent", intent_agent_node)
    workflow.add_node("data_agent", data_agent_node)
    workflow.add_node("kpi_agent", kpi_agent_node)
    workflow.add_node("viz_agent", viz_agent_node)
    workflow.add_node("narrator_agent", narrator_agent_node)
    workflow.add_node("verifier_agent", verifier_agent_node)
    
    # 3. Define the Control Flow (Edges)
    # Standard linear flow
    workflow.add_edge(START, "intent_agent")
    workflow.add_edge("intent_agent", "data_agent")
    workflow.add_edge("data_agent", "kpi_agent")
    
    # Parallel branching from KPI to Viz and Narrator
    workflow.add_edge("kpi_agent", "viz_agent")
    workflow.add_edge("kpi_agent", "narrator_agent")
    
    # Merge both branches into Verifier. 
    # LangGraph allows list of start nodes for fan-in merging.
    try:
        workflow.add_edge(["viz_agent", "narrator_agent"], "verifier_agent")
    except TypeError:
        # Fallback for older langgraph versions
        workflow.add_edge("viz_agent", "verifier_agent")
        workflow.add_edge("narrator_agent", "verifier_agent")
    
    # 4. The Conditional Loop
    workflow.add_conditional_edges(
        "verifier_agent",
        verifier_router,
        {
            "narrator_agent": "narrator_agent",
            END: END
        }
    )
    
    # Compile the graph
    app = workflow.compile()
    
    return app
