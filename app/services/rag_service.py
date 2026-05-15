from app.services.retrieval_service import (
    RetrievalService
)

from app.services.gemini_service import (
    llm
)


class RAGService:

    @staticmethod
    def generate_answer(
        query: str,
        source: str | None = None
    ):

        retrieval_results = (
            RetrievalService.search(
                query=query,
                source=source
            )
        )

        retrieved_chunks = (
            retrieval_results["documents"][0]
        )

        context = "\n\n".join(
            retrieved_chunks
        )

        prompt = f"""
You are an enterprise AI assistant.

Use ONLY the provided context to answer
the user's question.

If the information is partially available,
provide the closest relevant answer.

Do not invent information.

Context:
{context}

Question:
{query}

Answer:
"""

        response = llm.invoke(prompt)

        return {
            "query": query,
            "answer": response.content[0]["text"],
            "sources": retrieval_results["metadatas"][0]
        }