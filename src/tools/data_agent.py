import pandas as pd
import os
from src.state import SalesAgentState

def data_agent_node(state: SalesAgentState) -> dict:
    """
    Pure Python node (NO LLM) to filter the Pandas DataFrame 
    based on intent_filters extracted by the Intent Agent.
    """
    print("--- DATA AGENT ---")
    intent_filters = state.get("intent_filters", {})
    
    # Path to the data file
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    data_path = os.path.join(base_dir, "data", "dummy_sales.csv")
    
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        # Provide an empty df or handle it gracefully if data doesn't exist
        print(f"Data file not found at {data_path}")
        df = pd.DataFrame(columns=["id", "region", "product", "status", "revenue", "deal_size", "date"])
    
    # Apply filters if they exist
    region = intent_filters.get("region")
    product = intent_filters.get("product")
    status = intent_filters.get("status")
    
    if region and region.lower() != "all":
        df = df[df["region"].str.contains(region, case=False, na=False)]
        
    if product and product.lower() != "all":
        df = df[df["product"].str.contains(product, case=False, na=False)]
        
    if status and status.lower() != "all":
        df = df[df["status"].str.contains(status, case=False, na=False)]
        
    # Return the updated state
    return {"filtered_dataframe": df}
