"""
Spark Streaming Practice - Week 1
==================================

This module contains hands-on exercises for mastering Spark Streaming.
Progress from basic to advanced concepts.
"""

# ============================================================================
# DAY 1-2: FUNDAMENTALS
# ============================================================================

def exercise_1_basic_rdd():
    """
    Exercise 1: Understanding RDDs
    
    Task: Create an RDD from a list and perform basic transformations
    
    Concepts:
    - RDD creation
    - map, filter, reduce operations
    - Lazy evaluation
    """
    from pyspark import SparkContext
    
    # TODO: Initialize SparkContext
    # sc = SparkContext("local[*]", "RDD Basics")
    
    # TODO: Create RDD from list [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # TODO: Filter even numbers
    
    # TODO: Square each number
    
    # TODO: Sum all numbers
    
    # TODO: Print result
    
    # Expected output: 220 (2^2 + 4^2 + 6^2 + 8^2 + 10^2)
    pass


def exercise_2_dataframe_basics():
    """
    Exercise 2: DataFrame Operations
    
    Task: Create a DataFrame and perform SQL-like operations
    
    Concepts:
    - DataFrame creation
    - select, filter, groupBy
    - Aggregations
    """
    from pyspark.sql import SparkSession
    
    # TODO: Create SparkSession
    # spark = SparkSession.builder.appName("DataFrame Basics").getOrCreate()
    
    # TODO: Create DataFrame with columns: name, age, department, salary
    data = [
        ("John", 28, "Engineering", 75000),
        ("Jane", 32, "Marketing", 65000),
        ("Bob", 45, "Engineering", 85000),
        ("Alice", 29, "Sales", 70000),
        ("Charlie", 35, "Engineering", 80000),
    ]
    
    # TODO: Calculate average salary by department
    
    # TODO: Find employees with salary > 70000
    
    # TODO: Count employees per department
    
    pass


def exercise_3_partitioning():
    """
    Exercise 3: Understanding Partitioning
    
    Task: Experiment with different partitioning strategies
    
    Concepts:
    - Default partitioning
    - repartition vs coalesce
    - Custom partitioning
    - Impact on performance
    """
    from pyspark.sql import SparkSession
    
    # TODO: Create large dataset (1 million records)
    
    # TODO: Check default number of partitions
    
    # TODO: Repartition to 10 partitions
    
    # TODO: Coalesce to 5 partitions
    
    # TODO: Observe the difference in execution time
    
    pass


# ============================================================================
# DAY 3-4: STREAMING CONCEPTS
# ============================================================================

def exercise_4_socket_stream():
    """
    Exercise 4: Basic Socket Stream
    
    Task: Create a simple word count from socket stream
    
    Setup:
    1. Open terminal and run: nc -lk 9999
    2. Type words and press enter
    3. See real-time word count
    
    Concepts:
    - DStream creation
    - Windowing
    - Output operations
    """
    from pyspark import SparkContext
    from pyspark.streaming import StreamingContext
    
    # TODO: Create StreamingContext with 1-second batch interval
    # sc = SparkContext("local[2]", "Socket Stream")
    # ssc = StreamingContext(sc, 1)
    
    # TODO: Create DStream from socket
    # lines = ssc.socketTextStream("localhost", 9999)
    
    # TODO: Split lines into words
    
    # TODO: Count words
    
    # TODO: Print results
    
    # TODO: Start streaming
    # ssc.start()
    # ssc.awaitTermination()
    
    pass


def exercise_5_windowed_operations():
    """
    Exercise 5: Windowed Word Count
    
    Task: Count words in 30-second windows, sliding every 10 seconds
    
    Concepts:
    - Window operations
    - Sliding windows
    - Tumbling windows
    """
    from pyspark import SparkContext
    from pyspark.streaming import StreamingContext
    
    # TODO: Create StreamingContext
    
    # TODO: Create socket stream
    
    # TODO: Implement windowed word count
    # window_length = 30 seconds
    # slide_interval = 10 seconds
    
    # TODO: Print top 10 words in each window
    
    pass


def exercise_6_stateful_operations():
    """
    Exercise 6: Stateful Word Count
    
    Task: Maintain running count of words across batches
    
    Concepts:
    - updateStateByKey
    - Checkpointing
    - State management
    """
    from pyspark import SparkContext
    from pyspark.streaming import StreamingContext
    
    def update_function(new_values, running_count):
        """Update running count with new values"""
        # TODO: Implement state update logic
        pass
    
    # TODO: Create StreamingContext
    
    # TODO: Set checkpoint directory
    # ssc.checkpoint("checkpoint")
    
    # TODO: Create socket stream
    
    # TODO: Use updateStateByKey to maintain running count
    
    pass


