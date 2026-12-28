FROM apache/airflow:3.3.1

RUN pip install --no-cache-dir \
    "apache-airflow==3.3.1" \
    apache-airflow-providers-databricks \
    pandas \
    requests \
    psycopg[binary] \
    python-dotenv