from fastapi import FastAPI

from app.api.routes.documents import router as documents_router
from app.services.gemini_service import test_gemini

app = FastAPI(
    title="Enterprise RAG API",
    version="1.0.0"
)

app.include_router(
    documents_router,
    prefix="/documents",
    tags=["Documents"]
)


@app.get("/")
def root():

    return {
        "message": "Enterprise RAG API Running"
    }


@app.get("/test-llm")
def test_llm():

    response = test_gemini()

    return {
        "response": response
    }