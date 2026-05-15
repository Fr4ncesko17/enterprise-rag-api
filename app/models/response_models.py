from pydantic import BaseModel
from typing import List


class SourceModel(BaseModel):

    source: str
    chunk_index: int


class ChatResponse(BaseModel):

    query: str

    answer: str

    sources: List[SourceModel]

    confidence_score: float