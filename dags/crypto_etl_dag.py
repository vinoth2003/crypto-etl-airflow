from airflow import DAG
from airflow.operators.python import PythonOperator

from datetime import datetime

import sys

sys.path.append("/opt/airflow/scripts")

from extract import extract_coin_data
from transform import transform_coin_data
from load import load_to_postgres


default_args = {
    "owner": "vinoth",
}


with DAG(
    dag_id="crypto_etl_pipeline",
    default_args=default_args,
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_data",
        python_callable=extract_coin_data,
    )

    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_coin_data,
    )

    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load_to_postgres,
    )

    extract_task >> transform_task >> load_task