from pathlib import Path
from typing import List

from bs4 import BeautifulSoup
from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
)
from langchain_core.documents import Document


class DocumentLoader:

    @staticmethod
    def load_pdf(path: str) -> List[Document]:

        if not Path(path).exists():
            raise FileNotFoundError(path)

        loader = PyPDFLoader(path)

        docs = loader.load()

        for doc in docs:
            doc.metadata["source_type"] = "pdf"

        return docs

    @staticmethod
    def load_url(url: str) -> List[Document]:

        loader = WebBaseLoader(url)

        docs = loader.load()

        cleaned = []

        for doc in docs:

            soup = BeautifulSoup(
                doc.page_content,
                "html.parser"
            )

            text = soup.get_text(
                separator=" ",
                strip=True
            )

            cleaned.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": url,
                        "source_type": "url"
                    }
                )
            )

        return cleaned