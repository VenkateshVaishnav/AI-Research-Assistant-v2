from pydantic import (
    BaseModel,
    HttpUrl,
)

from typing import Optional
from typing import List


class URLRequest(BaseModel):

    url: HttpUrl


class QueryRequest(BaseModel):

    query: str

    session_id: str


class ResearchResponse(BaseModel):

    answer: str

    confidence: float

    citations: List[str]


class UploadResponse(BaseModel):

    message: str

    filename: str


class ErrorResponse(BaseModel):

    detail: str