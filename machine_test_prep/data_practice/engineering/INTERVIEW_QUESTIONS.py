"""
Data Engineering Interview Questions Bank
==========================================

Comprehensive collection of interview questions for data engineering roles.
Organized by topic with detailed answers and examples.
"""

# ============================================================================
# SPARK STREAMING QUESTIONS
# ============================================================================

spark_streaming_questions = {
    "Q1": {
        "question": "Explain the difference between DStreams and Structured Streaming in Spark.",
        "answer": """
DStreams (Discretized Streams):
- Legacy streaming API (Spark 1.x)
- Based on RDDs
- Micro-batch processing model
- Lower-level API, more control but more complex
- Limited fault tolerance guarantees

Structured Streaming:
- Modern streaming API (Spark 2.0+)
- Based on DataFrames/Datasets
- Treats stream as unbounded table
- Higher-level API, easier to use
- Exactly-once semantics
- Better integration with batch processing
- Supports event-time processing and watermarking

Example:
# DStreams
from pyspark.streaming import StreamingContext
ssc = StreamingContext(sc, 1)
lines = ssc.socketTextStream("localhost", 9999)
words = lines.flatMap(lambda line: line.split())

# Structured Streaming
from pyspark.sql import SparkSession
spark = SparkSession.builder.getOrCreate()
lines = spark.readStream.format("socket").option("host", "localhost").option("port", 9999).load()
words = lines.selectExpr("explode(split(value, ' ')) as word")
        """,
        "follow_up": "When would you choose DStreams over Structured Streaming?"
    },
    
    "Q2": {
        "question": "How do you handle late-arriving data in Spark Streaming?",
        "answer": """
Use Watermarking in Structured Streaming:

1. Define watermark threshold (how late data can arrive)
2. Spark maintains state for watermark duration
3. Data arriving after watermark is dropped

Example:
from pyspark.sql.functions import window

df = spark.readStream \\
    .format("kafka") \\
    .option("subscribe", "events") \\
    .load()

# Parse timestamp and set watermark
parsed = df.selectExpr("CAST(value AS STRING) as json") \\
    .selectExpr("get_json_object(json, '$.timestamp') as event_time",
                "get_json_object(json, '$.user_id') as user_id")

# Watermark: allow data up to 10 minutes late
windowed = parsed \\
    .withWatermark("event_time", "10 minutes") \\
    .groupBy(
        window("event_time", "5 minutes"),
        "user_id"
    ) \\
    .count()

Trade-offs:
- Larger watermark = more state, more memory, but fewer dropped events
- Smaller watermark = less state, but more dropped late events
        """,
        "follow_up": "How would you determine the appropriate watermark threshold?"
    },
    
    "Q3": {
        "question": "Explain exactly-once semantics in Spark-Kafka integration.",
        "answer": """
Exactly-once processing ensures each record is processed exactly once, even with failures.

Components:
1. Idempotent Kafka Producer (Spark 2.4+)
2. Transactional writes
3. Offset management in checkpoints

Configuration:
spark.readStream \\
    .format("kafka") \\
    .option("kafka.bootstrap.servers", "localhost:9092") \\
    .option("subscribe", "topic") \\
    .option("startingOffsets", "earliest") \\
    .load()

query = df.writeStream \\
    .format("kafka") \\
    .option("kafka.bootstrap.servers", "localhost:9092") \\
    .option("topic", "output") \\
    .option("checkpointLocation", "/path/to/checkpoint") \\
    .outputMode("append") \\
    .start()

How it works:
1. Spark reads batch of records with offsets
2. Processes data
3. Writes results transactionally
4. Commits offsets to checkpoint
5. On failure, restarts from last checkpoint

Requirements:
- Checkpoint location must be reliable (HDFS, S3)
- Kafka version 0.11+ for transactions
- Idempotent sinks (database with upsert, Kafka with transactions)
        """,
        "follow_up": "What happens if the checkpoint location is lost?"
    },
    
    "Q4": {
        "question": "How do you optimize Spark Streaming jobs for low latency?",
        "answer": """
1. Reduce Batch Interval:
   - Smaller batches = lower latency
   - But increases overhead
   - Balance: 500ms - 2 seconds

2. Optimize Partitioning:
   - Match Kafka partitions to Spark partitions
   - Avoid repartitioning in streaming pipeline
   
3. Use Structured Streaming:
   - Better optimizations than DStreams
   - Catalyst optimizer

4. Tune Executor Configuration:
   --executor-cores 4 \\
   --executor-memory 8g \\
   --num-executors 10

5. Enable Backpressure:
   spark.streaming.backpressure.enabled=true
   spark.streaming.kafka.maxRatePerPartition=1000

6. Optimize Stateful Operations:
   - Use mapWithState instead of updateStateByKey
   - Set appropriate timeout for state

7. Minimize Shuffles:
   - Avoid groupBy, join when possible
   - Use broadcast for small lookups

8. Tune Kafka Consumer:
   - Increase fetch.min.bytes
   - Tune max.partition.fetch.bytes

Example:
spark = SparkSession.builder \\
    .config("spark.sql.shuffle.partitions", "100") \\
    .config("spark.streaming.backpressure.enabled", "true") \\
    .config("spark.streaming.kafka.maxRatePerPartition", "1000") \\
    .getOrCreate()
        """,
        "follow_up": "How do you monitor streaming job performance?"
    },
}


