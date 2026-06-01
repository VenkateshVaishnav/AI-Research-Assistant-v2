import time
import mlflow


class MLFlowTracker:

    def __init__(self):

        mlflow.set_tracking_uri(
            "http://localhost:5000"
        )

        mlflow.set_experiment(
            "AI-Research-Assistant"
        )

    def start_run(
        self,
        query: str,
        session_id: str
    ):

        mlflow.start_run()

        mlflow.log_param(
            "query",
            query
        )

        mlflow.log_param(
            "session_id",
            session_id
        )

        return time.time()

    def end_run(
        self,
        start_time: float,
        confidence: float,
        retrieved_docs: int,
        model_name: str,
    ):

        latency = (
            time.time()
            - start_time
        )

        mlflow.log_metric(
            "latency_seconds",
            latency
        )

        mlflow.log_metric(
            "confidence",
            confidence
        )

        mlflow.log_metric(
            "retrieved_docs",
            retrieved_docs
        )

        mlflow.log_param(
            "model",
            model_name
        )

        mlflow.end_run()