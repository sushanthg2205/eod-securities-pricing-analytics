from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

from fetch_eod_data import fetch_data
from process_data import process_data
from store_data import store_data


default_args = {
    'owner': 'airflow',
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='eod_pricing_pipeline',
    default_args=default_args,
    description='EOD Securities Pricing Pipeline',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['finance', 'pipeline'],
) as dag:

    fetch_task = PythonOperator(
        task_id='fetch_eod_data',
        python_callable=fetch_data
    )

    process_task = PythonOperator(
        task_id='process_data',
        python_callable=process_data
    )

    fetch_task >> process_task
