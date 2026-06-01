import os

from typing import List

from dotenv import load_dotenv

from langchain_chroma import (
    Chroma
)

from langchain_core.documents import (
    Document
)

from app.rag.embeddings import (
    EmbeddingService
)

load_dotenv()


class VectorStore:

    def __init__(self):

        self.db = Chroma(
            persist_directory=os.getenv(
                "CHROMA_DIR"
            ),
            embedding_function=(
                EmbeddingService()
                .get_model()
            ),
        )

    def add_documents(
        self,
        docs: List[Document]
    ):

        self.db.add_documents(
            docs
        )

    def similarity_search(
        self,
        query: str,
        k: int = 5
    ):

        return self.db.similarity_search(
            query,
            k=k
        )

    def persist(self):

        pass