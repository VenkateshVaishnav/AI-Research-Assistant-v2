from typing import List

from langchain_core.documents import Document

from app.rag.vectorstore import (
    VectorStore
)


class Retriever:

    def __init__(self):

        self.store = (
            VectorStore()
        )

    def retrieve(
        self,
        query: str,
        k: int = 5,
    ) -> List[Document]:

        return (
            self.store
            .similarity_search(
                query,
                k,
            )
        )