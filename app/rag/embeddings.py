import os

from dotenv import load_dotenv

from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

load_dotenv()


class EmbeddingService:

    def __init__(self):

        self.model = (
            HuggingFaceEmbeddings(
                model_name=os.getenv(
                    "EMBED_MODEL"
                )
            )
        )

    def get_model(self):

        return self.model