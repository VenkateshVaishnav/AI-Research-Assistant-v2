import mlflow

mlflow.set_tracking_uri(
    "http://localhost:5000"
)

mlflow.set_experiment(
    "AI-Research-Assistant"
)

with mlflow.start_run():

    mlflow.log_param(
        "query",
        "test"
    )

    mlflow.log_metric(
        "score",
        100
    )

print("MLflow test successful")