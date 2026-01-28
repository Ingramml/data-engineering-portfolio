# Local Airflow Environment Setup Guide

This guide will help you set up Apache Airflow on your local machine for learning and development.

---

## Option 1: Docker Setup (Recommended)

Docker is the easiest way to get Airflow running locally with all dependencies.

### Prerequisites
- Docker Desktop installed ([Download here](https://www.docker.com/products/docker-desktop/))
- At least 4GB RAM allocated to Docker

### Step-by-Step Setup

```bash
# 1. Create project directory
mkdir ~/airflow-learning
cd ~/airflow-learning

# 2. Download the official docker-compose file
curl -LfO 'https://airflow.apache.org/docs/apache-airflow/2.8.1/docker-compose.yaml'

# 3. Create required directories
mkdir -p ./dags ./logs ./plugins ./config

# 4. Create .env file with Airflow UID
echo -e "AIRFLOW_UID=$(id -u)" > .env

# 5. Initialize the database
docker compose up airflow-init

# 6. Start all services
docker compose up -d

# 7. Check status
docker compose ps
```

### Access Airflow
- **URL:** http://localhost:8080
- **Username:** airflow
- **Password:** airflow

### Useful Docker Commands

```bash
# Stop Airflow
docker compose down

# View logs
docker compose logs -f

# Restart services
docker compose restart

# Remove everything (including volumes)
docker compose down -v
```

---

## Option 2: pip Installation (Lightweight)

Good for quick testing but requires more manual configuration.

### Prerequisites
- Python 3.8+ installed
- pip package manager

### Step-by-Step Setup

```bash
# 1. Create virtual environment
python -m venv airflow-venv
source airflow-venv/bin/activate  # On Windows: airflow-venv\Scripts\activate

# 2. Set Airflow home directory
export AIRFLOW_HOME=~/airflow

# 3. Install Airflow with constraints
AIRFLOW_VERSION=2.8.1
PYTHON_VERSION="$(python --version | cut -d " " -f 2 | cut -d "." -f 1-2)"
CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"

pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"

# 4. Initialize the database
airflow db init

# 5. Create admin user
airflow users create \
    --username admin \
    --firstname Admin \
    --lastname User \
    --role Admin \
    --email admin@example.com \
    --password admin

# 6. Start the webserver (in one terminal)
airflow webserver --port 8080

# 7. Start the scheduler (in another terminal)
airflow scheduler
```

### Access Airflow
- **URL:** http://localhost:8080
- **Username:** admin
- **Password:** admin

---

## Option 3: Astro CLI (Best Developer Experience)

Astronomer's CLI provides the smoothest local Airflow experience.

### Prerequisites
- Docker Desktop installed
- Homebrew (for macOS)

### Step-by-Step Setup

```bash
# 1. Install Astro CLI
brew install astro

# 2. Create new project
mkdir ~/airflow-astro && cd ~/airflow-astro
astro dev init

# 3. Start Airflow
astro dev start

# 4. Check status
astro dev ps
```

### Access Airflow
- **URL:** http://localhost:8080
- **Username:** admin
- **Password:** admin

### Useful Astro Commands

```bash
# Stop Airflow
astro dev stop

# Restart
astro dev restart

# View logs
astro dev logs

# Run a DAG test
astro dev run dags test <dag_id>
```

---

## Your First DAG

Create this file in your `dags/` folder:

### `dags/hello_world.py`

```python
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
```

---

## Second DAG: API Data Pipeline

### `dags/api_pipeline.py`

```python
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
```

---

## Troubleshooting

### Common Issues

**1. Port 8080 already in use**
```bash
# Find process using port
lsof -i :8080
# Kill it or change Airflow port
```

**2. Docker memory issues**
- Increase Docker Desktop memory to 4GB+
- Settings → Resources → Memory

**3. DAG not appearing in UI**
- Check for Python syntax errors
- Look at scheduler logs
- Ensure file is in `dags/` folder
- File must have `.py` extension

**4. Tasks stuck in "queued" state**
- Ensure scheduler is running
- Check executor configuration

### Useful Debug Commands

```bash
# Test DAG syntax
python dags/your_dag.py

# List all DAGs
airflow dags list

# Test a specific task
airflow tasks test <dag_id> <task_id> <date>

# Check logs
docker compose logs scheduler
docker compose logs webserver
```

---

## Next Steps

1. ✅ Run the hello_world DAG
2. ✅ Run the api_pipeline DAG
3. ⬜ Modify api_pipeline to save to a CSV file
4. ⬜ Add error handling and retries
5. ⬜ Create your own DAG with a different API

---

## Resources

- [Official Airflow Docs](https://airflow.apache.org/docs/)
- [Airflow GitHub](https://github.com/apache/airflow)
- [Astronomer Guides](https://docs.astronomer.io/learn)
- [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