# ============================================================================
# KAFKA QUESTIONS
# ============================================================================

kafka_questions = {
    "Q1": {
        "question": "Explain Kafka's architecture and key components.",
        "answer": """
Components:

1. Broker:
   - Kafka server that stores and serves data
   - Multiple brokers form a cluster
   - Each broker handles read/write requests

2. Topic:
   - Logical channel for messages
   - Divided into partitions
   - Retention policy (time or size-based)

3. Partition:
   - Ordered, immutable sequence of messages
   - Each message has an offset
   - Enables parallelism and scalability
   - Replicated across brokers for fault tolerance

4. Producer:
   - Publishes messages to topics
   - Chooses partition (round-robin, key-based, custom)
   - Can batch messages for efficiency

5. Consumer:
   - Subscribes to topics
   - Reads messages from partitions
   - Tracks offset (position in partition)

6. Consumer Group:
   - Multiple consumers working together
   - Each partition assigned to one consumer in group
   - Enables parallel processing

7. ZooKeeper (being phased out):
   - Manages cluster metadata
   - Leader election
   - Configuration management

Architecture:
Producer -> Broker (Topic/Partitions) -> Consumer
            |
            v
        Replication (Fault Tolerance)
        """,
        "follow_up": "How does Kafka achieve high throughput?"
    },
    
    "Q2": {
        "question": "How do you ensure exactly-once delivery in Kafka?",
        "answer": """
Kafka supports three delivery semantics:

1. At-most-once (may lose messages):
   - Producer doesn't retry on failure
   - Fast but unreliable

2. At-least-once (may duplicate):
   - Producer retries on failure
   - Default behavior
   - Reliable but may duplicate

3. Exactly-once (no loss, no duplicates):
   - Requires idempotent producer + transactions
   - Available since Kafka 0.11

Configuration for Exactly-Once:

Producer:
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    enable_idempotence=True,  # Exactly-once
    acks='all',  # Wait for all replicas
    retries=3,
    max_in_flight_requests_per_connection=5,
    transactional_id='my-transactional-id'  # For transactions
)

# Start transaction
producer.begin_transaction()
try:
    producer.send('topic1', b'message1')
    producer.send('topic2', b'message2')
    producer.commit_transaction()
except Exception:
    producer.abort_transaction()

Consumer:
consumer = KafkaConsumer(
    'topic',
    bootstrap_servers=['localhost:9092'],
    isolation_level='read_committed'  # Only read committed messages
)

How it works:
1. Producer assigns sequence number to each message
2. Broker deduplicates based on sequence number
3. Transactions ensure atomic writes across partitions
4. Consumer only sees committed messages
        """,
        "follow_up": "What's the performance impact of exactly-once semantics?"
    },
    
    "Q3": {
        "question": "How do you handle schema evolution in Kafka?",
        "answer": """
Use Schema Registry (Confluent):

1. Store schemas in centralized registry
2. Producers register schemas before sending
3. Consumers fetch schemas to deserialize
4. Supports Avro, Protobuf, JSON Schema

Example with Avro:

# Define schema
user_schema = {
    "type": "record",
    "name": "User",
    "fields": [
        {"name": "id", "type": "int"},
        {"name": "name", "type": "string"},
        {"name": "email", "type": "string"}
    ]
}

# Producer
from confluent_kafka import avro
from confluent_kafka.avro import AvroProducer

producer = AvroProducer({
    'bootstrap.servers': 'localhost:9092',
    'schema.registry.url': 'http://localhost:8081'
}, default_value_schema=avro.loads(user_schema))

producer.produce(topic='users', value={
    "id": 1,
    "name": "John",
    "email": "john@example.com"
})

# Consumer
from confluent_kafka.avro import AvroConsumer

consumer = AvroConsumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'my-group',
    'schema.registry.url': 'http://localhost:8081'
})

Compatibility Modes:
1. BACKWARD: New schema can read old data
2. FORWARD: Old schema can read new data
3. FULL: Both backward and forward compatible
4. NONE: No compatibility checks

Evolution Example:
# V1
{"name": "string", "age": "int"}

# V2 (BACKWARD compatible - added optional field)
{"name": "string", "age": "int", "email": "string" = ""}

# V3 (FORWARD compatible - removed field)
{"name": "string"}
        """,
        "follow_up": "How do you migrate from one schema to another in production?"
    },
}


