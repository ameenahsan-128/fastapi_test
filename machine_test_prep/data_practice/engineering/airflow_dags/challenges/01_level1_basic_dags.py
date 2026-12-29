"""
Airflow DAG Challenges

Complete these Airflow DAG exercises.

SETUP:
pip install apache-airflow
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# Challenge 01: Basic DAG
def create_basic_dag():
    """
    TODO: Create a basic DAG
    - dag_id: 'my_first_dag'
    - start_date: yesterday
    - schedule_interval: daily
    Return: DAG object
    """
    pass


# Challenge 02: Python Operator
def hello_world():
    """
    TODO: Print "Hello from Airflow!"
    """
    pass


def create_python_task(dag):
    """
    TODO: Create PythonOperator task
    - task_id: 'hello_task'
    - python_callable: hello_world
    Return: PythonOperator
    """
    pass


# Challenge 03: Task Dependencies
def create_dag_with_dependencies():
    """
    TODO: Create DAG with 3 tasks in sequence
    task1 >> task2 >> task3
    Return: DAG object
    """
    pass


# Challenge 04: Branching
def decide_branch(**context):
    """
    TODO: Return 'task_a' or 'task_b' based on condition
    """
    pass


# Challenge 05: XCom
def push_value(**context):
    """
    TODO: Push value to XCom
    Use: context['ti'].xcom_push(key='my_key', value='my_value')
    """
    pass


def pull_value(**context):
    """
    TODO: Pull value from XCom
    Use: context['ti'].xcom_pull(key='my_key', task_ids='push_task')
    """
    pass


if __name__ == "__main__":
    # Test your DAGs
    # dag = create_basic_dag()
    # print(dag.dag_id)
    pass
