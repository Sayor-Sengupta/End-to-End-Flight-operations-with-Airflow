import sys
from pathlib import Path
from datetime import datetime,timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

airflow_home = Path("/opt/airflow")

if str(airflow_home) not in sys.path:
    sys.path.insert(0,str(airflow_home))
    
from scripts.bronze_inject import run_bronze_ingestion
from scripts.silver_transform import run_silver_transform
from scripts.gold_aggregate import run_gold_aggregate

default_args = {
    "owner" : "airflow",
    "retries" : 0,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id = "flights_ops_medallion_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 3 , 28),
    schedule_interval="*/30 * * * *",
    catchup=False,
) as dag :
    bronze = PythonOperator(
        task_id = "bronze_ingest",
        python_callable=run_bronze_ingestion
    )
    silver = PythonOperator(
        task_id  = "silver_transform",
        python_callable= run_silver_transform
    )
    
    gold = PythonOperator(
        
        task_id = "gold_aggregate",
        python_callable=run_gold_aggregate
    )
    
    bronze >> silver >> gold
    