# ============================================================================
# AIRFLOW QUESTIONS
# ============================================================================

airflow_questions = {
    "Q1": {
        "question": "Explain Airflow's architecture and components.",
        "answer": """
Components:

1. Web Server:
   - Flask app serving UI
   - View DAGs, tasks, logs
   - Trigger runs manually
   - Port 8080 by default

2. Scheduler:
   - Heart of Airflow
   - Monitors DAGs and triggers tasks
   - Submits tasks to executor
   - Handles dependencies

3. Executor:
   - Runs tasks
   - Types:
     * SequentialExecutor: One task at a time (dev only)
     * LocalExecutor: Multiple tasks on same machine
     * CeleryExecutor: Distributed execution
     * KubernetesExecutor: Tasks as K8s pods

4. Metadata Database:
   - Stores DAG definitions, task states, logs
   - PostgreSQL or MySQL (not SQLite in production)

5. Worker:
   - Process that executes tasks
   - Managed by executor

6. DAG Directory:
   - Python files defining workflows
   - Scheduler scans for changes

Architecture Flow:
DAG Files -> Scheduler -> Executor -> Workers
                |
                v
          Metadata DB <- Web Server

Production Setup:
- Web Server: 2+ instances (load balanced)
- Scheduler: 2+ instances (HA)
- Workers: Auto-scaling based on load
- Database: Managed PostgreSQL (RDS)
- Executor: Celery or Kubernetes
        """,
        "follow_up": "How do you scale Airflow for high-volume workloads?"
    },
    
    "Q2": {
        "question": "What's the difference between execution_date and run_date in Airflow?",
        "answer": """
execution_date:
- Logical date of the DAG run
- Represents the data interval being processed
- NOT when the DAG actually runs
- Used for idempotency and backfilling

Example:
- DAG scheduled daily at 2 AM
- On Jan 2, 2024 at 2 AM, DAG runs
- execution_date = Jan 1, 2024 00:00:00
- Processes data for Jan 1

run_date (or start_date of run):
- Actual time when DAG started running
- Physical execution time

Why the difference?
- Allows processing yesterday's data today
- Enables backfilling
- Makes DAGs idempotent

Example DAG:
from airflow import DAG
from datetime import datetime, timedelta

dag = DAG(
    'daily_etl',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',  # Runs at midnight
    catchup=False
)

def process_data(**context):
    exec_date = context['execution_date']
    # Process data for exec_date
    print(f"Processing data for {exec_date}")
    # Query: WHERE date = exec_date

Backfilling:
airflow dags backfill daily_etl \\
    --start-date 2024-01-01 \\
    --end-date 2024-01-31

# Runs 31 DAG instances, each with different execution_date
        """,
        "follow_up": "How do you handle timezone issues in Airflow?"
    },
    
    "Q3": {
        "question": "How do you implement error handling and retries in Airflow?",
        "answer": """
Multiple levels of error handling:

1. Task-Level Retries:
from airflow.operators.python import PythonOperator

task = PythonOperator(
    task_id='my_task',
    python_callable=my_function,
    retries=3,  # Retry 3 times
    retry_delay=timedelta(minutes=5),  # Wait 5 min between retries
    retry_exponential_backoff=True,  # Exponential backoff
    max_retry_delay=timedelta(hours=1),  # Max delay
)

2. Task Failure Callbacks:
def on_failure(context):
    # Send alert
    send_slack_message(f"Task {context['task_instance']} failed")

task = PythonOperator(
    task_id='my_task',
    python_callable=my_function,
    on_failure_callback=on_failure,
    on_retry_callback=on_retry,
    on_success_callback=on_success,
)

3. DAG-Level Callbacks:
dag = DAG(
    'my_dag',
    default_args={
        'on_failure_callback': dag_failure_alert,
    },
    on_success_callback=dag_success_alert,
)

4. SLA Monitoring:
task = PythonOperator(
    task_id='my_task',
    python_callable=my_function,
    sla=timedelta(hours=2),  # Alert if takes > 2 hours
)

5. Custom Error Handling:
from airflow.exceptions import AirflowException

def my_function(**context):
    try:
        # Process data
        result = process_data()
        
        if not validate(result):
            raise AirflowException("Validation failed")
            
    except TemporaryError:
        # Retry
        raise
    except PermanentError:
        # Don't retry
        context['task_instance'].skip()

6. Email Alerts:
dag = DAG(
    'my_dag',
    default_args={
        'email': ['team@example.com'],
        'email_on_failure': True,
        'email_on_retry': False,
    },
)

Best Practices:
- Set appropriate retry counts (3-5 for transient errors)
- Use exponential backoff for external APIs
- Implement circuit breakers for dependencies
- Log detailed error information
- Send alerts to monitoring systems (PagerDuty, Slack)
        """,
        "follow_up": "How do you prevent cascading failures in Airflow?"
    },
}


