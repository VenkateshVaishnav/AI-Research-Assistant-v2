from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
)

from app.api.schemas import (
    QueryRequest,
    URLRequest,
)

print("STEP 4 - ROUTES FILE START")
print("STEP 5 - IMPORTING WORKFLOW")

from app.graph.workflow import (
    ResearchWorkflow,
)

print("STEP 6 - WORKFLOW IMPORTED")
from app.rag.loader import (
    DocumentLoader,
)

from app.rag.splitter import (
    TextChunker,
)

from app.rag.vectorstore import (
    VectorStore,
)


router = APIRouter()


def index_documents(docs):

    chunks = (
        TextChunker()
        .split(docs)
    )

    store = (
        VectorStore()
    )

    store.add_documents(
        chunks
    )


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    try:

        if not file.filename:

            raise HTTPException(
                status_code=400,
                detail="No file selected"
            )

        if not file.filename.lower().endswith(
            ".pdf"
        ):

            raise HTTPException(
                status_code=400,
                detail="Only PDF files supported"
            )

        Path(
            "data"
        ).mkdir(
            exist_ok=True
        )

        filepath = (
            f"data/"
            f"{uuid4()}_"
            f"{file.filename}"
        )

        with open(
            filepath,
            "wb"
        ) as f:

            shutil.copyfileobj(
                file.file,
                f
            )

        docs = (
            DocumentLoader
            .load_pdf(
                filepath
            )
        )

        index_documents(
            docs
        )

        return {
            "message":
            "PDF uploaded successfully",

            "filename":
            file.filename
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/url")
async def upload_url(
    body: URLRequest
):

    try:

        docs = (
            DocumentLoader
            .load_url(
                str(
                    body.url
                )
            )
        )

        index_documents(
            docs
        )

        return {
            "message":
            "URL indexed successfully"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/query")
async def query(
    body: QueryRequest
):

    try:

        # Create workflow only when needed
        workflow = (
            ResearchWorkflow()
        )

        result = (
            workflow.run(
                query=body.query,
                session=body.session_id,
            )
        )

        return {

            "answer":
            result.get(
                "final_answer",
                ""
            ),

            "confidence":
            result.get(
                "confidence",
                0
            ),

            "citations":
            result.get(
                "citations",
                []
            )
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )