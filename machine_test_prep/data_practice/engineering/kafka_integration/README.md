# Kafka Integration Examples

Learn Kafka integration patterns with Python and Spark.

## Examples

### 1. Basic Producer-Consumer

**Files**:
- `01_simple_producer.py` - Send messages to Kafka
- `01_simple_consumer.py` - Read messages from Kafka

**Topics Covered**:
- Creating producers and consumers
- Serialization/deserialization
- Error handling

---

### 2. Kafka + Spark Streaming

**Files**:
- `02_spark_kafka_integration.py` - Read from Kafka with Spark
- `02_structured_streaming.py` - Structured Streaming example

**Topics Covered**:
- Kafka-Spark integration
- Windowed aggregations
- Checkpointing

---

### 3. Exactly-Once Semantics

**Files**:
- `03_exactly_once.py` - Idempotent producer
- `03_transactional_consumer.py` - Transactional reads

**Topics Covered**:
- Idempotent producers
- Transactional consumers
- Offset management

---

### 4. Schema Registry

**Files**:
- `04_avro_producer.py` - Avro serialization
- `04_avro_consumer.py` - Avro deserialization

**Topics Covered**:
- Schema evolution
- Avro format
- Schema registry integration

---

## Quick Start

```bash
cd data_practice/engineering/kafka_integration

# Install dependencies
pip install kafka-python pyspark confluent-kafka

# Start local Kafka (Docker)
docker-compose up -d

# Run producer
python 01_simple_producer.py

# Run consumer (in another terminal)
python 01_simple_consumer.py
```

## Docker Compose Setup

Create `docker-compose.yml`:
```yaml
version: '3'
services:
  zookeeper:
    image: confluentinc/cp-zookeeper:latest
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
  
  kafka:
    image: confluentinc/cp-kafka:latest
    depends_on:
      - zookeeper
    ports:
      - "9092:9092"
    environment:
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092
```

## Resources

- Kafka Docs: https://kafka.apache.org/documentation/
- Spark Streaming: `../spark_streaming/`
- Interview Questions: `../INTERVIEW_QUESTIONS.py`
