"""
My First Airflow DAG - Hello World Example
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator


# Default arguments for all tasks
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    dag_id='hello_world',
    default_args=default_args,
    description='My first Airflow DAG',
    schedule_interval=timedelta(days=1),
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['learning', 'example'],
) as dag:

    # Task 1: Print hello with Bash
    task_hello_bash = BashOperator(
        task_id='hello_bash',
        bash_command='echo "Hello from Bash!"',
    )

    # Task 2: Print hello with Python
    def print_hello():
        print("Hello from Python!")
        return "Hello returned!"

    task_hello_python = PythonOperator(
        task_id='hello_python',
        python_callable=print_hello,
    )

    # Task 3: Print current date
    def print_date(**context):
        execution_date = context['ds']
        print(f"Execution date: {execution_date}")

    task_print_date = PythonOperator(
        task_id='print_date',
        python_callable=print_date,
    )

    # Define task dependencies
    task_hello_bash >> task_hello_python >> task_print_date
