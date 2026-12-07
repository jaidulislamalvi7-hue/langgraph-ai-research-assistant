
from langgraph.graph import StateGraph, START, END

from src.state import AgentState
from src.nodes import analyze_question, search_web, generate_answer


# Decide which path the graph should follow
def route_question(state: AgentState):
    if state["search_required"]:
        return "search"
    return "direct"


# Create the graph
builder = StateGraph(AgentState)


# Register nodes
builder.add_node("analyze_question", analyze_question)
builder.add_node("search_web", search_web)
builder.add_node("generate_answer", generate_answer)


# Define workflow connections
builder.add_edge(START, "analyze_question")

builder.add_conditional_edges(
    "analyze_question",
    route_question,
    {
        "search": "search_web",
        "direct": "generate_answer"
    }
)

builder.add_edge("search_web", "generate_answer")
builder.add_edge("generate_answer", END)


# Compile the graph
graph = builder.compile()
