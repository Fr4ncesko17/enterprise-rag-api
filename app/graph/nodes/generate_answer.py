from app.graph.state import GraphState
from app.services.gemini_service import llm


def generate_answer(state: GraphState):

    context = "\n\n".join(
        state["retrieved_chunks"]
    )

    query = state["query"]

    prompt = f"""
    You are an enterprise AI assistant.

    Use ONLY the provided context.

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state