"""
Performance Testing Practice - Week 3
======================================

Learn to test and optimize data engineering systems.
Focus on FastAPI, Spark, and Kafka performance.
"""

import time
import random
from locust import HttpUser, task, between, events
import pytest


# ============================================================================
# PART 1: FASTAPI PERFORMANCE TESTING
# ============================================================================

# Exercise 1: Basic Load Test with Locust
"""
Task: Load test a FastAPI endpoint

Setup:
1. Create simple FastAPI app (see below)
2. Run: uvicorn app:app --reload
3. Run locust: locust -f this_file.py
4. Open: http://localhost:8089
5. Configure users and spawn rate
"""

class FastAPIUser(HttpUser):
    """Simulates user behavior for FastAPI testing"""
    
    wait_time = between(1, 3)  # Wait 1-3 seconds between requests
    
    @task(3)  # Weight: 3 (runs 3x more often)
    def get_items(self):
        """Test GET /items endpoint"""
        self.client.get("/items")
    
    @task(2)  # Weight: 2
    def get_item_by_id(self):
        """Test GET /items/{id} endpoint"""
        item_id = random.randint(1, 100)
        self.client.get(f"/items/{item_id}")
    
    @task(1)  # Weight: 1
    def create_item(self):
        """Test POST /items endpoint"""
        self.client.post("/items", json={
            "name": f"Item {random.randint(1, 1000)}",
            "price": random.uniform(10, 100)
        })


# Exercise 2: Advanced Load Testing
"""
Task: Test different scenarios

Scenarios:
1. Normal load: 10 users
2. Peak load: 100 users
3. Stress test: 500 users
4. Spike test: 0 -> 1000 users in 10 seconds

Metrics to track:
- Response time (p50, p95, p99)
- Requests per second
- Error rate
- Resource usage (CPU, memory)
"""

class AdvancedFastAPIUser(HttpUser):
    wait_time = between(0.5, 2)
    
    def on_start(self):
        """Called when user starts (login, setup, etc.)"""
        # TODO: Implement authentication
        response = self.client.post("/auth/login", json={
            "username": "test_user",
            "password": "test_pass"
        })
        # TODO: Store token for subsequent requests
    
    @task(5)
    def search_items(self):
        """Test search with query parameters"""
        params = {
            "q": random.choice(["laptop", "phone", "tablet"]),
            "min_price": random.randint(0, 500),
            "max_price": random.randint(500, 2000)
        }
        with self.client.get("/items/search", params=params, catch_response=True) as response:
            if response.status_code == 200:
                # Validate response time
                if response.elapsed.total_seconds() > 1.0:
                    response.failure(f"Response too slow: {response.elapsed.total_seconds()}s")
            else:
                response.failure(f"Got status code {response.status_code}")
    
    @task(3)
    def get_analytics(self):
        """Test analytics endpoint (potentially slow)"""
        self.client.get("/analytics/dashboard")
    
    @task(2)
    def bulk_create(self):
        """Test bulk insert"""
        items = [
            {"name": f"Item {i}", "price": random.uniform(10, 100)}
            for i in range(10)
        ]
        self.client.post("/items/bulk", json=items)


# Exercise 3: Custom Metrics and Events
"""
Task: Track custom metrics during load test

Custom metrics:
- Database query time
- Cache hit rate
- External API latency
"""

from locust import events

# Track custom metrics
db_query_times = []
cache_hits = 0
cache_misses = 0

@events.request.add_listener
def on_request(request_type, name, response_time, response_length, exception, **kwargs):
    """Hook into every request"""
    # TODO: Extract custom headers and track metrics
    pass

class MetricsTrackingUser(HttpUser):
    wait_time = between(1, 2)
    
    @task
    def get_with_metrics(self):
        """Request with custom metric tracking"""
        with self.client.get("/items", catch_response=True) as response:
            # Check custom headers
            db_time = response.headers.get('X-DB-Query-Time')
            cache_status = response.headers.get('X-Cache-Status')
            
            if db_time:
                db_query_times.append(float(db_time))
            
            if cache_status == 'HIT':
                global cache_hits
                cache_hits += 1
            else:
                global cache_misses
                cache_misses += 1


