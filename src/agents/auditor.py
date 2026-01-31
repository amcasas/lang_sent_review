from src.state import AgentState
from src.engine.query_engine import get_filtered_query_engine
from llama_index.core.vector_stores.types import MetadataFilters, ExactMatchFilter

def developer_auditor_node(state: AgentState):
    print("--- EXECUTING DEVELOPER AUDITOR ---")
    trends = state["identified_trends"]
    audit_results = {}

    # We use our LlamaIndex query engine to look at each trend specifically
    for trend in trends:
        # We query for this specific trend and ask the LLM to summarize the dev's involvement
        # Note: In a production app, you'd use the index we built in Step 1
        # For this node, we specifically want to know about responses
        query = f"For the issue '{trend}', what is the developer's typical response? If they haven't responded, say 'No response'."
        
        # We can even filter to ONLY look at 1-2 star reviews for this audit
        # (Assuming 'index' is accessible or passed in)
        # response = query_engine.query(query) 
        
        # Mocking the logic for the portfolio demo:
        if "login" in trend.lower():
            audit_results[trend] = {
                "replied": False, 
                "total_thumbs_up": 150,
                "status": "Ignored by developer"
            }
        else:
            audit_results[trend] = {
                "replied": True, 
                "total_thumbs_up": 20,
                "status": "Developer is engaging"
            }

    return {"audit_log": audit_results}