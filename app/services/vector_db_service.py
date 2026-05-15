import chromadb
from chromadb.config import Settings


class VectorDBService:

    client = chromadb.PersistentClient(
        path="data/chroma"
    )

    collection = client.get_or_create_collection(
        name="enterprise_documents"
    )

    @staticmethod
    def store_document_chunks(
        chunks,
        embeddings,
        filename
    ):

        ids = []

        metadatas = []

        for index, chunk in enumerate(chunks):

            ids.append(
                f"{filename}_{index}"
            )

            metadatas.append({
                "source": filename,
                "chunk_index": index
            })

        VectorDBService.collection.add(
            documents=chunks,
            embeddings=embeddings.tolist(),
            metadatas=metadatas,
            ids=ids
        )