import dotenv
from src.graph import app

dotenv.load_dotenv()

def run_app_whisperer(user_query: str):
    # Initial State
    initial_state = {
        "task_description": user_query,
        "identified_trends": [],
        "audit_log": {},
        "impact_metrics": {},
        "final_roadmap": []
    }
    
    # Start the LangGraph execution
    result = app.invoke(initial_state)
    
    for item in result["final_roadmap"]:
        print(f"[{item.status}] {item.title} - Score: {item.impact_score}")

if __name__ == "__main__":
    run_app_whisperer("Analyze reviews from the last month for the Android app.")