"""
Apache Airflow Practice - Week 2
=================================

Learn Airflow from scratch with hands-on DAG examples.
Progress from basic to production-ready workflows.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.sensors.filesystem import FileSensor


# ============================================================================
# DAY 8-9: AIRFLOW BASICS
# ============================================================================

# Exercise 1: Your First DAG
"""
Task: Create a simple DAG that prints "Hello Airflow!"

Concepts:
- DAG definition
- Default arguments
- Task creation
- Dependencies

Steps:
1. Save this file in ~/airflow/dags/
2. Start Airflow: airflow standalone
3. Open UI: http://localhost:8080
4. Enable the DAG
5. Trigger manually
"""

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# TODO: Create DAG with id 'hello_airflow'
# dag = DAG(
#     'hello_airflow',
#     default_args=default_args,
#     description='My first DAG',
#     schedule_interval=timedelta(days=1),
#     catchup=False,
# )

# TODO: Create task that prints "Hello Airflow!"
# def print_hello():
#     print("Hello Airflow!")
#     return "Success!"

# TODO: Create PythonOperator
# hello_task = PythonOperator(
#     task_id='print_hello',
#     python_callable=print_hello,
#     dag=dag,
# )


# Exercise 2: Task Dependencies
"""
Task: Create a DAG with multiple tasks and dependencies

Workflow:
start -> [task_a, task_b] -> task_c -> end

Concepts:
- Multiple tasks
- Parallel execution
- Task dependencies (>>, <<, set_upstream, set_downstream)
"""

# TODO: Create DAG 'task_dependencies'

# TODO: Create 5 tasks (start, task_a, task_b, task_c, end)

# TODO: Set dependencies
# start >> [task_a, task_b] >> task_c >> end


# Exercise 3: XComs (Cross-Communication)
"""
Task: Pass data between tasks using XComs

Workflow:
extract_data -> transform_data -> load_data

Concepts:
- XCom push
- XCom pull
- Task context
"""

# TODO: Create task that extracts data and pushes to XCom
def extract_data(**context):
    data = {"users": 100, "revenue": 50000}
    # TODO: Push to XCom
    # context['task_instance'].xcom_push(key='extracted_data', value=data)
    pass

# TODO: Create task that pulls from XCom and transforms
def transform_data(**context):
    # TODO: Pull from XCom
    # data = context['task_instance'].xcom_pull(task_ids='extract', key='extracted_data')
    # transformed = {"users": data["users"] * 2, "revenue": data["revenue"] * 1.5}
    # context['task_instance'].xcom_push(key='transformed_data', value=transformed)
    pass

# TODO: Create task that loads transformed data
def load_data(**context):
    # TODO: Pull transformed data and "load" it
    pass


# ============================================================================
# DAY 10-11: ADVANCED CONCEPTS
# ============================================================================

# Exercise 4: Dynamic Task Generation
"""
Task: Generate tasks dynamically based on a list

Scenario: Process data for multiple regions

Concepts:
- Dynamic task creation
- Loop-based DAG generation
"""

# TODO: Create DAG that generates tasks for each region
regions = ['north', 'south', 'east', 'west']

# TODO: For each region, create a task that processes data
# for region in regions:
#     process_task = PythonOperator(
#         task_id=f'process_{region}',
#         python_callable=process_region,
#         op_kwargs={'region': region},
#         dag=dag,
#     )


# Exercise 5: Branching
"""
Task: Implement conditional workflow

Workflow:
check_data -> [process_large_dataset, process_small_dataset]

Concepts:
- BranchPythonOperator
- Conditional execution
"""

from airflow.operators.python import BranchPythonOperator

# TODO: Create function that decides which branch to take
def decide_branch(**context):
    # TODO: Check some condition and return task_id
    # if data_size > 1000:
    #     return 'process_large_dataset'
    # else:
    #     return 'process_small_dataset'
    pass

# TODO: Create BranchPythonOperator
# branch_task = BranchPythonOperator(
#     task_id='branch',
#     python_callable=decide_branch,
#     dag=dag,
# )


# Exercise 6: Sensors
"""
Task: Wait for a file to appear before processing

