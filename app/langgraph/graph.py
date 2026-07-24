from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from app.langgraph.nodes import (
    analyze_node,
    completeness_node,
    capa_node
)


class ComplaintState(TypedDict):

    complaint: str

    category: str
    risk: str
    summary: str

    completeness: str
    capa: str


builder = StateGraph(ComplaintState)

builder.add_node("Analyze", analyze_node)
builder.add_node("Completeness", completeness_node)
builder.add_node("CAPA", capa_node)

builder.add_edge(START, "Analyze")
builder.add_edge("Analyze", "Completeness")
builder.add_edge("Completeness", "CAPA")
builder.add_edge("CAPA", END)

graph = builder.compile()