# airflow DAG template (put in your Airflow dags folder)
from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime
with DAG('daily_alerts', start_date=datetime(2025,1,1), schedule_interval='@hourly', catchup=False) as dag:
    run_alerts = BashOperator(task_id='run_alerts', bash_command='python3 /path/to/daily_alerts.py')
