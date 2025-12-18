"""
Data Analytics Setup Script
Run this to create sample datasets and SQL database for practice
"""

import pandas as pd
import numpy as np
import sqlite3
import os

print("🚀 Setting up Data Analytics Environment...\n")

# Create directories
print("📁 Creating directories...")
os.makedirs('data_analytics/datasets', exist_ok=True)
os.makedirs('data_analytics/notebooks', exist_ok=True)
os.makedirs('data_analytics/projects', exist_ok=True)
os.makedirs('data_analytics/sql_practice', exist_ok=True)
print("✅ Directories created!\n")

# Dataset 1: Sales Data
print("📊 Creating Sales Dataset...")
np.random.seed(42)
sales_data = pd.DataFrame({
    'date': pd.date_range('2024-01-01', periods=100),
    'product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Watch'], 100),
    'quantity': np.random.randint(1, 10, 100),
    'price': np.random.choice([999, 699, 399, 299], 100),
    'region': np.random.choice(['North', 'South', 'East', 'West'], 100)
})
sales_data['revenue'] = sales_data['quantity'] * sales_data['price']
sales_data.to_csv('data_analytics/datasets/sales_data.csv', index=False)
print(f"✅ Sales data created: {len(sales_data)} rows\n")

# Dataset 2: Customer Data
print("👥 Creating Customer Dataset...")
customer_data = pd.DataFrame({
    'customer_id': range(1, 201),
    'age': np.random.randint(18, 70, 200),
    'gender': np.random.choice(['M', 'F'], 200),
    'city': np.random.choice(['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix'], 200),
    'total_purchases': np.random.randint(1, 50, 200),
    'total_spent': np.random.randint(100, 5000, 200)
})
customer_data.to_csv('data_analytics/datasets/customer_data.csv', index=False)
print(f"✅ Customer data created: {len(customer_data)} rows\n")

# Dataset 3: Messy Data (for cleaning practice)
print("🧹 Creating Messy Dataset (for cleaning practice)...")
messy_data = pd.DataFrame({
    'name': ['John', 'Jane', None, 'Bob', 'Alice', 'Charlie', 'John'],
    'age': [25, 30, 35, None, 28, 45, 25],
    'email': ['john@email.com', 'jane@email', 'bob@email.com', 'bob@email.com', 
              'alice@email.com', 'charlie@email.com', 'john@email.com'],
    'salary': ['50000', '60000', '70000', '80000', 'ninety', '100000', '50000']
})
messy_data.to_csv('data_analytics/datasets/messy_data.csv', index=False)
print(f"✅ Messy data created: {len(messy_data)} rows\n")

# Dataset 4: Time Series Data
print("📈 Creating Time Series Dataset...")
dates = pd.date_range('2023-01-01', '2024-12-31', freq='D')
time_series_data = pd.DataFrame({
    'date': dates,
    'sales': np.random.randint(1000, 5000, len(dates)) + 
             np.sin(np.arange(len(dates)) * 2 * np.pi / 365) * 500 +  # Seasonal
             np.arange(len(dates)) * 2  # Trend
})
time_series_data.to_csv('data_analytics/datasets/time_series_data.csv', index=False)
print(f"✅ Time series data created: {len(time_series_data)} rows\n")

# Create SQLite Database
print("🗄️ Creating SQL Practice Database...")
conn = sqlite3.connect('data_analytics/sql_practice/practice.db')

# Table 1: Employees
conn.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary INTEGER NOT NULL,
    hire_date DATE NOT NULL
)
''')

employees_data = [
    (1, 'John Doe', 'Engineering', 75000, '2020-01-15'),
    (2, 'Jane Smith', 'Marketing', 65000, '2019-03-20'),
    (3, 'Bob Johnson', 'Engineering', 80000, '2018-06-10'),
    (4, 'Alice Brown', 'Sales', 70000, '2021-02-28'),
    (5, 'Charlie Wilson', 'Engineering', 85000, '2017-11-05'),
    (6, 'Diana Prince', 'Marketing', 72000, '2020-07-12'),
    (7, 'Eve Davis', 'Sales', 68000, '2019-09-18'),
    (8, 'Frank Miller', 'Engineering', 90000, '2016-04-22'),
    (9, 'Grace Lee', 'HR', 60000, '2021-01-10'),
    (10, 'Henry Clark', 'Sales', 75000, '2018-12-03'),
]

conn.executemany('INSERT OR IGNORE INTO employees VALUES (?,?,?,?,?)', employees_data)

# Table 2: Products
conn.execute('''
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
)
''')

products_data = [
    (1, 'Laptop', 'Electronics', 999.99, 50),
    (2, 'Mouse', 'Electronics', 29.99, 200),
    (3, 'Keyboard', 'Electronics', 79.99, 150),
    (4, 'Monitor', 'Electronics', 299.99, 75),
    (5, 'Desk Chair', 'Furniture', 199.99, 30),
    (6, 'Desk', 'Furniture', 399.99, 20),
    (7, 'Notebook', 'Stationery', 4.99, 500),
    (8, 'Pen Set', 'Stationery', 12.99, 300),
]

conn.executemany('INSERT OR IGNORE INTO products VALUES (?,?,?,?,?)', products_data)

# Table 3: Orders
conn.execute('''
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    order_date DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
''')

orders_data = [
    (1, 101, 1, 2, '2024-01-15'),
    (2, 102, 2, 5, '2024-01-16'),
    (3, 103, 3, 3, '2024-01-17'),
    (4, 101, 4, 1, '2024-01-18'),
    (5, 104, 5, 2, '2024-01-19'),
    (6, 105, 1, 1, '2024-01-20'),
    (7, 102, 7, 10, '2024-01-21'),
    (8, 106, 8, 5, '2024-01-22'),
    (9, 103, 6, 1, '2024-01-23'),
    (10, 107, 2, 3, '2024-01-24'),
]

conn.executemany('INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?)', orders_data)

conn.commit()
conn.close()
print("✅ SQL database created with 3 tables!\n")

# Create a quick verification script
print("🔍 Verifying setup...")
print(f"  - Sales data: {os.path.exists('data_analytics/datasets/sales_data.csv')}")
print(f"  - Customer data: {os.path.exists('data_analytics/datasets/customer_data.csv')}")
print(f"  - Messy data: {os.path.exists('data_analytics/datasets/messy_data.csv')}")
print(f"  - Time series data: {os.path.exists('data_analytics/datasets/time_series_data.csv')}")
print(f"  - SQL database: {os.path.exists('data_analytics/sql_practice/practice.db')}")

print("\n" + "="*60)
print("🎉 DATA ANALYTICS SETUP COMPLETE!")
print("="*60)
print("\n📚 What's been created:")
print("  1. 4 CSV datasets in data_analytics/datasets/")
print("  2. SQLite database in data_analytics/sql_practice/")
print("  3. Directory structure for projects and notebooks")
print("\n🚀 Next Steps:")
print("  1. Start with: python_basics/challenges/01_level1_lists.py")
print("  2. Follow the 30-day plan in implementation_plan.md")
print("  3. Track progress in 30_day_progress.md")
print("\n💪 You're ready to start Day 1!")
