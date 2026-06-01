import os

from langgraph.graph import (
    StateGraph,
    END,
)

from app.graph.state import (
    ResearchState
)
print("STEP 7 - WORKFLOW FILE START")
print("STEP 8 - IMPORTING AGENTS")

from app.graph.agents import (
    planner_agent,
    retriever_agent,
    analyst_agent,
    critic_agent,
)

print("STEP 9 - AGENTS IMPORTED")

from app.services.mlflow_tracker import (
    MLFlowTracker
)


class ResearchWorkflow:

    def __init__(self):

        graph = StateGraph(
            ResearchState
        )

        graph.add_node(
            "planner",
            planner_agent
        )

        graph.add_node(
            "retriever",
            retriever_agent
        )

        graph.add_node(
            "analyst",
            analyst_agent
        )

        graph.add_node(
            "critic",
            critic_agent
        )

        graph.set_entry_point(
            "planner"
        )

        graph.add_edge(
            "planner",
            "retriever"
        )

        graph.add_edge(
            "retriever",
            "analyst"
        )

        graph.add_edge(
            "analyst",
            "critic"
        )

        graph.add_edge(
            "critic",
            END
        )

        self.graph = graph.compile()

        # MLflow tracker
        self.tracker = MLFlowTracker()

    def run(
        self,
        query: str,
        session: str
    ):

        start_time = (
            self.tracker.start_run(
                query=query,
                session_id=session,
            )
        )

        result = self.graph.invoke(
            {
                "query": query,
                "session_id": session,
                "retrieved_docs": [],
                "citations": [],
            }
        )

        self.tracker.end_run(
            start_time=start_time,

            confidence=result.get(
                "confidence",
                0
            ),

            retrieved_docs=len(
                result.get(
                    "retrieved_docs",
                    []
                )
            ),

            model_name=os.getenv(
                "LLM_MODEL",
                "unknown"
            ),
        )

        return result