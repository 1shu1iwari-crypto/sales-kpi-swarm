import pandas as pd
from src.state import SalesAgentState

def kpi_agent_node(state: SalesAgentState) -> dict:
    """
    Pure Python node (NO LLM) to compute deterministic metrics:
    total revenue, win rate, and average deal size.
    """
    print("--- KPI AGENT ---")
    df = state.get("filtered_dataframe", pd.DataFrame())
    
    if df.empty:
        return {
            "kpi_metrics": {
                "total_revenue": 0,
                "win_rate": 0.0,
                "avg_deal_size": 0,
                "total_deals": 0
            }
        }
        
    # Compute Revenue
    # Ensure revenue is numeric
    revenue_series = pd.to_numeric(df["revenue"], errors="coerce").fillna(0)
    total_revenue = float(revenue_series.sum())
    
    # Compute Win Rate (Closed Won / Total Deals)
    total_deals = len(df)
    won_deals = len(df[df["status"].str.contains("Closed Won", case=False, na=False)])
    win_rate = (won_deals / total_deals) if total_deals > 0 else 0.0
    
    # Compute Average Deal Size (Total Revenue / Total Deals) or based on Closed Won
    avg_deal_size = total_revenue / total_deals if total_deals > 0 else 0.0
    
    kpi_metrics = {
        "total_revenue": round(total_revenue, 2),
        "win_rate": round(win_rate * 100, 2), # as percentage
        "avg_deal_size": round(avg_deal_size, 2),
        "total_deals": total_deals,
        "won_deals": won_deals
    }
    
    return {"kpi_metrics": kpi_metrics}
