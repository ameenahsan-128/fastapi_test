"""
Spark Streaming Challenges

Complete these Spark Streaming exercises.

SETUP:
pip install pyspark
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# Challenge 01: Basic Streaming
def create_spark_session():
    """
    TODO: Create and return SparkSession
    App name: "StreamingPractice"
    """
    pass


def read_stream_from_socket(spark, host="localhost", port=9999):
    """
    TODO: Create streaming DataFrame from socket
    Return: Streaming DataFrame
    """
    pass


# Challenge 02: Transformations
def word_count_stream(lines_df):
    """
    TODO: Implement word count on streaming data
    - Split lines into words
    - Count occurrences
    Return: DataFrame with word and count columns
    """
    pass


# Challenge 03: Windowed Aggregations
def windowed_word_count(lines_df, window_duration="10 seconds"):
    """
    TODO: Count words in tumbling windows
    Hint: Use window() function
    Return: DataFrame with window, word, and count
    """
    pass


# Challenge 04: Stateful Operations
def running_total(values_df):
    """
    TODO: Calculate running total of values
    Hint: Use groupBy with aggregation
    Return: DataFrame with running totals
    """
    pass


# Challenge 05: Write Stream
def write_to_console(df, output_mode="complete"):
    """
    TODO: Write streaming DataFrame to console
    Set format to "console"
    Return: StreamingQuery object
    """
    pass


if __name__ == "__main__":
    # Test your functions
    # spark = create_spark_session()
    # lines = read_stream_from_socket(spark)
    # word_counts = word_count_stream(lines)
    # query = write_to_console(word_counts)
    # query.awaitTermination()
    pass
