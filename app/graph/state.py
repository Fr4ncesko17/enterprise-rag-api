from typing import TypedDict, List, Optional


class GraphState(TypedDict):

    query: str

    retrieved_chunks: List[str]

    sources: List[dict]

    confidence_score: float

    answer: str

    needs_clarification: bool