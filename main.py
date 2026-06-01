from contextlib import asynccontextmanager
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from loguru import logger

print("STEP 1 - MAIN STARTED")
print("STEP 2 - IMPORTING ROUTES")

from app.api.routes import router

print("STEP 3 - ROUTES IMPORTED")

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info(
        "Starting AI Research Assistant"
    )

    os.makedirs(
        "data",
        exist_ok=True
    )

    os.makedirs(
        "vectorstore",
        exist_ok=True
    )

    yield

    logger.info(
        "Shutting down"
    )


app = FastAPI(

    title=os.getenv(
        "APP_NAME"
    ),

    version=os.getenv(
        "APP_VERSION"
    ),

    lifespan=lifespan
)


app.include_router(
    router,
    prefix="/api",
    tags=["Research Assistant"]
)


@app.get("/")
async def root():

    return {

        "status": "Running",

        "service":
        os.getenv(
            "APP_NAME"
        ),

        "version":
        os.getenv(
            "APP_VERSION"
        )
    }


@app.get("/health")
async def health():

    return {

        "healthy": True
    }


if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        "main:app",

        host=os.getenv(
            "HOST"
        ),

        port=int(
            os.getenv(
                "PORT"
            )
        ),

        reload=True
    )