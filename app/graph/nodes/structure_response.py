from app.graph.state import GraphState


def structure_response(state: GraphState):

    return {
        "query": state["query"],
        "answer": state["answer"],
        "sources": state["sources"],
        "confidence_score": state["confidence_score"]
    }