import sys
from src.graph import build_graph

def run():
    print("Initializing Sales KPI Agent Swarm...")
    
    app = build_graph()
    
    print("\nGraph compiled successfully.")
    
    # Default query if none provided
    query = "Give me a summary of Closed Won deals for Enterprise Software in North America."
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        
    print(f"\nUser Query: {query}\n")
    
    # Initialize the state
    initial_state = {
        "user_query": query,
        "intent_filters": {},
        "filtered_dataframe": None,
        "kpi_metrics": {},
        "viz_specs": {},
        "narrator_draft": "",
        "verifier_verdict": "",
        "verifier_feedback": "",
        "messages": []
    }
    
    # Execute graph
    print("Executing graph...")
    # stream() allows us to see the progress
    for output in app.stream(initial_state):
        for key, value in output.items():
            # Node name is the key
            print(f"--- Finished Node: {key} ---")
            
    # Final state can be extracted or retrieved if we use invoke instead. 
    # Since we used stream, the last output isn't the full final state unless we accumulate,
    # so let's just invoke to get the final state cleanly.
    print("\n\n--- FINAL OUTPUT ---")
    final_state = app.invoke(initial_state)
    
    print("\n1. Intent Filters:")
    print(final_state.get("intent_filters"))
    
    print("\n2. KPI Metrics:")
    print(final_state.get("kpi_metrics"))
    
    print("\n3. Visualization Recommendation:")
    print(final_state.get("viz_specs"))
    
    print("\n4. Final Narrative Draft:")
    print(final_state.get("narrator_draft"))
    
    print("\n5. Verifier Verdict:")
    print(final_state.get("verifier_verdict"))

if __name__ == "__main__":
    run()
