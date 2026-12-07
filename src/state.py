from typing import TypedDict

class AgentState(TypedDict):
    question: str
    search_required: bool
    search_results: str
    sources: list[dict]
    answer: str