# ============================================================================
# FASTAPI & PERFORMANCE QUESTIONS
# ============================================================================

fastapi_questions = {
    "Q1": {
        "question": "How do you optimize FastAPI for high throughput?",
        "answer": """
1. Use Async/Await:
from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.get("/items")
async def get_items():
    # Async database query
    items = await db.fetch_all("SELECT * FROM items")
    return items

2. Connection Pooling:
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    "postgresql+asyncpg://user:pass@localhost/db",
    pool_size=20,  # Number of connections
    max_overflow=40,  # Additional connections
    pool_pre_ping=True,  # Verify connections
)

3. Caching:
import redis.asyncio as redis
from functools import wraps

redis_client = redis.Redis(host='localhost', port=6379)

async def cached(key_prefix: str, ttl: int = 300):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            key = f"{key_prefix}:{args}:{kwargs}"
            
            # Check cache
            cached_value = await redis_client.get(key)
            if cached_value:
                return json.loads(cached_value)
            
            # Compute and cache
            result = await func(*args, **kwargs)
            await redis_client.setex(key, ttl, json.dumps(result))
            
            return result
        return wrapper
    return decorator

@app.get("/items")
@cached("items", ttl=300)
async def get_items():
    return await db.fetch_all("SELECT * FROM items")

4. Background Tasks:
from fastapi import BackgroundTasks

@app.post("/items")
async def create_item(item: Item, background_tasks: BackgroundTasks):
    # Fast response
    await db.insert(item)
    
    # Slow tasks in background
    background_tasks.add_task(send_email, item)
    background_tasks.add_task(update_analytics, item)
    
    return {"status": "created"}

5. Response Compression:
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)

6. Pagination:
@app.get("/items")
async def get_items(skip: int = 0, limit: int = 100):
    items = await db.fetch_all(
        "SELECT * FROM items LIMIT :limit OFFSET :skip",
        {"limit": limit, "skip": skip}
    )
    return items

7. Database Query Optimization:
# Bad: N+1 queries
for user in users:
    user.orders = await db.fetch_all(
        "SELECT * FROM orders WHERE user_id = :id",
        {"id": user.id}
    )

# Good: Single query with join
users_with_orders = await db.fetch_all(\"\"\"
    SELECT u.*, o.*
    FROM users u
    LEFT JOIN orders o ON u.id = o.user_id
\"\"\")

8. Uvicorn Configuration:
uvicorn main:app \\
    --workers 4 \\  # Number of worker processes
    --loop uvloop \\  # Faster event loop
    --http httptools  # Faster HTTP parser

Benchmarking:
# Before optimization: 100 req/s
# After optimization: 1000+ req/s
        """,
        "follow_up": "How do you identify performance bottlenecks in FastAPI?"
    },
    
    "Q2": {
        "question": "Explain the difference between load testing and stress testing.",
        "answer": """
Load Testing:
- Tests system under expected load
- Verifies performance meets requirements
- Identifies baseline metrics

Example:
- Expected: 1000 concurrent users
- Test: Gradually increase to 1000 users
- Measure: Response time, throughput, error rate
- Goal: Ensure p95 latency < 200ms

Stress Testing:
- Tests system beyond normal capacity
- Finds breaking point
- Identifies failure modes

Example:
- Normal: 1000 users
- Test: Increase to 5000+ users
- Measure: When does system fail?
- Goal: Understand limits and degradation

Other Test Types:

Spike Testing:
- Sudden increase in load
- Tests auto-scaling
- Example: 100 -> 10,000 users in 1 minute

Endurance Testing (Soak Testing):
- Sustained load over time
- Finds memory leaks, resource exhaustion
- Example: 1000 users for 24 hours

Scalability Testing:
- Tests horizontal/vertical scaling
- Example: Add more servers, measure improvement

Implementation with Locust:

# Load Test
class LoadTest(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def normal_usage(self):
        self.client.get("/api/items")

# Run: locust -f load_test.py --users 1000 --spawn-rate 10

# Stress Test
class StressTest(HttpUser):
    wait_time = between(0.1, 0.5)  # Faster
    
    @task
    def heavy_load(self):
        self.client.get("/api/items")

# Run: locust -f stress_test.py --users 10000 --spawn-rate 100

Metrics to Track:
1. Response Time (p50, p95, p99)
2. Throughput (requests/second)
3. Error Rate (%)
4. CPU Usage (%)
5. Memory Usage (%)
6. Database Connections
7. Cache Hit Rate

When to Use Each:
- Load Testing: Before deployment, regular monitoring
- Stress Testing: Capacity planning, disaster recovery
- Spike Testing: Marketing campaigns, viral events
- Endurance Testing: Production readiness
        """,
        "follow_up": "How do you simulate realistic user behavior in load tests?"
    },
}


