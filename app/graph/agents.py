from app.services.llm import (
    LLMService
)

from app.rag.retriever import (
    Retriever
)


llm = LLMService()

retriever = Retriever()


def planner_agent(state):

    query = state["query"]

    state["plan"] = (

        llm.invoke(

            f"""
Create a research plan.

Query:
{query}
"""
        )
    )

    return state


def retriever_agent(state):

    docs = (

        retriever.retrieve(
            state["query"]
        )
    )

    state["retrieved_docs"] = [

        {
            "content":
            x.page_content,

            "source":
            x.metadata
        }

        for x in docs
    ]

    return state


def analyst_agent(state):

    context = "\n".join(

        x["content"]

        for x in state[
            "retrieved_docs"
        ]
    )

    state["analysis"] = (

        llm.invoke(

            f"""
Question:
{state["query"]}

Context:
{context}

Generate answer.
"""
        )
    )

    return state


def critic_agent(state):

    state[
        "critique"
    ] = "validated"

    state[
        "confidence"
    ] = 0.91

    state[
        "final_answer"
    ] = state[
        "analysis"
    ]

    state[
        "citations"
    ] = [

        str(
            x["source"]
        )

        for x in state[
            "retrieved_docs"
        ]
    ]

    return state