# ============================================================================
# PART 2: FASTAPI OPTIMIZATION EXAMPLES
# ============================================================================

"""
Sample FastAPI App for Testing
"""

from fastapi import FastAPI, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
import redis.asyncio as redis
from typing import List, Optional
import asyncio

app = FastAPI()

# Database setup (async)
DATABASE_URL = "postgresql+asyncpg://user:pass@localhost/db"
engine = create_async_engine(DATABASE_URL, pool_size=20, max_overflow=40)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# Redis setup (caching)
redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)


# Optimization 1: Connection Pooling
async def get_db():
    """Database connection with pooling"""
    async with AsyncSessionLocal() as session:
        yield session


# Optimization 2: Caching
async def get_cached_or_fetch(key: str, fetch_func, ttl: int = 300):
    """Generic cache helper"""
    # Check cache
    cached = await redis_client.get(key)
    if cached:
        return cached
    
    # Fetch from source
    data = await fetch_func()
    
    # Store in cache
    await redis_client.setex(key, ttl, data)
    
    return data


# Optimization 3: Async Operations
@app.get("/items")
async def get_items(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Optimized endpoint with caching"""
    cache_key = f"items:{skip}:{limit}"
    
    async def fetch_items():
        # Simulate DB query
        await asyncio.sleep(0.1)  # Replace with actual query
        return [{"id": i, "name": f"Item {i}"} for i in range(skip, skip + limit)]
    
    items = await get_cached_or_fetch(cache_key, fetch_items)
    
    return items


# Optimization 4: Background Tasks
from fastapi import BackgroundTasks

def send_email_notification(email: str, message: str):
    """Simulate slow email sending"""
    time.sleep(2)  # Simulate email API call
    print(f"Email sent to {email}: {message}")

@app.post("/items")
async def create_item(
    item: dict,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """Create item with background notification"""
    # Save item (fast)
    # await db.execute(...)
    
    # Send notification in background (doesn't block response)
    background_tasks.add_task(send_email_notification, "admin@example.com", "New item created")
    
    return {"status": "created", "item": item}


# Optimization 5: Response Compression
from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=1000)


# Optimization 6: Pagination
from fastapi import Query

@app.get("/items/search")
async def search_items(
    q: str = Query(..., min_length=1),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Paginated search"""
    offset = (page - 1) * page_size
    
    # TODO: Implement actual search with pagination
    items = []  # Replace with DB query
    total = 0   # Replace with count query
    
    return {
        "items": items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "pages": (total + page_size - 1) // page_size
    }


# ============================================================================
# PART 3: SPARK PERFORMANCE TESTING
# ============================================================================

"""
Exercise 4: Spark Performance Benchmarking

Task: Measure and optimize Spark job performance

Metrics:
- Job duration
- Stage duration
- Task distribution
- Shuffle read/write
- Memory usage
"""

import pytest
from pyspark.sql import SparkSession
import time

class SparkPerformanceTester:
    """Test Spark job performance"""
    
    @pytest.fixture(scope="class")
    def spark(self):
        """Create Spark session"""
        spark = SparkSession.builder \
            .appName("Performance Test") \
            .master("local[*]") \
            .config("spark.sql.shuffle.partitions", "200") \
            .config("spark.default.parallelism", "200") \
            .getOrCreate()
        
        yield spark
        spark.stop()
    
    def test_partition_performance(self, spark):
        """Test different partition strategies"""
        # Create test data
        df = spark.range(0, 10_000_000)
        
        # Test 1: Default partitions
        start = time.time()
        df.groupBy("id").count().collect()
        default_time = time.time() - start
        
        # Test 2: Repartition to 100
        start = time.time()
        df.repartition(100).groupBy("id").count().collect()
        repartition_time = time.time() - start
        
        # Test 3: Coalesce to 10
        start = time.time()
        df.coalesce(10).groupBy("id").count().collect()
        coalesce_time = time.time() - start
        
        print(f"Default: {default_time:.2f}s")
        print(f"Repartition(100): {repartition_time:.2f}s")
        print(f"Coalesce(10): {coalesce_time:.2f}s")
    
    def test_broadcast_join(self, spark):
        """Test broadcast join vs shuffle join"""
        from pyspark.sql.functions import broadcast
        
        # Large dataset
        large_df = spark.range(0, 1_000_000).selectExpr("id as user_id", "id % 100 as category")
        
        # Small dataset
        small_df = spark.range(0, 100).selectExpr("id as category", "id * 10 as value")
        
        # Test 1: Regular join (shuffle)
        start = time.time()
        large_df.join(small_df, "category").count()
        shuffle_time = time.time() - start
        
        # Test 2: Broadcast join
        start = time.time()
        large_df.join(broadcast(small_df), "category").count()
        broadcast_time = time.time() - start
        
        print(f"Shuffle join: {shuffle_time:.2f}s")
        print(f"Broadcast join: {broadcast_time:.2f}s")
        
        assert broadcast_time < shuffle_time, "Broadcast should be faster"
    
    def test_caching_impact(self, spark):
        """Test impact of caching"""
        df = spark.range(0, 10_000_000)
        
        # Without caching
        start = time.time()
        df.count()
        df.groupBy("id").count().collect()
        no_cache_time = time.time() - start
        
        # With caching
        df_cached = df.cache()
        start = time.time()
        df_cached.count()  # Materialize cache
        df_cached.groupBy("id").count().collect()
        cache_time = time.time() - start
        
        print(f"No cache: {no_cache_time:.2f}s")
        print(f"With cache: {cache_time:.2f}s")


# ============================================================================
# PART 4: KAFKA PERFORMANCE TESTING
# ============================================================================

"""
Exercise 5: Kafka Producer Performance

Task: Measure Kafka producer throughput

Metrics:
- Messages per second
- Latency (p50, p95, p99)
- Batch size impact
- Compression impact
"""

from kafka import KafkaProducer
import json
import statistics

class KafkaPerformanceTester:
    """Test Kafka performance"""
    
    def test_producer_throughput(self):
        """Measure producer throughput"""
        producer = KafkaProducer(
            bootstrap_servers=['localhost:9092'],
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            batch_size=16384,
            linger_ms=10,
        )
        
        num_messages = 10000
        latencies = []
        
        start = time.time()
        
        for i in range(num_messages):
            message = {
                "id": i,
                "timestamp": time.time(),
                "data": f"Message {i}"
            }
            
            msg_start = time.time()
            future = producer.send('test-topic', value=message)
            future.get(timeout=10)  # Wait for ack
            latencies.append(time.time() - msg_start)
        
        total_time = time.time() - start
        
        print(f"Total time: {total_time:.2f}s")
        print(f"Throughput: {num_messages / total_time:.2f} msg/s")
        print(f"Latency p50: {statistics.median(latencies) * 1000:.2f}ms")
        print(f"Latency p95: {statistics.quantiles(latencies, n=20)[18] * 1000:.2f}ms")
        print(f"Latency p99: {statistics.quantiles(latencies, n=100)[98] * 1000:.2f}ms")
        
        producer.close()
    
    def test_compression_impact(self):
        """Test different compression algorithms"""
        compressions = ['none', 'gzip', 'snappy', 'lz4']
        
        for compression in compressions:
            producer = KafkaProducer(
                bootstrap_servers=['localhost:9092'],
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                compression_type=compression,
            )
            
            num_messages = 1000
            start = time.time()
            
            for i in range(num_messages):
                producer.send('test-topic', value={"id": i, "data": "x" * 1000})
            
            producer.flush()
            total_time = time.time() - start
            
            print(f"{compression}: {num_messages / total_time:.2f} msg/s")
            
            producer.close()


# ============================================================================
# PRACTICE TIPS
# ============================================================================

"""
PERFORMANCE TESTING BEST PRACTICES:

1. Baseline First:
   - Measure current performance
   - Identify bottlenecks
   - Set performance goals

2. Test Scenarios:
   - Normal load
   - Peak load
   - Stress test
   - Spike test
   - Endurance test

3. Metrics to Track:
   - Response time (p50, p95, p99)
   - Throughput (requests/sec)
   - Error rate
   - Resource usage (CPU, memory, disk, network)

4. Optimization Process:
   - Measure
   - Identify bottleneck
   - Optimize
   - Measure again
   - Repeat

5. Common Bottlenecks:
   - Database queries (add indexes, optimize queries)
   - N+1 queries (use joins or batch loading)
   - No caching (add Redis)
   - Synchronous operations (use async)
   - No connection pooling (configure pools)
   - Large response payloads (add pagination, compression)

TOOLS:

- Locust: Load testing
- k6: Modern load testing
- JMeter: Enterprise load testing
- pytest-benchmark: Python benchmarking
- Spark UI: Spark performance monitoring
- Kafka Manager: Kafka monitoring

NEXT STEPS:

1. Complete all exercises
2. Test your own applications
3. Document optimization results
4. Move to Week 4 (Infrastructure)
"""


# ============================================================================
# SOLUTIONS
# ============================================================================

def solution_complete_locust_test():
    """Complete Locust test with all features"""
    from locust import HttpUser, task, between, events
    import random
    import time
    
    # Custom metrics tracking
    db_query_times = []
    cache_hits = 0
    cache_misses = 0
    
    @events.request.add_listener
    def on_request(request_type, name, response_time, response_length, exception, **kwargs):
        """Track custom metrics from response headers"""
        response = kwargs.get('response')
        if response:
            db_time = response.headers.get('X-DB-Query-Time')
            if db_time:
                db_query_times.append(float(db_time))
            
            cache_status = response.headers.get('X-Cache-Status')
            if cache_status == 'HIT':
                global cache_hits
                cache_hits += 1
            elif cache_status == 'MISS':
                global cache_misses
                cache_misses += 1
    
    @events.test_stop.add_listener
    def on_test_stop(environment, **kwargs):
        """Print summary statistics"""
        print("\n=== Custom Metrics Summary ===")
        if db_query_times:
            avg_db_time = sum(db_query_times) / len(db_query_times)
            print(f"Average DB Query Time: {avg_db_time:.2f}ms")
        
        total_cache_requests = cache_hits + cache_misses
        if total_cache_requests > 0:
            hit_rate = (cache_hits / total_cache_requests) * 100
            print(f"Cache Hit Rate: {hit_rate:.2f}%")
    
    class ProductionLoadTest(HttpUser):
        """Production-ready load test"""
        wait_time = between(1, 3)
        
        def on_start(self):
            """Login and get auth token"""
            response = self.client.post("/auth/login", json={
                "username": "test_user",
                "password": "test_pass"
            })
            if response.status_code == 200:
                self.token = response.json().get("token")
            else:
                self.token = None
        
        @task(5)
        def browse_items(self):
            """Browse items list"""
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            with self.client.get("/items", headers=headers, catch_response=True) as response:
                if response.status_code == 200:
                    # Validate response time SLA
                    if response.elapsed.total_seconds() > 0.5:
                        response.failure(f"Too slow: {response.elapsed.total_seconds():.2f}s")
                    else:
                        response.success()
                else:
                    response.failure(f"Status {response.status_code}")
        
        @task(3)
        def search_items(self):
            """Search with various filters"""
            params = {
                "q": random.choice(["laptop", "phone", "tablet", "monitor"]),
                "min_price": random.randint(0, 500),
                "max_price": random.randint(500, 2000),
                "page": random.randint(1, 5)
            }
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            self.client.get("/items/search", params=params, headers=headers)
        
        @task(2)
        def create_item(self):
            """Create new item"""
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            item = {
                "name": f"Test Item {random.randint(1, 10000)}",
                "price": round(random.uniform(10, 1000), 2),
                "category": random.choice(["electronics", "books", "clothing"])
            }
            self.client.post("/items", json=item, headers=headers)
        
        @task(1)
        def get_analytics(self):
            """Test analytics endpoint (potentially slow)"""
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            with self.client.get("/analytics/dashboard", headers=headers, catch_response=True) as response:
                # Analytics can be slower, allow up to 2 seconds
                if response.elapsed.total_seconds() > 2.0:
                    response.failure(f"Analytics too slow: {response.elapsed.total_seconds():.2f}s")


def solution_fastapi_optimized():
    """Complete optimized FastAPI application"""
    from fastapi import FastAPI, Depends, BackgroundTasks, Query
    from fastapi.responses import JSONResponse
    from fastapi.middleware.gzip import GZipMiddleware
    from fastapi.middleware.cors import CORSMiddleware
    from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
    from sqlalchemy.orm import declarative_base
    from sqlalchemy import Column, Integer, String, Float, select
    import redis.asyncio as redis
    from typing import List, Optional
    import asyncio
    import time
    import json
    
    app = FastAPI(title="Optimized API")
    
    # Middleware for compression
    app.add_middleware(GZipMiddleware, minimum_size=1000)
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Database setup with connection pooling
    DATABASE_URL = "postgresql+asyncpg://user:pass@localhost/db"
    engine = create_async_engine(
        DATABASE_URL,
        pool_size=20,
        max_overflow=40,
        pool_pre_ping=True,
        echo=False
    )
    AsyncSessionLocal = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False
    )
    
    # Redis for caching
    redis_client = redis.Redis(
        host='localhost',
        port=6379,
        decode_responses=True,
        max_connections=50
    )
    
    # Database models
    Base = declarative_base()
    
    class Item(Base):
        __tablename__ = "items"
        id = Column(Integer, primary_key=True)
        name = Column(String)
        price = Column(Float)
        category = Column(String)
    
    # Dependency injection
    async def get_db():
        async with AsyncSessionLocal() as session:
            yield session
    
    # Middleware to track performance
    @app.middleware("http")
    async def add_performance_headers(request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = (time.time() - start_time) * 1000
        response.headers["X-Process-Time"] = f"{process_time:.2f}"
        return response
    
    # Optimized endpoints
    @app.get("/items")
    async def get_items(
        skip: int = 0,
        limit: int = Query(default=100, le=1000),
        db: AsyncSession = Depends(get_db)
    ):
        """Get items with caching"""
        cache_key = f"items:{skip}:{limit}"
        
        # Try cache first
        cached = await redis_client.get(cache_key)
        if cached:
            return JSONResponse(
                content=json.loads(cached),
                headers={"X-Cache-Status": "HIT"}
            )
        
        # Query database
        db_start = time.time()
        result = await db.execute(
            select(Item).offset(skip).limit(limit)
        )
        items = result.scalars().all()
        db_time = (time.time() - db_start) * 1000
        
        # Serialize and cache
        items_dict = [{"id": i.id, "name": i.name, "price": i.price} for i in items]
        await redis_client.setex(cache_key, 300, json.dumps(items_dict))
        
        return JSONResponse(
            content=items_dict,
            headers={
                "X-Cache-Status": "MISS",
                "X-DB-Query-Time": f"{db_time:.2f}"
            }
        )
    
    @app.post("/items")
    async def create_item(
        item: dict,
        background_tasks: BackgroundTasks,
        db: AsyncSession = Depends(get_db)
    ):
        """Create item with background notification"""
        # Create item (fast)
        new_item = Item(**item)
        db.add(new_item)
        await db.commit()
        
        # Invalidate cache
        await redis_client.delete("items:*")
        
        # Send notification in background
        background_tasks.add_task(send_notification, item["name"])
        
        return {"status": "created", "id": new_item.id}
    
    def send_notification(item_name: str):
        """Background task - doesn't block response"""
        time.sleep(1)  # Simulate email/webhook
        print(f"Notification sent for: {item_name}")
    
    @app.get("/items/search")
    async def search_items(
        q: str = Query(..., min_length=1),
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        page: int = Query(1, ge=1),
        page_size: int = Query(20, ge=1, le=100),
        db: AsyncSession = Depends(get_db)
    ):
        """Optimized search with pagination"""
        offset = (page - 1) * page_size
        
        # Build query
        query = select(Item).where(Item.name.contains(q))
        if min_price:
            query = query.where(Item.price >= min_price)
        if max_price:
            query = query.where(Item.price <= max_price)
        
        # Execute with limit
        result = await db.execute(query.offset(offset).limit(page_size))
        items = result.scalars().all()
        
        # Get total count (for pagination)
        count_query = select(func.count()).select_from(Item).where(Item.name.contains(q))
        total = await db.scalar(count_query)
        
        return {
            "items": [{"id": i.id, "name": i.name, "price": i.price} for i in items],
            "page": page,
            "page_size": page_size,
            "total": total,
            "pages": (total + page_size - 1) // page_size
        }


def solution_spark_performance():
    """Complete Spark performance testing suite"""
    import pytest
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import broadcast, col
    import time
    
    class TestSparkPerformance:
        
        @pytest.fixture(scope="class")
        def spark(self):
            """Create optimized Spark session"""
            spark = SparkSession.builder \
                .appName("Performance Test") \
                .master("local[*]") \
                .config("spark.sql.shuffle.partitions", "200") \
                .config("spark.default.parallelism", "200") \
                .config("spark.sql.adaptive.enabled", "true") \
                .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
                .getOrCreate()
            
            yield spark
            spark.stop()
        
        def test_partition_strategies(self, spark):
            """Compare different partitioning strategies"""
            df = spark.range(0, 10_000_000)
            
            strategies = {
                "default": lambda d: d,
                "repartition_100": lambda d: d.repartition(100),
                "repartition_200": lambda d: d.repartition(200),
                "coalesce_50": lambda d: d.coalesce(50),
            }
            
            results = {}
            for name, strategy in strategies.items():
                start = time.time()
                strategy(df).groupBy("id").count().collect()
                results[name] = time.time() - start
                print(f"{name}: {results[name]:.2f}s")
            
            # Assert optimal strategy is faster
            assert results["repartition_200"] < results["default"]
        
        def test_broadcast_vs_shuffle_join(self, spark):
            """Compare broadcast join vs shuffle join"""
            # Large dataset
            large_df = spark.range(0, 1_000_000) \
                .selectExpr("id as user_id", "id % 100 as category")
            
            # Small dataset (< 10MB, good for broadcast)
            small_df = spark.range(0, 100) \
                .selectExpr("id as category", "id * 10 as value")
            
            # Shuffle join
            start = time.time()
            large_df.join(small_df, "category").count()
            shuffle_time = time.time() - start
            
            # Broadcast join
            start = time.time()
            large_df.join(broadcast(small_df), "category").count()
            broadcast_time = time.time() - start
            
            print(f"Shuffle join: {shuffle_time:.2f}s")
            print(f"Broadcast join: {broadcast_time:.2f}s")
            print(f"Speedup: {shuffle_time / broadcast_time:.2f}x")
            
            assert broadcast_time < shuffle_time
        
        def test_caching_performance(self, spark):
            """Test impact of caching on iterative operations"""
            df = spark.range(0, 5_000_000)
            
            # Without caching - recompute each time
            start = time.time()
            df.count()
            df.filter(col("id") % 2 == 0).count()
            df.filter(col("id") % 3 == 0).count()
            no_cache_time = time.time() - start
            
            # With caching - compute once
            df_cached = df.cache()
            start = time.time()
            df_cached.count()  # Materialize cache
            df_cached.filter(col("id") % 2 == 0).count()
            df_cached.filter(col("id") % 3 == 0).count()
            cache_time = time.time() - start
            
            print(f"No cache: {no_cache_time:.2f}s")
            print(f"With cache: {cache_time:.2f}s")
            print(f"Speedup: {no_cache_time / cache_time:.2f}x")
            
            assert cache_time < no_cache_time
        
        def test_predicate_pushdown(self, spark):
            """Test query optimization with predicate pushdown"""
            # Create DataFrame
            df = spark.range(0, 1_000_000) \
                .selectExpr("id", "id % 100 as category", "id * 2 as value")
            
            # Without predicate pushdown (filter after select)
            start = time.time()
            df.select("id", "category", "value") \
                .filter(col("category") == 50) \
                .count()
            no_pushdown_time = time.time() - start
            
            # With predicate pushdown (filter before select)
            start = time.time()
            df.filter(col("category") == 50) \
                .select("id", "category", "value") \
                .count()
            pushdown_time = time.time() - start
            
            print(f"No pushdown: {no_pushdown_time:.2f}s")
            print(f"With pushdown: {pushdown_time:.2f}s")


def solution_kafka_performance():
    """Complete Kafka performance testing"""
    from kafka import KafkaProducer, KafkaConsumer
    import json
    import time
    import statistics
    from concurrent.futures import ThreadPoolExecutor
    
    class KafkaPerformanceTester:
        
        def test_producer_throughput(self):
            """Measure producer throughput with different configurations"""
            configs = [
                {"name": "default", "batch_size": 16384, "linger_ms": 0, "compression_type": None},
                {"name": "batched", "batch_size": 32768, "linger_ms": 10, "compression_type": None},
                {"name": "compressed", "batch_size": 16384, "linger_ms": 10, "compression_type": "gzip"},
                {"name": "optimized", "batch_size": 65536, "linger_ms": 20, "compression_type": "lz4"},
            ]
            
            num_messages = 10000
            
            for config in configs:
                producer = KafkaProducer(
                    bootstrap_servers=['localhost:9092'],
                    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                    batch_size=config["batch_size"],
                    linger_ms=config["linger_ms"],
                    compression_type=config["compression_type"],
                    acks='all',
                )
                
                start = time.time()
                for i in range(num_messages):
                    producer.send('test-topic', value={"id": i, "data": "x" * 100})
                producer.flush()
                total_time = time.time() - start
                
                throughput = num_messages / total_time
                print(f"{config['name']}: {throughput:.2f} msg/s")
                
                producer.close()
        
        def test_consumer_performance(self):
            """Measure consumer throughput"""
            consumer = KafkaConsumer(
                'test-topic',
                bootstrap_servers=['localhost:9092'],
                auto_offset_reset='earliest',
                enable_auto_commit=True,
                max_poll_records=500,
                fetch_min_bytes=1024,
                fetch_max_wait_ms=500,
            )
            
            messages_consumed = 0
            start = time.time()
            timeout = 30  # seconds
            
            while time.time() - start < timeout:
                messages = consumer.poll(timeout_ms=1000)
                for topic_partition, records in messages.items():
                    messages_consumed += len(records)
            
            total_time = time.time() - start
            throughput = messages_consumed / total_time
            
            print(f"Consumed {messages_consumed} messages in {total_time:.2f}s")
            print(f"Throughput: {throughput:.2f} msg/s")
            
            consumer.close()
        
        def test_end_to_end_latency(self):
            """Measure end-to-end latency"""
            producer = KafkaProducer(
                bootstrap_servers=['localhost:9092'],
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            )
            
            consumer = KafkaConsumer(
                'latency-test',
                bootstrap_servers=['localhost:9092'],
                auto_offset_reset='latest',
                value_deserializer=lambda v: json.loads(v.decode('utf-8')),
            )
            
            latencies = []
            num_tests = 100
            
            for i in range(num_tests):
                send_time = time.time()
                message = {"id": i, "timestamp": send_time}
                producer.send('latency-test', value=message)
                producer.flush()
                
                # Wait for message
                for msg in consumer:
                    receive_time = time.time()
                    latency = (receive_time - msg.value["timestamp"]) * 1000
                    latencies.append(latency)
                    break
            
            print(f"Latency p50: {statistics.median(latencies):.2f}ms")
            print(f"Latency p95: {statistics.quantiles(latencies, n=20)[18]:.2f}ms")
            print(f"Latency p99: {statistics.quantiles(latencies, n=100)[98]:.2f}ms")
            
            producer.close()
            consumer.close()



if __name__ == "__main__":
    print("Performance Testing Exercises")
    print("=" * 50)
    print("\n1. Set up FastAPI app")
    print("2. Install locust: pip install locust")
    print("3. Run load tests")
    print("4. Optimize and re-test")
    print("\nGood luck! 🚀")
