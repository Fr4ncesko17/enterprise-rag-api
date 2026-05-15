from app.graph.state import GraphState


def analyze_query(state: GraphState):

    query = state["query"]

    print(f"Analyzing query: {query}")

    return state