# ============================================================================
# SYSTEM DESIGN QUESTIONS
# ============================================================================

system_design_questions = {
    "Q1": {
        "question": "Design a real-time analytics dashboard for e-commerce.",
        "answer": """
Requirements:
- Real-time metrics (active users, sales, revenue)
- Historical data (trends, comparisons)
- Low latency (< 1 second)
- High availability
- Scalable to millions of events/second

Architecture:

1. Data Ingestion:
   User Events -> Kafka (partitioned by user_id)
   
2. Stream Processing:
   Kafka -> Spark Streaming -> Aggregations
   
3. Storage:
   - Hot data (last 24h): Redis
   - Warm data (last 30d): Cassandra
   - Cold data (historical): S3 + Parquet
   
4. API Layer:
   FastAPI -> Redis (cache) -> Cassandra (fallback)
   
5. Frontend:
   React Dashboard -> WebSocket (real-time updates)

Data Flow:

Event Producer (Web/Mobile App)
    |
    v
Kafka Topic: user_events
(Partitions: 100, Replication: 3)
    |
    v
Spark Streaming Job
- Window: 1 minute
- Aggregations:
  * Active users (HyperLogLog)
  * Total sales
  * Revenue by category
  * Top products
    |
    v
Redis (Real-time metrics)
TTL: 24 hours
    |
    v
Cassandra (Historical data)
Partitioned by date
    |
    v
S3 (Archive)
Parquet format

API Endpoints:

GET /metrics/realtime
- Returns last 1 hour metrics from Redis
- Response time: < 50ms

GET /metrics/historical?start=2024-01-01&end=2024-01-31
- Returns aggregated data from Cassandra
- Response time: < 500ms

WebSocket /ws/metrics
- Pushes updates every second
- Client subscribes to specific metrics

Scaling Considerations:

1. Kafka:
   - 100 partitions for parallelism
   - Replication factor 3 for fault tolerance
   - Retention: 7 days

2. Spark:
   - 50 executors, 4 cores each
   - 8GB memory per executor
   - Checkpointing to S3

3. Redis:
   - Redis Cluster (6 nodes)
   - Sharding by metric type
   - Replication for HA

4. Cassandra:
   - 10 node cluster
   - Replication factor 3
   - Partition by date for efficient queries

5. API:
   - 20 FastAPI instances
   - Load balancer (ALB)
   - Auto-scaling based on CPU

Monitoring:
- Kafka lag (< 1000 messages)
- Spark processing time (< 30 seconds)
- API latency (p95 < 200ms)
- Error rates (< 0.1%)

Cost Optimization:
- Archive old data to S3 (cheaper storage)
- Use spot instances for Spark
- Cache frequently accessed data
        """,
        "follow_up": "How would you handle data quality issues in this pipeline?"
    },
    
    "Q2": {
        "question": "Design a batch processing pipeline for large datasets (100TB+).",
        "answer": """
Requirements:
- Process 100TB daily
- Multiple data sources (S3, databases, APIs)
- Complex transformations
- Data quality checks
- Incremental processing
- Cost-effective

Architecture:

1. Orchestration: Airflow
2. Processing: Spark on EMR
3. Storage: S3 (Data Lake)
4. Warehouse: Redshift
5. Monitoring: CloudWatch + Grafana

Data Lake Structure (Medallion Architecture):

Bronze Layer (Raw Data):
s3://data-lake/bronze/
├── source1/
│   └── date=2024-01-01/
│       └── data.parquet
├── source2/
└── source3/

Silver Layer (Cleaned Data):
s3://data-lake/silver/
├── users/
├── transactions/
└── products/

Gold Layer (Aggregated Data):
s3://data-lake/gold/
├── daily_sales/
├── user_metrics/
└── product_analytics/

Airflow DAG:

from airflow import DAG
from airflow.providers.amazon.aws.operators.emr import (
    EmrCreateJobFlowOperator,
    EmrAddStepsOperator,
    EmrTerminateJobFlowOperator
)

dag = DAG('daily_etl', schedule_interval='@daily')

# 1. Extract from sources
extract_s3 = BashOperator(
    task_id='extract_s3',
    bash_command='aws s3 sync s3://source/ s3://bronze/{{ ds }}/'
)

extract_db = PythonOperator(
    task_id='extract_db',
    python_callable=extract_from_postgres
)

extract_api = PythonOperator(
    task_id='extract_api',
    python_callable=extract_from_api
)

# 2. Create EMR cluster
create_cluster = EmrCreateJobFlowOperator(
    task_id='create_cluster',
    job_flow_overrides={
        'Name': 'daily-etl-cluster',
        'Instances': {
            'InstanceGroups': [
                {
                    'Name': 'Master',
                    'InstanceRole': 'MASTER',
                    'InstanceType': 'r5.4xlarge',
                    'InstanceCount': 1,
                },
                {
                    'Name': 'Core',
                    'InstanceRole': 'CORE',
                    'InstanceType': 'r5.4xlarge',
                    'InstanceCount': 10,
                }
            ],
        },
    }
)

# 3. Run Spark jobs
bronze_to_silver = EmrAddStepsOperator(
    task_id='bronze_to_silver',
    job_flow_id="{{ task_instance.xcom_pull('create_cluster', key='return_value') }}",
    steps=[{
        'Name': 'Bronze to Silver',
        'ActionOnFailure': 'CONTINUE',
        'HadoopJarStep': {
            'Jar': 'command-runner.jar',
            'Args': [
                'spark-submit',
                '--deploy-mode', 'cluster',
                '--master', 'yarn',
                '--conf', 'spark.sql.shuffle.partitions=1000',
                's3://scripts/bronze_to_silver.py',
                '--date', '{{ ds }}'
            ]
        }
    }]
)

silver_to_gold = EmrAddStepsOperator(
    task_id='silver_to_gold',
    job_flow_id="{{ task_instance.xcom_pull('create_cluster', key='return_value') }}",
    steps=[{
        'Name': 'Silver to Gold',
        'ActionOnFailure': 'CONTINUE',
        'HadoopJarStep': {
            'Jar': 'command-runner.jar',
            'Args': [
                'spark-submit',
                's3://scripts/silver_to_gold.py',
                '--date', '{{ ds }}'
            ]
        }
    }]
)

# 4. Load to Redshift
load_redshift = PythonOperator(
    task_id='load_redshift',
    python_callable=load_to_redshift
)

# 5. Terminate cluster
terminate_cluster = EmrTerminateJobFlowOperator(
    task_id='terminate_cluster',
    job_flow_id="{{ task_instance.xcom_pull('create_cluster', key='return_value') }}"
)

# Dependencies
[extract_s3, extract_db, extract_api] >> create_cluster
create_cluster >> bronze_to_silver >> silver_to_gold >> load_redshift
load_redshift >> terminate_cluster

Spark Job (bronze_to_silver.py):

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, regexp_replace

spark = SparkSession.builder.appName("Bronze to Silver").getOrCreate()

# Read bronze data
df = spark.read.parquet(f"s3://data-lake/bronze/source1/date={date}/")

# Data quality checks
df = df.filter(col("user_id").isNotNull())
df = df.filter(col("amount") > 0)
df = df.dropDuplicates(["transaction_id"])

# Transformations
df = df.withColumn("email", regexp_replace(col("email"), " ", ""))
df = df.withColumn("category", when(col("category").isNull(), "Unknown").otherwise(col("category")))

# Write to silver
df.write.mode("overwrite").partitionBy("date").parquet(f"s3://data-lake/silver/transactions/")

Optimization:

1. Incremental Processing:
   - Only process new/changed data
   - Use partition pruning

2. Spark Configuration:
   --conf spark.sql.adaptive.enabled=true
   --conf spark.sql.adaptive.coalescePartitions.enabled=true
   --conf spark.dynamicAllocation.enabled=true

3. Cost Optimization:
   - Use Spot instances (70% savings)
   - Terminate cluster after job
   - Compress data (Parquet with Snappy)

4. Performance:
   - Partition data by date
   - Use columnar format (Parquet)
   - Broadcast small tables
   - Avoid shuffles

Monitoring:
- EMR cluster metrics
- Spark job duration
- Data quality metrics
- Cost tracking
        """,
        "follow_up": "How would you handle schema evolution in this pipeline?"
    },
}


