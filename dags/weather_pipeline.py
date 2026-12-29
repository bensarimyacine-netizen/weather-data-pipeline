from datetime import datetime

from airflow.sdk import DAG
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator


with DAG(
    dag_id="weather_pipeline",
    start_date=datetime(2026, 9, 14),
    schedule="@daily",
    catchup=False,
    tags=["weather", "databricks"],
) as dag:

    run_databricks_job = DatabricksRunNowOperator(
        task_id="run_databricks_weather_pipeline",
        databricks_conn_id="databricks_default",
        job_id=912551469360849,
        retries=2;
    )