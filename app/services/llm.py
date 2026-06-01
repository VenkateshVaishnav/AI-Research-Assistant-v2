import os

from dotenv import load_dotenv

from langchain_community.chat_models import (
    ChatOllama
)

load_dotenv()


class LLMService:

    def __init__(self):

        self.model_name = os.getenv(
            "LLM_MODEL",
            "phi3"
        )

        self.base_url = os.getenv(
            "OLLAMA_HOST",
            "http://localhost:11434"
        )

        self.model = ChatOllama(

            model=self.model_name,

            base_url=self.base_url,

            temperature=0.2,

            num_gpu=0,
        )

    def invoke(
        self,
        prompt: str
    ) -> str:

        try:

            result = self.model.invoke(
                prompt
            )

            return result.content

        except Exception as e:

            raise RuntimeError(
                f"LLM invocation failed: {str(e)}"
            )

    def get_model_name(
        self
    ) -> str:

        return self.model_name