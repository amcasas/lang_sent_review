from langgraph.graph import StateGraph, START, END
from src.state import AgentState
from src.agents.analyzer import trend_analyzer_node
from src.agents.auditor import developer_auditor_node # <--- Add this
from src.agents.scorer import impact_scorer_node # (The one from my previous message)

workflow = StateGraph(AgentState)

workflow.add_node("analyzer", trend_analyzer_node)
workflow.add_node("auditor", developer_auditor_node) # <--- Register it
workflow.add_node("scorer", impact_scorer_node)

workflow.add_edge(START, "analyzer")
workflow.add_edge("analyzer", "auditor")
workflow.add_edge("auditor", "scorer")
workflow.add_edge("scorer", END)

app = workflow.compile()