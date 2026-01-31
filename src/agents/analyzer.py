from src.state import AgentState
from src.engine.query_engine import get_filtered_query_engine, build_app_review_index

# This function IS the node
def trend_analyzer_node(state: AgentState):
    print("--- EXECUTING TREND ANALYZER ---")
    
    # 1. Access the index (you would typically load this from storage)
    # For now, let's assume 'index' is initialized
    query_engine = get_filtered_query_engine(index)
    
    # 2. Ask LlamaIndex to identify trends based on the task_description
    query = f"Based on these reviews, what are the 3 most common user complaints? {state['task_description']}"
    response = query_engine.query(query)
    
    # 3. Process the response into a list (simplified)
    trends = str(response).split("\n") 
    
    # 4. Return the UPDATE to the state
    return {"identified_trends": trends}