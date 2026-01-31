from typing import List, Dict, Optional, TypedDict, Any
from pydantic import BaseModel, Field

# 1. Define structured objects for our Roadmap
class RoadmapItem(BaseModel):
    priority: int
    title: str
    issue_description: str
    impact_score: float
    status: str = Field(description="e.g., 'Fire to Extinguish' or 'Feature Request'")
    recommendation: str

# 2. Define the main Graph State
class AgentState(TypedDict):
    # Input from the user (e.g., "Analyze the last 3 months of Android reviews")
    task_description: str
    
    # Node 1 Output: List of identified pain points
    identified_trends: List[str]
    
    # Node 2 Output: Map of trend -> developer response status
    audit_log: Dict[str, Any]
    
    # Node 3 Output: The calculated scores for each trend
    impact_metrics: Dict[str, float]
    
    # Node 4 Output: The final structured roadmap
    final_roadmap: List[RoadmapItem]
    
    # Error tracking (optional but professional for a portfolio)
    errors: List[str]