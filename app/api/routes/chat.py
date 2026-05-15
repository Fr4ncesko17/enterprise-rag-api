from fastapi import APIRouter, HTTPException

from app.models.chat_models import ChatRequest
from app.models.response_models import ChatResponse

from app.graph.workflow import graph

router = APIRouter()


@router.post(
    "/ask",
    response_model=ChatResponse
)
async def ask_question(request: ChatRequest):

    try:

        result = graph.invoke({

            "query": request.query,
            "retrieved_chunks": [],
            "sources": [],
            "confidence_score": 0.0,
            "answer": "",
            "needs_clarification": False
        })

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )