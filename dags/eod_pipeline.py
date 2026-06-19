from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
from sqlalchemy import create_engine

POSTGRES_CONN = "postgresql://airflow:airflow@postgres:5432/market_data"

def extract():
    data = {
        "symbol": ["AAPL", "MSFT", "GOOG"],
        "trade_date": ["2026-05-19", "2026-05-19", "2026-05-19"],
        "open_price": [210.5, 430.2, 175.3],
        "high_price": [215.0, 435.0, 178.0],
        "low_price": [208.0, 428.0, 174.0],
        "close_price": [214.0, 433.5, 177.2],
        "volume": [50000000, 32000000, 28000000]
    }

    df = pd.DataFrame(data)

    df.to_csv("/tmp/stock_data.csv", index=False)

    print("Data extracted successfully")

def transform():
    df = pd.read_csv("/tmp/stock_data.csv")

    df["close_price"] = df["close_price"].round(2)

    df.to_csv("/tmp/stock_data_transformed.csv", index=False)

    print("Data transformed successfully")

def load():
    engine = create_engine(POSTGRES_CONN)

    df = pd.read_csv("/tmp/stock_data_transformed.csv")

    df.to_sql(
        "stock_prices",
        engine,
        if_exists="append",
        index=False
    )

    print("Data loaded into PostgreSQL successfully")

with DAG(
    dag_id="eod_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_task",
        python_callable=extract
    )

    transform_task = PythonOperator(
        task_id="transform_task",
        python_callable=transform
    )

    load_task = PythonOperator(
        task_id="load_task",
        python_callable=load
    )

    extract_task >> transform_task >> load_task