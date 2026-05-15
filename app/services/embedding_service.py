from sentence_transformers import SentenceTransformer


class EmbeddingService:

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    @staticmethod
    def generate_embeddings(text_chunks):

        embeddings = (
            EmbeddingService.model.encode(
                text_chunks
            )
        )

        return embeddings