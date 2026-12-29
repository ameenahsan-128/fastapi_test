"""
Pandas Practice Exercises - Week 2
Complete these exercises to master data manipulation

Dataset: data_analytics/datasets/sales_data.csv
"""

import pandas as pd
import numpy as np

# Load the data
df = pd.read_csv('data_analytics/datasets/sales_data.csv')

print("="*60)
print("PANDAS PRACTICE EXERCISES")
print("="*60)

# ============================================
# BASIC OPERATIONS (Day 8-9)
# ============================================

print("\n📊 EXERCISE 1: Data Exploration")
print("-" * 40)
# TODO: Display first 5 rows
# TODO: Display last 5 rows
# TODO: Display data info (columns, types, non-null counts)
# TODO: Display summary statistics
# TODO: Display shape (rows, columns)


print("\n📊 EXERCISE 2: Column Selection")
print("-" * 40)
# TODO: Select only 'product' and 'revenue' columns
# TODO: Select all columns except 'date'
# TODO: Select columns that contain 'price' or 'quantity'


print("\n📊 EXERCISE 3: Filtering")
print("-" * 40)
# TODO: Get all Laptop sales
# TODO: Get sales with revenue > 5000
# TODO: Get sales from North region with quantity > 5
# TODO: Get sales of Phone OR Tablet
# TODO: Get sales with price between 300 and 700


# ============================================
# DATA CLEANING (Day 10-11)
# ============================================

print("\n🧹 EXERCISE 4: Handling Missing Data")
print("-" * 40)
# Load messy data
messy_df = pd.read_csv('data_analytics/datasets/messy_data.csv')

# TODO: Check for missing values
# TODO: Count missing values per column
# TODO: Drop rows with any missing values
# TODO: Fill missing ages with median
# TODO: Fill missing names with 'Unknown'


print("\n🧹 EXERCISE 5: Removing Duplicates")
print("-" * 40)
# TODO: Check for duplicate rows
# TODO: Count duplicate rows
# TODO: Remove duplicate rows
# TODO: Remove duplicates based on 'name' column only


print("\n🧹 EXERCISE 6: Data Type Conversion")
print("-" * 40)
# TODO: Convert 'salary' column to numeric (handle errors)
# TODO: Convert 'date' column to datetime
# TODO: Create a new column 'year' from date
# TODO: Create a new column 'month' from date


# ============================================
# DATA TRANSFORMATION (Day 12-13)
# ============================================

print("\n🔄 EXERCISE 7: Sorting")
print("-" * 40)
# TODO: Sort by revenue (highest first)
# TODO: Sort by product (A-Z), then by revenue (highest first)
# TODO: Get top 10 highest revenue sales


print("\n🔄 EXERCISE 8: GroupBy Aggregations")
print("-" * 40)
# TODO: Total revenue by product
# TODO: Average quantity by region
# TODO: Count of sales by product and region
# TODO: Multiple aggregations: sum, mean, count for revenue by product


print("\n🔄 EXERCISE 9: Creating New Columns")
print("-" * 40)
# TODO: Create 'profit' column (revenue * 0.3)
# TODO: Create 'high_value' column (True if revenue > 3000)
# TODO: Create 'product_category' column (Electronics for Laptop/Phone, Wearables for Watch/Tablet)
# TODO: Create 'revenue_rank' column (rank by revenue within each region)


print("\n🔄 EXERCISE 10: Merging DataFrames")
print("-" * 40)
# Create a product info dataframe
product_info = pd.DataFrame({
    'product': ['Laptop', 'Phone', 'Tablet', 'Watch'],
    'brand': ['Dell', 'Apple', 'Samsung', 'Apple'],
    'warranty_years': [2, 1, 1, 1]
})

# TODO: Merge sales data with product info
# TODO: Left join to keep all sales
# TODO: Add brand and warranty info to sales data


# ============================================
# ADVANCED OPERATIONS
# ============================================

print("\n🚀 EXERCISE 11: Pivot Tables")
print("-" * 40)
# TODO: Create pivot table: products as rows, regions as columns, revenue as values
# TODO: Create pivot table with multiple aggregations
# TODO: Add row and column totals


print("\n🚀 EXERCISE 12: Time Series Operations")
print("-" * 40)
# TODO: Set date as index
# TODO: Resample to weekly revenue
# TODO: Calculate 7-day rolling average
# TODO: Calculate month-over-month growth


print("\n🚀 EXERCISE 13: String Operations")
print("-" * 40)
# TODO: Convert all product names to uppercase
# TODO: Create 'product_length' column (length of product name)
# TODO: Check if product name contains 'top'
# TODO: Extract first 3 characters of product name


print("\n🚀 EXERCISE 14: Apply Functions")
print("-" * 40)
# TODO: Apply a custom function to categorize revenue (Low: <2000, Medium: 2000-5000, High: >5000)
# TODO: Use lambda to calculate discount (10% if quantity > 5, else 0%)
# TODO: Apply multiple functions to revenue column


print("\n🚀 EXERCISE 15: Final Challenge")
print("-" * 40)
# TODO: Find the best performing product in each region
# TODO: Calculate the percentage contribution of each product to total revenue
# TODO: Identify sales that are outliers (revenue > mean + 2*std)
# TODO: Create a summary report with total sales, avg revenue, and top product per region


print("\n" + "="*60)
print("✅ EXERCISES COMPLETE!")
print("="*60)
print("\nNext: Check your solutions against the answers file")