# ============================================================================
# DAY 5-6: KAFKA INTEGRATION
# ============================================================================

def exercise_7_kafka_consumer():
    """
    Exercise 7: Consume from Kafka
    
    Task: Read messages from Kafka topic using Spark Streaming
    
    Setup:
    1. Start Kafka locally
    2. Create topic: kafka-topics --create --topic test --bootstrap-server localhost:9092
    3. Produce messages: kafka-console-producer --topic test --bootstrap-server localhost:9092
    
    Concepts:
    - Kafka integration
    - Offset management
    - Deserialization
    """
    from pyspark.sql import SparkSession
    
    # TODO: Create SparkSession
    # spark = SparkSession.builder \
    #     .appName("Kafka Consumer") \
    #     .getOrCreate()
    
    # TODO: Read from Kafka
    # df = spark.readStream \
    #     .format("kafka") \
    #     .option("kafka.bootstrap.servers", "localhost:9092") \
    #     .option("subscribe", "test") \
    #     .load()
    
    # TODO: Parse value as string
    
    # TODO: Write to console
    
    pass


def exercise_8_kafka_structured_streaming():
    """
    Exercise 8: Structured Streaming with Kafka
    
    Task: Process JSON messages from Kafka
    
    Message format:
    {"user_id": 123, "action": "click", "timestamp": 1234567890}
    
    Concepts:
    - Structured Streaming
    - JSON parsing
    - Aggregations
    """
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import from_json, col, window
    from pyspark.sql.types import StructType, StructField, StringType, IntegerType, LongType
    
    # TODO: Define schema
    schema = StructType([
        # TODO: Add fields
    ])
    
    # TODO: Read from Kafka
    
    # TODO: Parse JSON
    
    # TODO: Count actions per user in 1-minute windows
    
    # TODO: Write results to console
    
    pass


def exercise_9_exactly_once_semantics():
    """
    Exercise 9: Exactly-Once Processing
    
    Task: Implement exactly-once semantics with Kafka
    
    Concepts:
    - Checkpointing
    - Offset commits
    - Idempotent processing
    """
    from pyspark.sql import SparkSession
    
    # TODO: Configure exactly-once semantics
    # spark = SparkSession.builder \
    #     .appName("Exactly Once") \
    #     .config("spark.streaming.kafka.allowNonConsecutiveOffsets", "true") \
    #     .getOrCreate()
    
    # TODO: Read from Kafka with checkpointing
    
    # TODO: Process data
    
    # TODO: Write to sink with exactly-once guarantee
    
    pass


# ============================================================================
# DAY 7: HANDS-ON PROJECT
# ============================================================================

def project_realtime_analytics():
    """
    PROJECT: Real-Time Clickstream Analytics
    
    Requirements:
    1. Consume clickstream events from Kafka
    2. Calculate metrics in real-time:
       - Active users per minute
       - Page views per page
       - Average session duration
       - Top 10 pages
    3. Store results in PostgreSQL
    4. Handle late data with watermarking
    
    Event Schema:
    {
        "user_id": "string",
        "session_id": "string",
        "page": "string",
        "action": "string",  # click, view, scroll
        "timestamp": "long"
    }
    
    Steps:
    1. Set up Kafka producer to simulate events
    2. Create Spark Structured Streaming job
    3. Implement windowed aggregations
    4. Set up watermarking for late data
    5. Write results to PostgreSQL
    6. Test with different data rates
    """
    
    # TODO: Implement complete project
    
    pass


# ============================================================================
# SOLUTIONS (Don't peek until you've tried!)
# ============================================================================

def solution_exercise_1():
    """Solution for Exercise 1"""
    from pyspark import SparkContext
    
    sc = SparkContext("local[*]", "RDD Basics")
    
    # Create RDD
    numbers = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    # Filter even numbers, square them, and sum
    result = numbers \
        .filter(lambda x: x % 2 == 0) \
        .map(lambda x: x ** 2) \
        .reduce(lambda a, b: a + b)
    
    print(f"Result: {result}")  # 220
    
    sc.stop()


def solution_exercise_2():
    """Solution for Exercise 2"""
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import avg, count
    
    spark = SparkSession.builder.appName("DataFrame Basics").getOrCreate()
    
    data = [
        ("John", 28, "Engineering", 75000),
        ("Jane", 32, "Marketing", 65000),
        ("Bob", 45, "Engineering", 85000),
        ("Alice", 29, "Sales", 70000),
        ("Charlie", 35, "Engineering", 80000),
    ]
    
    df = spark.createDataFrame(data, ["name", "age", "department", "salary"])
    
    # Average salary by department
    df.groupBy("department").agg(avg("salary").alias("avg_salary")).show()
    
    # Employees with salary > 70000
    df.filter(df.salary > 70000).show()
    
    # Count per department
    df.groupBy("department").agg(count("*").alias("count")).show()
    
    spark.stop()


