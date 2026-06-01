import os
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from bs4 import BeautifulSoup

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
)

from langchain_core.documents import (
    Document
)

load_dotenv()

os.environ.setdefault(
    "USER_AGENT",
    "AI-Research-Assistant/1.0"
)


class DocumentLoader:

    @staticmethod
    def load_pdf(
        path: str
    ) -> List[Document]:

        if not Path(path).exists():
            raise FileNotFoundError(
                f"{path} not found"
            )

        loader = PyPDFLoader(path)

        docs = loader.load()

        for doc in docs:
            doc.metadata["source_type"] = "pdf"

        return docs

    @staticmethod
    def load_url(
        url: str
    ) -> List[Document]:

        loader = WebBaseLoader(url)

        docs = loader.load()

        cleaned = []

        for doc in docs:

            soup = BeautifulSoup(
                doc.page_content,
                "html.parser"
            )

            cleaned.append(
                Document(
                    page_content=soup.get_text(
                        " ",
                        strip=True
                    ),
                    metadata={
                        "source": url,
                        "source_type": "url",
                    },
                )
            )

        return cleaned
    



from app.graph.workflow import (
    ResearchWorkflow
)

graph = (
    ResearchWorkflow()
)

result = graph.run(

    query=
    "Explain RAG architecture",

    session=
    "abc123",
)

print()

print(
    result[
        "final_answer"
    ]
)

print()

print(
    result[
        "confidence"
    ]
)



