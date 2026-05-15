from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_db_service import (
    VectorDBService
)


class RetrievalService:

    @staticmethod
    def search(
        query: str,
        top_k: int = 3,
        source: str | None = None
    ):

        query_embedding = (
            EmbeddingService.model.encode(
                query
            ).tolist()
        )

        query_params = {
            "query_embeddings": [
                query_embedding
            ],
            "n_results": top_k
        }

        if source:

            query_params["where"] = {
                "source": source
            }

        results = (
            VectorDBService.collection.query(
                **query_params
            )
        )

        return results