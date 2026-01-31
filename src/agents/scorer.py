from src.state import AgentState

def impact_scorer_node(state: AgentState):
    print("--- SCORING IMPACT ---")
    trends = state["identified_trends"]
    audit_log = state["audit_log"]
    
    scores = {}
    for trend in trends:
        # Example Logic: Thumbs up count + (10 if no dev response)
        engagement = audit_log.get(trend, {}).get("total_thumbs_up", 0)
        unresolved_penalty = 10 if not audit_log.get(trend, {}).get("replied") else 0
        
        scores[trend] = engagement + unresolved_penalty
        
    return {"impact_metrics": scores}