Concepts:
- FileSensor
- Poke interval
- Timeout
"""

# TODO: Create FileSensor that waits for file
# wait_for_file = FileSensor(
#     task_id='wait_for_file',
#     filepath='/tmp/data.csv',
#     poke_interval=10,  # Check every 10 seconds
#     timeout=300,  # Timeout after 5 minutes
#     dag=dag,
# )


# ============================================================================
# DAY 12-13: DATA PIPELINE PATTERNS
# ============================================================================

# Exercise 7: ETL Pipeline
"""
Task: Build complete ETL pipeline

Workflow:
1. Extract data from API
2. Validate data quality
3. Transform data
4. Load to database
5. Send success notification

Concepts:
- API calls
- Data validation
- Error handling
- Notifications
"""

import requests
import pandas as pd

def extract_from_api(**context):
    """Extract data from API"""
    # TODO: Make API call
    # response = requests.get('https://api.example.com/data')
    # data = response.json()
    # context['task_instance'].xcom_push(key='raw_data', value=data)
    pass

def validate_data(**context):
    """Validate data quality"""
    # TODO: Pull data from XCom
    # TODO: Check for nulls, duplicates, data types
    # TODO: Raise exception if validation fails
    pass

def transform_data(**context):
    """Transform data"""
    # TODO: Pull data
    # TODO: Apply transformations
    # TODO: Push transformed data
    pass

def load_to_db(**context):
    """Load data to database"""
    # TODO: Pull transformed data
    # TODO: Connect to database
    # TODO: Insert data
    pass

def send_notification(**context):
    """Send success notification"""
    # TODO: Send email or Slack message
    print("Pipeline completed successfully!")


# Exercise 8: Spark Job Orchestration
"""
Task: Orchestrate Spark job with Airflow

Workflow:
1. Check if input data exists
2. Submit Spark job
3. Validate output
4. Archive input data

Concepts:
- SparkSubmitOperator
- File sensors
- Bash operators
"""

from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

# TODO: Create DAG for Spark orchestration

# TODO: Check if input exists
# check_input = FileSensor(...)

# TODO: Submit Spark job
# spark_job = SparkSubmitOperator(
#     task_id='run_spark_job',
#     application='/path/to/spark_job.py',
#     conn_id='spark_default',
#     dag=dag,
# )

# TODO: Validate output
# TODO: Archive input


# Exercise 9: Backfilling Strategy
"""
Task: Design DAG that supports backfilling

Concepts:
- Execution date
- Idempotency
- Incremental processing
"""

def process_daily_data(**context):
    """Process data for specific execution date"""
    execution_date = context['execution_date']
    
    # TODO: Use execution_date to process specific day's data
    # TODO: Make operation idempotent (can run multiple times safely)
    
    print(f"Processing data for {execution_date}")


# ============================================================================
# DAY 14: HANDS-ON PROJECT
# ============================================================================

"""
PROJECT: End-to-End Data Pipeline

Requirements:
1. Extract data from multiple sources:
   - REST API
   - CSV file
   - PostgreSQL database

2. Transform data:
   - Clean and validate
   - Join datasets
   - Aggregate metrics
   - Run PySpark job for heavy transformations

3. Load data:
   - Write to data warehouse
   - Generate summary report
   - Update dashboard

4. Monitoring:
   - Data quality checks
   - SLA monitoring
   - Email alerts on failure
   - Slack notification on success

5. Schedule:
   - Run daily at 2 AM
   - Support backfilling
   - Handle failures gracefully

DAG Structure:
start
  |
  +-> extract_api
  +-> extract_csv
  +-> extract_db
  |
  +-> validate_data
  |
  +-> transform_spark_job
  |
  +-> load_warehouse
  +-> generate_report
  |
  +-> send_notification
  |