# ============================================================================
# BEHAVIORAL QUESTIONS
# ============================================================================

behavioral_questions = {
    "Q1": {
        "question": "Tell me about a time you optimized a slow data pipeline.",
        "answer_framework": """
STAR Method:

Situation:
- Freego Passport project
- Real-time pipeline processing 100K events/second
- Latency increased from 500ms to 5 seconds
- Users experiencing delays

Task:
- Identify bottleneck
- Reduce latency to < 1 second
- No data loss

Action:
1. Analyzed Spark UI and identified shuffle as bottleneck
2. Profiled Storm topology, found serialization overhead
3. Optimized:
   - Reduced Kafka partitions from 200 to 50 (over-partitioned)
   - Increased Storm parallelism from 4 to 16
   - Changed serialization from JSON to Avro (3x faster)
   - Added Redis cache for frequent lookups
   - Tuned Spark shuffle partitions

Result:
- Latency reduced from 5s to 800ms (6x improvement)
- Throughput increased 40%
- Zero data loss during migration
- Documented optimization process for team

Lessons Learned:
- Always measure before optimizing
- Profiling tools are essential
- Small configuration changes can have big impact
        """,
    },
    
    "Q2": {
        "question": "Describe a challenging technical problem you solved.",
        "answer_framework": """
Situation:
- Eduvocate platform
- FastAPI service handling 10K req/min
- Database connections exhausted
- 503 errors during peak hours

Task:
- Fix connection exhaustion
- Handle 2x traffic
- No downtime

Action:
1. Investigated:
   - Checked database connection pool (only 10 connections!)
   - Found long-running queries blocking connections
   - Discovered missing indexes

2. Implemented:
   - Increased pool size to 50 connections
   - Added connection pooling with SQLAlchemy
   - Optimized slow queries (added indexes)
   - Implemented Redis caching for frequent queries
   - Added connection timeout and retry logic

3. Tested:
   - Load tested with Locust
   - Verified no connection leaks
   - Monitored for 1 week

Result:
- Handled 25K req/min (2.5x improvement)
- Zero 503 errors
- p95 latency reduced from 2s to 200ms
- Database CPU usage reduced 60%

Key Takeaway:
- Connection pooling is critical for production
- Monitoring and alerting catch issues early
- Load testing before deployment prevents surprises
        """,
    },
}


