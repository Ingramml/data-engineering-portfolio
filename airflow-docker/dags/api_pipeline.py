"""
API Data Pipeline - Fetches data from a public API
"""
from datetime import datetime, timedelta
import json
from airflow import DAG
from airflow.operators.python import PythonOperator


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=2),
}


def extract_data(**context):
    """Extract data from a public API"""
    import requests

    # Using JSONPlaceholder - a free fake API
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json()

    # Push data to XCom for next task
    context['ti'].xcom_push(key='raw_data', value=data[:10])  # First 10 posts
    print(f"Extracted {len(data)} posts")
    return len(data)


def transform_data(**context):
    """Transform the extracted data"""
    ti = context['ti']
    raw_data = ti.xcom_pull(key='raw_data', task_ids='extract')

    # Simple transformation: extract titles and add word count
    transformed = []
    for post in raw_data:
        transformed.append({
            'id': post['id'],
            'title': post['title'],
            'word_count': len(post['body'].split()),
            'processed_at': datetime.now().isoformat()
        })

    ti.xcom_push(key='transformed_data', value=transformed)
    print(f"Transformed {len(transformed)} records")
    return len(transformed)


def load_data(**context):
    """Load data (simulated - prints to log)"""
    ti = context['ti']
    data = ti.xcom_pull(key='transformed_data', task_ids='transform')

    # In real scenario, you'd load to database/file
    print("Loading data to destination...")
    for record in data:
        print(f"  - Post {record['id']}: {record['title'][:30]}... ({record['word_count']} words)")

    print(f"Successfully loaded {len(data)} records!")
    return "Success"


with DAG(
    dag_id='api_data_pipeline',
    default_args=default_args,
    description='ETL pipeline fetching data from API',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['learning', 'etl', 'api'],
) as dag:

    extract = PythonOperator(
        task_id='extract',
        python_callable=extract_data,
    )

    transform = PythonOperator(
        task_id='transform',
        python_callable=transform_data,
    )

    load = PythonOperator(
        task_id='load',
        python_callable=load_data,
    )

    extract >> transform >> load