end
"""

# TODO: Implement complete project
# Hint: Break it down into smaller tasks
# Hint: Use TaskGroups to organize related tasks
# Hint: Implement proper error handling


# ============================================================================
# SOLUTIONS
# ============================================================================

def solution_exercise_1():
    """Solution for Exercise 1: Hello Airflow"""
    
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
        'retries': 1,
        'retry_delay': timedelta(minutes=5),
    }
    
    dag = DAG(
        'hello_airflow',
        default_args=default_args,
        description='My first DAG',
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def print_hello():
        print("Hello Airflow!")
        return "Success!"
    
    hello_task = PythonOperator(
        task_id='print_hello',
        python_callable=print_hello,
        dag=dag,
    )


def solution_exercise_2():
    """Solution for Exercise 2: Task Dependencies"""
    
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
    }
    
    dag = DAG(
        'task_dependencies',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def dummy_task(task_name):
        print(f"Executing {task_name}")
    
    start = PythonOperator(
        task_id='start',
        python_callable=dummy_task,
        op_kwargs={'task_name': 'start'},
        dag=dag,
    )
    
    task_a = PythonOperator(
        task_id='task_a',
        python_callable=dummy_task,
        op_kwargs={'task_name': 'task_a'},
        dag=dag,
    )
    
    task_b = PythonOperator(
        task_id='task_b',
        python_callable=dummy_task,
        op_kwargs={'task_name': 'task_b'},
        dag=dag,
    )
    
    task_c = PythonOperator(
        task_id='task_c',
        python_callable=dummy_task,
        op_kwargs={'task_name': 'task_c'},
        dag=dag,
    )
    
    end = PythonOperator(
        task_id='end',
        python_callable=dummy_task,
        op_kwargs={'task_name': 'end'},
        dag=dag,
    )
    
    # Set dependencies
    start >> [task_a, task_b] >> task_c >> end


def solution_exercise_3():
    """Solution for Exercise 3: XComs"""
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
    }
    
    dag = DAG(
        'xcom_example',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def extract_data(**context):
        """Extract data and push to XCom"""
        data = {"users": 100, "revenue": 50000}
        context['task_instance'].xcom_push(key='extracted_data', value=data)
        print(f"Extracted: {data}")
    
    def transform_data(**context):
        """Pull from XCom and transform"""
        data = context['task_instance'].xcom_pull(task_ids='extract', key='extracted_data')
        transformed = {
            "users": data["users"] * 2,
            "revenue": data["revenue"] * 1.5
        }
        context['task_instance'].xcom_push(key='transformed_data', value=transformed)
        print(f"Transformed: {transformed}")
    
    def load_data(**context):
        """Pull transformed data and load"""
        data = context['task_instance'].xcom_pull(task_ids='transform', key='transformed_data')
        print(f"Loading to database: {data}")
        # In production: write to database here
    
    extract = PythonOperator(
        task_id='extract',
        python_callable=extract_data,
        dag=dag,
    )
    
    transform = PythonOperator(
        task_id='transform',
        python_callable=transform_data,
        dag=dag,
    )
    
    load = PythonOperator(
        task_id='load',
        python_callable=load_data,
        dag=dag,
    )
    
    extract >> transform >> load


def solution_exercise_4():
    """Solution for Exercise 4: Dynamic Task Generation"""
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
    }
    
    dag = DAG(
        'dynamic_tasks',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def process_region(region, **context):
        """Process data for specific region"""
        print(f"Processing data for region: {region}")
        # In production: actual data processing logic here
    
    regions = ['north', 'south', 'east', 'west']
    
    # Dynamically create tasks
    tasks = []
    for region in regions:
        task = PythonOperator(
            task_id=f'process_{region}',
            python_callable=process_region,
            op_kwargs={'region': region},
            dag=dag,
        )
        tasks.append(task)
    
    # Optionally set dependencies between dynamic tasks
    # tasks[0] >> tasks[1] >> tasks[2] >> tasks[3]  # Sequential
    # Or run in parallel (no dependencies needed)


def solution_exercise_5():
    """Solution for Exercise 5: Branching"""
    from airflow import DAG
    from airflow.operators.python import PythonOperator, BranchPythonOperator
    from datetime import datetime, timedelta
    import random
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
    }
    
    dag = DAG(
        'branching_example',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def decide_branch(**context):
        """Decide which branch to take based on data size"""
        # Simulate checking data size
        data_size = random.randint(1, 2000)
        print(f"Data size: {data_size}")
        
        if data_size > 1000:
            return 'process_large_dataset'
        else:
            return 'process_small_dataset'
    
    def process_large(**context):
        print("Processing large dataset with distributed computing")
    
    def process_small(**context):
        print("Processing small dataset with single node")
    
    branch_task = BranchPythonOperator(
        task_id='branch',
        python_callable=decide_branch,
        dag=dag,
    )
    
    large_task = PythonOperator(
        task_id='process_large_dataset',
        python_callable=process_large,
        dag=dag,
    )
    
    small_task = PythonOperator(
        task_id='process_small_dataset',
        python_callable=process_small,
        dag=dag,
    )
    
    branch_task >> [large_task, small_task]


def solution_exercise_6():
    """Solution for Exercise 6: Sensors"""
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from airflow.sensors.filesystem import FileSensor
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
    }
    
    dag = DAG(
        'sensor_example',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def process_file(**context):
        """Process the file once it appears"""
        print("File found! Processing...")
        # In production: read and process the file
    
    # Wait for file to appear
    wait_for_file = FileSensor(
        task_id='wait_for_file',
        filepath='/tmp/data.csv',
        poke_interval=10,  # Check every 10 seconds
        timeout=300,  # Timeout after 5 minutes
        mode='poke',  # 'poke' or 'reschedule'
        dag=dag,
    )
    
    process = PythonOperator(
        task_id='process_file',
        python_callable=process_file,
        dag=dag,
    )
    
    wait_for_file >> process


def solution_exercise_7():
    """Solution for Exercise 7: ETL Pipeline"""
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    import requests
    import pandas as pd
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
        'retries': 2,
        'retry_delay': timedelta(minutes=5),
    }
    
    dag = DAG(
        'etl_pipeline',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    def extract_from_api(**context):
        """Extract data from API"""
        # Simulated API call
        # response = requests.get('https://api.example.com/data')
        # data = response.json()
        data = [
            {"id": 1, "name": "Product A", "price": 100},
            {"id": 2, "name": "Product B", "price": 200},
        ]
        context['task_instance'].xcom_push(key='raw_data', value=data)
        print(f"Extracted {len(data)} records")
    
    def validate_data(**context):
        """Validate data quality"""
        data = context['task_instance'].xcom_pull(task_ids='extract', key='raw_data')
        
        # Check for nulls
        for record in data:
            if not all(record.values()):
                raise ValueError("Found null values in data")
        
        # Check for duplicates
        ids = [r['id'] for r in data]
        if len(ids) != len(set(ids)):
            raise ValueError("Found duplicate IDs")
        
        print("Data validation passed")
    
    def transform_data(**context):
        """Transform data"""
        data = context['task_instance'].xcom_pull(task_ids='extract', key='raw_data')
        
        # Apply transformations
        transformed = []
        for record in data:
            transformed.append({
                "id": record["id"],
                "name": record["name"].upper(),
                "price": record["price"] * 1.1,  # Add 10% markup
                "processed_at": datetime.now().isoformat()
            })
        
        context['task_instance'].xcom_push(key='transformed_data', value=transformed)
        print(f"Transformed {len(transformed)} records")
    
    def load_to_db(**context):
        """Load data to database"""
        data = context['task_instance'].xcom_pull(task_ids='transform', key='transformed_data')
        
        # Simulated database insert
        # conn = psycopg2.connect(...)
        # cursor = conn.cursor()
        # for record in data:
        #     cursor.execute("INSERT INTO products VALUES (%s, %s, %s)", ...)
        # conn.commit()
        
        print(f"Loaded {len(data)} records to database")
    
    def send_notification(**context):
        """Send success notification"""
        print("Pipeline completed successfully!")
        # In production: send email or Slack notification
    
    extract = PythonOperator(task_id='extract', python_callable=extract_from_api, dag=dag)
    validate = PythonOperator(task_id='validate', python_callable=validate_data, dag=dag)
    transform = PythonOperator(task_id='transform', python_callable=transform_data, dag=dag)
    load = PythonOperator(task_id='load', python_callable=load_to_db, dag=dag)
    notify = PythonOperator(task_id='notify', python_callable=send_notification, dag=dag)
    
    extract >> validate >> transform >> load >> notify


def solution_exercise_8():
    """Solution for Exercise 8: Spark Job Orchestration"""
    from airflow import DAG
    from airflow.operators.bash import BashOperator
    from airflow.sensors.filesystem import FileSensor
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
    }
    
    dag = DAG(
        'spark_orchestration',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=False,
    )
    
    # Check if input exists
    check_input = FileSensor(
        task_id='check_input',
        filepath='/tmp/input/data.csv',
        poke_interval=30,
        timeout=600,
        dag=dag,
    )
    
    # Submit Spark job
    # Note: In production, use SparkSubmitOperator
    # from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
    spark_job = BashOperator(
        task_id='run_spark_job',
        bash_command='spark-submit --master local[*] /path/to/spark_job.py',
        dag=dag,
    )
    
    def validate_output(**context):
        """Validate Spark job output"""
        import os
        output_path = '/tmp/output/result.parquet'
        if not os.path.exists(output_path):
            raise FileNotFoundError(f"Output not found: {output_path}")
        print("Output validation passed")
    
    validate = PythonOperator(
        task_id='validate_output',
        python_callable=validate_output,
        dag=dag,
    )
    
    # Archive input
    archive = BashOperator(
        task_id='archive_input',
        bash_command='mv /tmp/input/data.csv /tmp/archive/data_{{ ds }}.csv',
        dag=dag,
    )
    
    check_input >> spark_job >> validate >> archive


def solution_exercise_9():
    """Solution for Exercise 9: Backfilling Strategy"""
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    
    default_args = {
        'owner': 'data_engineer',
        'start_date': datetime(2024, 1, 1),
        'retries': 1,
    }
    
    dag = DAG(
        'backfill_example',
        default_args=default_args,
        schedule_interval=timedelta(days=1),
        catchup=True,  # Enable backfilling
        max_active_runs=1,  # Process one day at a time
    )
    
    def process_daily_data(**context):
        """Process data for specific execution date (idempotent)"""
        execution_date = context['execution_date']
        ds = context['ds']  # Date string in YYYY-MM-DD format
        
        print(f"Processing data for {execution_date}")
        
        # Idempotent logic: delete existing data for this date before inserting
        # DELETE FROM table WHERE date = '{ds}'
        # INSERT INTO table SELECT * FROM source WHERE date = '{ds}'
        
        # Or use MERGE/UPSERT for idempotency
        # MERGE INTO target USING source ON target.date = source.date
        # WHEN MATCHED THEN UPDATE ...
        # WHEN NOT MATCHED THEN INSERT ...
        
        print(f"Completed processing for {ds}")
    
    process = PythonOperator(
        task_id='process_daily',
        python_callable=process_daily_data,
        dag=dag,
    )
    
    # To backfill: airflow dags backfill -s 2024-01-01 -e 2024-01-31 backfill_example



# ============================================================================
# SETUP INSTRUCTIONS
# ============================================================================

"""
AIRFLOW SETUP (Local Development)