# ============================================================================
# PRACTICE TIPS
# ============================================================================

interview_tips = """
INTERVIEW PREPARATION TIPS:

1. STAR Method for Behavioral Questions:
   - Situation: Set the context
   - Task: Explain your responsibility
   - Action: Describe what you did
   - Result: Share the outcome (quantify!)

2. Technical Questions:
   - Start with clarifying questions
   - Explain your thought process
   - Draw diagrams
   - Discuss trade-offs
   - Mention alternatives

3. System Design:
   - Understand requirements (functional & non-functional)
   - Start with high-level architecture
   - Deep dive into components
   - Discuss scaling, monitoring, failure modes
   - Estimate capacity (back-of-envelope calculations)

4. Coding Questions:
   - Think out loud
   - Start with brute force, then optimize
   - Test with examples
   - Discuss time/space complexity

5. Questions to Ask Interviewer:
   - What does the data infrastructure look like?
   - What's the data volume and velocity?
   - What tools and technologies do you use?
   - What are the biggest technical challenges?
   - How do you ensure data quality?
   - What's the team structure?

6. Red Flags to Avoid:
   - "I don't know" without trying
   - Not asking clarifying questions
   - Jumping to code without planning
   - Not considering edge cases
   - Ignoring trade-offs

7. Preparation Checklist:
   □ Review your projects (be ready to deep dive)
   □ Practice coding on whiteboard/paper
   □ Draw architecture diagrams
   □ Prepare questions for interviewer
   □ Research the company's tech stack
   □ Get good sleep before interview

COMMON INTERVIEW TOPICS:

1. Spark:
   - Architecture
   - Optimization
   - Streaming vs Batch
   - Fault tolerance

2. Kafka:
   - Architecture
   - Partitioning
   - Consumer groups
   - Exactly-once semantics

3. Airflow:
   - DAG design
   - Scheduling
   - Error handling
   - Scaling

4. System Design:
   - Data pipelines
   - Real-time analytics
   - Data lakes
   - ETL/ELT

5. Performance:
   - Bottleneck identification
   - Optimization techniques
   - Load testing
   - Monitoring

MOCK INTERVIEW PRACTICE:

Schedule mock interviews with:
- Peers
- Online platforms (Pramp, interviewing.io)
- Mentors

Record yourself and review:
- Communication clarity
- Technical accuracy
- Problem-solving approach
"""


if __name__ == "__main__":
    print("Data Engineering Interview Questions Bank")
    print("=" * 50)
    print("\nTopics covered:")
    print("1. Spark Streaming")
    print("2. Kafka")
    print("3. Airflow")
    print("4. FastAPI & Performance")
    print("5. System Design")
    print("6. Behavioral")
    print("\nGood luck with your interviews! 🚀")