def solution_exercise_3():
    """Solution for Exercise 3: Partitioning"""
    from pyspark.sql import SparkSession
    import time
    
    spark = SparkSession.builder.appName("Partitioning").getOrCreate()
    
    # Create large dataset
    df = spark.range(0, 1_000_000)
    
    # Check default partitions
    print(f"Default partitions: {df.rdd.getNumPartitions()}")
    
    # Test repartition
    start = time.time()
    df_repartition = df.repartition(10)
    df_repartition.count()
    repartition_time = time.time() - start
    print(f"Repartition to 10: {repartition_time:.2f}s, partitions: {df_repartition.rdd.getNumPartitions()}")
    
    # Test coalesce
    start = time.time()
    df_coalesce = df.coalesce(5)
    df_coalesce.count()
    coalesce_time = time.time() - start
    print(f"Coalesce to 5: {coalesce_time:.2f}s, partitions: {df_coalesce.rdd.getNumPartitions()}")
    
    # Key insight: coalesce is faster than repartition for reducing partitions
    # because it avoids full shuffle
    
    spark.stop()


def solution_exercise_4():
    """Solution for Exercise 4: Socket Stream"""
    from pyspark import SparkContext
    from pyspark.streaming import StreamingContext
    
    # Create contexts
    sc = SparkContext("local[2]", "Socket Stream")
    ssc = StreamingContext(sc, 1)  # 1-second batch interval
    
    # Create DStream from socket
    lines = ssc.socketTextStream("localhost", 9999)
    
    # Split lines into words
    words = lines.flatMap(lambda line: line.split(" "))
    
    # Count words
    word_counts = words.map(lambda word: (word, 1)).reduceByKey(lambda a, b: a + b)
    
    # Print results
    word_counts.pprint()
    
    # Start streaming
    ssc.start()
    ssc.awaitTermination()


def solution_exercise_5():
    """Solution for Exercise 5: Windowed Operations"""
    from pyspark import SparkContext
    from pyspark.streaming import StreamingContext
    
    sc = SparkContext("local[2]", "Windowed Stream")
    ssc = StreamingContext(sc, 1)
    
    # Create socket stream
    lines = ssc.socketTextStream("localhost", 9999)
    
    # Split into words
    words = lines.flatMap(lambda line: line.split(" "))
    
    # Count words in 30-second windows, sliding every 10 seconds
    word_pairs = words.map(lambda word: (word, 1))
    windowed_counts = word_pairs.reduceByKeyAndWindow(
        lambda a, b: a + b,  # Reduce function
        lambda a, b: a - b,  # Inverse reduce function (optional, for efficiency)
        30,  # Window length (seconds)
        10   # Slide interval (seconds)
    )
    
    # Get top 10 words
    def get_top_words(time, rdd):
        top_words = rdd.takeOrdered(10, key=lambda x: -x[1])
        print(f"\n--- Top 10 words at {time} ---")
        for word, count in top_words:
            print(f"{word}: {count}")
    
    windowed_counts.foreachRDD(get_top_words)
    
    ssc.start()
    ssc.awaitTermination()


def solution_exercise_6():
    """Solution for Exercise 6: Stateful Operations"""
    from pyspark import SparkContext
    from pyspark.streaming import StreamingContext
    
    def update_function(new_values, running_count):
        """Update running count with new values"""
        if running_count is None:
            running_count = 0
        return sum(new_values) + running_count
    
    sc = SparkContext("local[2]", "Stateful Stream")
    ssc = StreamingContext(sc, 1)
    
    # Set checkpoint directory (required for stateful operations)
    ssc.checkpoint("checkpoint")
    
    # Create socket stream
    lines = ssc.socketTextStream("localhost", 9999)
    
    # Split into words and create pairs
    word_pairs = lines.flatMap(lambda line: line.split(" ")).map(lambda word: (word, 1))
    
    # Maintain running count across batches
    running_counts = word_pairs.updateStateByKey(update_function)
    
    # Print running counts
    running_counts.pprint()
    
    ssc.start()
    ssc.awaitTermination()


