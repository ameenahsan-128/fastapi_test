"""
Kafka Integration Challenges

Complete these Kafka producer/consumer exercises.

SETUP:
pip install kafka-python
"""

from kafka import KafkaProducer, KafkaConsumer
import json

# Challenge 01: Basic Producer
def create_producer(bootstrap_servers='localhost:9092'):
    """
    TODO: Create and return KafkaProducer
    Set value_serializer to serialize to JSON
    """
    pass


def send_message(producer, topic, message):
    """
    TODO: Send message to Kafka topic
    """
    pass


# Challenge 02: Basic Consumer
def create_consumer(topic, bootstrap_servers='localhost:9092'):
    """
    TODO: Create and return KafkaConsumer
    Set value_deserializer to deserialize from JSON
    Subscribe to topic
    """
    pass


def consume_messages(consumer, num_messages=10):
    """
    TODO: Consume and print num_messages from Kafka
    """
    pass


# Challenge 03: Producer with Key
def send_keyed_message(producer, topic, key, value):
    """
    TODO: Send message with key to Kafka
    Hint: producer.send(topic, key=key, value=value)
    """
    pass


# Challenge 04: Consumer Group
def create_consumer_group(topic, group_id, bootstrap_servers='localhost:9092'):
    """
    TODO: Create consumer with group_id
    This enables load balancing across consumers
    """
    pass


# Challenge 05: Error Handling
def send_with_callback(producer, topic, message):
    """
    TODO: Send message with success/error callbacks
    Hint: Use .add_callback() and .add_errback()
    """
    def on_success(metadata):
        print(f"Message sent to {metadata.topic} partition {metadata.partition}")
    
    def on_error(e):
        print(f"Error sending message: {e}")
    
    # TODO: Implement
    pass


if __name__ == "__main__":
    # Test your functions
    # producer = create_producer()
    # send_message(producer, 'test-topic', {'key': 'value'})
    # producer.close()
    pass
