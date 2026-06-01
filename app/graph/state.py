from typing import TypedDict
from typing import List
from typing import Dict


class ResearchState(TypedDict):

    query: str

    plan: str

    retrieved_docs: List[Dict]

    analysis: str

    critique: str

    final_answer: str

    confidence: float

    citations: List[str]

    session_id: str