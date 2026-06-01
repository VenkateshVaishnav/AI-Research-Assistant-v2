from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
)


class TextChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):

        self.splitter = (
            RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
                separators=[
                    "\n\n",
                    "\n",
                    ".",
                    " "
                ],
            )
        )

    def split(
        self,
        docs: List[Document]
    ) -> List[Document]:

        chunks = (
            self.splitter.split_documents(
                docs
            )
        )

        for idx, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = idx

        return chunks