def solution_exercise_7():
    """Solution for Exercise 7: Kafka Consumer"""
    from pyspark.sql import SparkSession
    
    spark = SparkSession.builder \
        .appName("Kafka Consumer") \
        .getOrCreate()
    
    # Read from Kafka
    df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "localhost:9092") \
        .option("subscribe", "test") \
        .option("startingOffsets", "latest") \
        .load()
    
    # Parse value as string
    from pyspark.sql.functions import col
    messages = df.selectExpr("CAST(key AS STRING)", "CAST(value AS STRING)")
    
    # Write to console
    query = messages.writeStream \
        .outputMode("append") \
        .format("console") \
        .start()
    
    query.awaitTermination()


def solution_exercise_8():
    """Solution for Exercise 8: Structured Streaming with Kafka"""
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import from_json, col, window
    from pyspark.sql.types import StructType, StructField, StringType, IntegerType, LongType
    
    spark = SparkSession.builder \
        .appName("Kafka Structured Streaming") \
        .getOrCreate()
    
    # Define schema for JSON messages
    schema = StructType([
        StructField("user_id", IntegerType(), True),
        StructField("action", StringType(), True),
        StructField("timestamp", LongType(), True)
    ])
    
    # Read from Kafka
    df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "localhost:9092") \
        .option("subscribe", "test") \
        .load()
    
    # Parse JSON from value column
    parsed_df = df.select(
        from_json(col("value").cast("string"), schema).alias("data")
    ).select("data.*")
    
    # Convert timestamp to proper format
    from pyspark.sql.functions import from_unixtime
    parsed_df = parsed_df.withColumn(
        "event_time",
        from_unixtime(col("timestamp"))
    )
    
    # Count actions per user in 1-minute windows
    windowed_counts = parsed_df \
        .groupBy(
            window(col("event_time"), "1 minute"),
            col("user_id"),
            col("action")
        ) \
        .count()
    
    # Write results to console
    query = windowed_counts.writeStream \
        .outputMode("complete") \
        .format("console") \
        .option("truncate", "false") \
        .start()
    
    query.awaitTermination()


def solution_exercise_9():
    """Solution for Exercise 9: Exactly-Once Semantics"""
    from pyspark.sql import SparkSession
    
    spark = SparkSession.builder \
        .appName("Exactly Once") \
        .config("spark.streaming.kafka.allowNonConsecutiveOffsets", "true") \
        .getOrCreate()
    
    # Read from Kafka with checkpointing
    df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "localhost:9092") \
        .option("subscribe", "test") \
        .option("startingOffsets", "earliest") \
        .option("failOnDataLoss", "false") \
        .load()
    
    # Process data
    from pyspark.sql.functions import col
    processed = df.selectExpr("CAST(value AS STRING) as message")
    
    # Write to sink with exactly-once guarantee
    # Using foreachBatch for transactional writes
    def write_to_sink(batch_df, batch_id):
        """Write batch with idempotent logic"""
        # Check if batch already processed (idempotency)
        # This is a simplified example - in production, use a database to track batch_ids
        print(f"Processing batch {batch_id}")
        
        # Write to your sink (e.g., database, file system)
        # Use batch_id to ensure idempotency
        batch_df.write \
            .mode("append") \
            .format("parquet") \
            .save(f"/tmp/output/batch_{batch_id}")
    
    query = processed.writeStream \
        .foreachBatch(write_to_sink) \
        .option("checkpointLocation", "/tmp/checkpoint") \
        .start()
    
    query.awaitTermination()


# ============================================================================
# PRACTICE TIPS
# ============================================================================

"""
TIPS FOR SUCCESS:

1. Start with exercises 1-3 to build foundation
2. Don't skip to solutions - struggle is learning!
3. Run each exercise multiple times with different data
4. Experiment with parameters (batch interval, window size)
5. Monitor Spark UI (http://localhost:4040) to understand execution
6. Time your operations to understand performance
7. Read error messages carefully - they're helpful!

COMMON MISTAKES TO AVOID:

1. Not stopping SparkContext/SparkSession
2. Using wrong number of cores (use local[*] or local[2])
3. Forgetting to start streaming context
4. Not setting checkpoint directory for stateful operations
5. Ignoring watermarking for late data

DEBUGGING TIPS:

1. Use .show() frequently to inspect DataFrames
2. Use .printSchema() to verify data types
3. Check Spark UI for failed stages
4. Enable debug logging: spark.sparkContext.setLogLevel("DEBUG")
5. Test with small datasets first

NEXT STEPS:

After completing these exercises:
1. Read Spark Streaming documentation
2. Watch Databricks tutorials on YouTube
3. Build the project at the end
4. Move to Week 2 (Airflow)
"""


if __name__ == "__main__":
    print("Spark Streaming Practice Exercises")
    print("=" * 50)
    print("\nStart with exercise_1_basic_rdd()")
    print("Work your way through each exercise")
    print("Don't peek at solutions until you've tried!")
    print("\nGood luck! 🚀")
