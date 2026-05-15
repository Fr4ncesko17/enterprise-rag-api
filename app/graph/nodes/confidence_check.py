from app.graph.state import GraphState


def confidence_check(state: GraphState):

    retrieved_chunks = state["retrieved_chunks"]

    if len(retrieved_chunks) == 0:

        state["confidence_score"] = 0.1
        state["needs_clarification"] = True

    elif len(retrieved_chunks) < 2:

        state["confidence_score"] = 0.5
        state["needs_clarification"] = False

    else:

        state["confidence_score"] = 0.9
        state["needs_clarification"] = False

    return state