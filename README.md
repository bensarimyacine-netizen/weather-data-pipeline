# Weather Data Engineering Pipeline

An end-to-end data engineering project that collects weather data from multiple cities, processes it using PySpark on Databricks, and orchestrates the pipeline with Apache Airflow.

## Project Overview

This project collects current weather observations from the Open-Meteo API for four cities:

- Montreal
- Toronto
- Vancouver
- New York

The data is extracted using Python and Pandas, processed with PySpark on Databricks, and stored in Delta and Parquet formats using a Medallion Architecture.

## Architecture

**Open-Meteo API → Python / Pandas → Databricks / PySpark → Bronze → Silver → Gold**

Apache Airflow orchestrates the execution of the Databricks Job.

## Pipeline Workflow

### 1. Data Extraction

- Fetches current weather data from the Open-Meteo API.
- Collects temperature, relative humidity, wind speed, city, and timestamp.
- Uses Python, Requests, and Pandas.

### 2. Bronze Layer — Raw Data

- Stores observations in a Delta table (`workspace.default.weather_bronze`).
- Uses `MERGE` to insert only new records, based on city and timestamp.

### 3. Silver Layer — Cleaned Data

- Removes duplicate records.
- Handles missing values.
- Converts columns to the appropriate data types.

### 4. Gold Layer — Aggregated Data

- Groups observations by city.
- Calculates total observations.
- Computes average temperature, humidity, and wind speed.

## Data Storage

Bronze is a Delta table. Silver and Gold are Parquet files in a Databricks Unity Catalog Volume:

- `silver/`
- `gold/`

## Workflow Orchestration

Apache Airflow runs locally using Docker and triggers a preconfigured Databricks Job.

- DAG: `weather_pipeline`
- Schedule: Daily (`@daily`)
- Databricks compute: Serverless

**Note:** Since Airflow runs locally, the computer and Docker must remain running for scheduled executions.

## Technologies Used

- Python
- Pandas
- PySpark
- Databricks
- Apache Airflow
- Docker
- Delta Lake
- Parquet
- Open-Meteo API
- Git / GitHub

## Project Structure

```text
weather-data-pipeline/
├── dags/
│   └── weather_pipeline.py
├── notebooks/
│   └── weather_pipeline.ipynb
├── Dockerfile
├── screenshots/
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Notes

1. Create a Databricks Unity Catalog Volume named `weather_volume`.
2. Configure the notebook paths to match the Volume location.
3. Create the Bronze Delta table `workspace.default.weather_bronze` (columns: `city`, `time`, `temperature`, `humidity`, `wind_speed`).
4. Create a Databricks Job using the weather pipeline notebook.
5. Configure the Airflow connection `databricks_default` with your Databricks workspace host and access token.
6. Start Airflow using Docker.

Never commit access tokens, passwords, or `.env` files to GitHub.

## Learning Objectives

This project demonstrates practical experience with:

- Building an end-to-end data pipeline.
- Extracting data from REST APIs.
- Processing data with PySpark.
- Implementing the Bronze, Silver, and Gold layers.
- Working with Databricks and Unity Catalog.
- Orchestrating workflows with Apache Airflow.
- Containerizing applications with Docker.

## Captures d'écran

![Architecture](screenshots/architecture.png)

![DAG Airflow](screenshots/airflow.png)

![Notebook](screenshots/notebook.png)

![Table Gold](screenshots/gold.png)

