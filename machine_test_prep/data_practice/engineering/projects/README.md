# Data Engineering Projects

End-to-end data pipeline projects.

## Project 1: Real-Time Analytics Pipeline

**Tech Stack**: Kafka + Spark Streaming + PostgreSQL

**Goal**: Build a real-time event processing system

**Tasks**:
1. Set up Kafka producer for simulated events
2. Create Spark Streaming job for aggregations
3. Store results in PostgreSQL
4. Create monitoring dashboard

**Files**:
- `kafka_producer.py` - Event generator
- `spark_streaming_job.py` - Processing logic
- `setup_db.sql` - Database schema
- `README.md` - Setup instructions

---

## Project 2: Airflow ETL Pipeline

**Tech Stack**: Airflow + Spark + Data Lake

**Goal**: Orchestrate daily ETL workflow

**Tasks**:
1. Extract data from multiple sources
2. Transform with PySpark
3. Load into data warehouse
4. Schedule with Airflow DAGs

**Files**:
- `dags/etl_pipeline.py` - Airflow DAG
- `spark_jobs/transform.py` - Transformation logic
- `config/sources.yaml` - Data source config

---

## Project 3: Data Lake Architecture

**Tech Stack**: MinIO + Spark + Airflow

**Goal**: Implement medallion architecture (Bronze/Silver/Gold)

**Tasks**:
1. Ingest raw data to Bronze layer (MinIO)
2. Clean and transform to Silver layer
3. Aggregate for analytics in Gold layer
4. Orchestrate with Airflow

---

## Getting Started

```bash
cd data_practice/engineering/projects

# Create project directory
mkdir project1_realtime_pipeline
cd project1_realtime_pipeline

# Initialize project
python -m venv venv
source venv/bin/activate
pip install kafka-python pyspark psycopg2-binary
```

## Resources

- Spark exercises: `../spark_streaming/`
- Airflow examples: `../airflow_dags/`
- Kafka integration: `../kafka_integration/`
