from app.graph.state import GraphState


def ask_clarification(state: GraphState):

    state["answer"] = (
        "I could not find enough relevant "
        "information. Please clarify your query."
    )

    return state