1. Install Airflow:
   pip install apache-airflow

2. Initialize database:
   airflow db init

3. Create user:
   airflow users create \
       --username admin \
       --firstname Admin \
       --lastname User \
       --role Admin \
       --email admin@example.com

4. Start Airflow:
   # Terminal 1: Start scheduler
   airflow scheduler
   
   # Terminal 2: Start webserver
   airflow webserver --port 8080

5. Access UI:
   http://localhost:8080

6. Place DAGs:
   Copy DAG files to ~/airflow/dags/

DOCKER SETUP (Recommended):

1. Download docker-compose.yaml:
   curl -LfO 'https://airflow.apache.org/docs/apache-airflow/stable/docker-compose.yaml'

2. Initialize:
   docker-compose up airflow-init

3. Start services:
   docker-compose up

4. Access UI:
   http://localhost:8080
   Username: airflow
   Password: airflow

TIPS:

1. Always test DAGs locally before deploying
2. Use catchup=False for new DAGs
3. Set appropriate retry and timeout values
4. Monitor task logs in UI
5. Use Variables and Connections for configuration
6. Implement idempotent tasks
7. Use TaskGroups for organization
8. Document your DAGs with docstrings

COMMON ISSUES:

1. DAG not appearing in UI:
   - Check syntax errors
   - Verify file is in dags folder
   - Check scheduler logs

2. Task failing:
   - Check task logs in UI
   - Verify dependencies installed
   - Check file paths and permissions

3. Slow performance:
   - Increase parallelism
   - Optimize task logic
   - Use appropriate executor

NEXT STEPS:

1. Complete all exercises
2. Build the final project
3. Read Airflow best practices
4. Explore Airflow providers (AWS, GCP, etc.)
5. Move to Week 3 (Performance Testing)
"""


if __name__ == "__main__":
    print("Airflow Practice Exercises")
    print("=" * 50)
    print("\n1. Set up Airflow (see SETUP INSTRUCTIONS)")
    print("2. Start with Exercise 1")
    print("3. Work through each exercise")
    print("4. Build the final project")
    print("\nGood luck! 🚀")
