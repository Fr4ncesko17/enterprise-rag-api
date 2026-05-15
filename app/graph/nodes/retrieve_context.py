from app.graph.state import GraphState
from app.services.vector_store import VectorStoreService

from app.core.logger import logger


def retrieve_context(state: GraphState):

    query = state["query"]

    logger.info(
        f"Retrieving context for query: {query}"
    )

    results = VectorStoreService.search_documents(
        query
    )

    documents = results["documents"][0]

    metadatas = results["metadatas"][0]

    state["retrieved_chunks"] = documents

    state["sources"] = metadatas

    logger.info(
        f"Retrieved {len(documents)} chunks"
    )

    return state