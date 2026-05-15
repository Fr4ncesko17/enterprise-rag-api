from fastapi import APIRouter, UploadFile, File
import shutil

from app.utils.chunking import ChunkingService
from app.services.embedding_service import EmbeddingService
from app.services.document_processor import DocumentProcessor
from app.services.vector_db_service import VectorDBService
from app.services.retrieval_service import RetrievalService
from app.services.rag_service import RAGService

router = APIRouter()

UPLOAD_DIRECTORY = "data/uploads"


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):

    file_path = f"{UPLOAD_DIRECTORY}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = (
        DocumentProcessor.extract_text_from_pdf(
            file_path
        )
    )

    chunks = ChunkingService.split_text(
        extracted_text
    )

    embeddings = (
        EmbeddingService.generate_embeddings(
            chunks
        )
    )

    VectorDBService.store_document_chunks(
        chunks=chunks,
        embeddings=embeddings,
        filename=file.filename
    )

    return {
        "filename": file.filename,
        "characters": len(extracted_text),
        "chunks": len(chunks),
        "embedding_dimension": len(embeddings[0]),
        "first_chunk": chunks[0],
        "preview": extracted_text[:500]
    }

@router.get("/search")
async def search_documents(
    query: str,
    source: str | None = None
):

    results = RetrievalService.search(
        query=query,
        source=source
    )

    return {
        "query": query,
        "source_filter": source,
        "results": results
    }

@router.get("/ask")
async def ask_question(
    query: str,
    source: str | None = None
):

    response = RAGService.generate_answer(
        query=query,
        source=source
    )

    return response