from datetime import datetime

from airflow import DAG
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator


IMAGE = "europe-north1-docker.pkg.dev/southern-frame-260615/airflow-project/dbt_v1:latest"


with DAG(
    dag_id="dbt_eth_project",
    description="Run dbt project for Ethereum data",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["dbt", "ethereum"],
) as dag:

    dbt_build = KubernetesPodOperator(
        task_id="dbt_build",
        name="dbt-build",
        image=IMAGE,
        image_pull_policy="Always",
        cmds=["dbt"],
        arguments=[
            "build",
            "--target", "gcp",
            "--profiles-dir", "/app",
        ],
        get_logs=True,
        is_delete_operator_pod=True,
    )