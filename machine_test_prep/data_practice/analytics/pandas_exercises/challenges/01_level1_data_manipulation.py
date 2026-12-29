"""
Pandas Practice Challenges

Complete these Pandas exercises using the sample datasets.

SETUP:
pip install pandas
"""

import pandas as pd

# Challenge 01: Load and explore data
def load_sales_data():
    """
    TODO: Load sales_data.csv and return DataFrame
    File location: ../../datasets/sales_data.csv
    """
    pass


def explore_data(df):
    """
    TODO: Print first 5 rows, shape, and column names
    """
    pass


# Challenge 02: Data filtering
def filter_by_product(df, product_name):
    """
    TODO: Filter DataFrame for specific product
    Return: Filtered DataFrame
    """
    pass


def filter_high_revenue(df, threshold=1000):
    """
    TODO: Filter rows where revenue > threshold
    Return: Filtered DataFrame
    """
    pass


# Challenge 03: Aggregations
def total_revenue_by_product(df):
    """
    TODO: Calculate total revenue for each product
    Return: Series with product as index, total revenue as values
    """
    pass


def average_quantity_by_region(df):
    """
    TODO: Calculate average quantity sold per region
    Return: Series with region as index, avg quantity as values
    """
    pass


# Challenge 04: Data transformation
def add_profit_margin(df, margin=0.2):
    """
    TODO: Add 'profit' column (revenue * margin)
    Return: DataFrame with new column
    """
    pass


def categorize_sales(df):
    """
    TODO: Add 'category' column: 'High' if revenue > 500, else 'Low'
    Return: DataFrame with new column
    """
    pass


# Challenge 05: Grouping and sorting
def top_products_by_revenue(df, n=5):
    """
    TODO: Get top N products by total revenue
    Return: DataFrame sorted by revenue
    """
    pass


# Challenge 06: Date operations
def sales_by_month(df):
    """
    TODO: Group sales by month and calculate total revenue
    Hint: Use pd.to_datetime() and df.groupby(df['date'].dt.month)
    Return: Series with month as index
    """
    pass


if __name__ == "__main__":
    # Test your functions
    # df = load_sales_data()
    # explore_data(df)
    # print(total_revenue_by_product(df))
    pass
