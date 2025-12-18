# Data Analytics Setup & Quick Start Guide

## 🚀 Installation (5 minutes)

### Step 1: Install Required Packages
```bash
# Navigate to your project directory
cd /home/expertz/test/machine_test_prep

# Install data analytics packages
pip install pandas numpy matplotlib seaborn jupyter sqlalchemy

# Verify installation
python -c "import pandas; import matplotlib; import seaborn; print('✅ All packages installed!')"
```

### Step 2: Create Analytics Directory
```bash
# Create directory structure
mkdir -p data_analytics/{datasets,notebooks,projects,sql_practice}
cd data_analytics
```

### Step 3: Download Sample Datasets
```bash
# We'll use built-in datasets and create sample data
# No downloads needed for Week 1
```

---

## 📊 Week 1: SQL Practice Setup

### Option 1: SQLite (Recommended - No Installation)
```python
# Create sample database
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('data_analytics/sql_practice/practice.db')

# Create sample tables
conn.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER,
    hire_date DATE
)
''')

# Insert sample data
employees_data = [
    (1, 'John Doe', 'Engineering', 75000, '2020-01-15'),
    (2, 'Jane Smith', 'Marketing', 65000, '2019-03-20'),
    (3, 'Bob Johnson', 'Engineering', 80000, '2018-06-10'),
    (4, 'Alice Brown', 'Sales', 70000, '2021-02-28'),
    (5, 'Charlie Wilson', 'Engineering', 85000, '2017-11-05'),
]

conn.executemany('INSERT OR IGNORE INTO employees VALUES (?,?,?,?,?)', employees_data)
conn.commit()

print("✅ Sample database created!")
```

### Option 2: Online SQL Practice
- **SQLBolt**: https://sqlbolt.com/ (Interactive tutorials)
- **HackerRank SQL**: https://www.hackerrank.com/domains/sql (Practice problems)
- **LeetCode SQL**: https://leetcode.com/problemset/database/ (Interview questions)

---

## 📈 Week 2: Pandas Practice Setup

### Create Sample Datasets

```python
import pandas as pd
import numpy as np

# Dataset 1: Sales Data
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

# Dataset 2: Customer Data
customer_data = pd.DataFrame({
    'customer_id': range(1, 201),
    'age': np.random.randint(18, 70, 200),
    'gender': np.random.choice(['M', 'F'], 200),
    'city': np.random.choice(['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix'], 200),
    'total_purchases': np.random.randint(1, 50, 200),
    'total_spent': np.random.randint(100, 5000, 200)
})
customer_data.to_csv('data_analytics/datasets/customer_data.csv', index=False)

# Dataset 3: Messy Data (for cleaning practice)
messy_data = pd.DataFrame({
    'name': ['John', 'Jane', None, 'Bob', 'Alice', 'Charlie', 'John'],  # Duplicate and missing
    'age': [25, 30, 35, None, 28, 45, 25],  # Missing value
    'email': ['john@email.com', 'jane@email', 'bob@email.com', 'bob@email.com', 'alice@email.com', 'charlie@email.com', 'john@email.com'],  # Invalid and duplicate
    'salary': ['50000', '60000', '70000', '80000', 'ninety', '100000', '50000']  # Type issue
})
messy_data.to_csv('data_analytics/datasets/messy_data.csv', index=False)

print("✅ Sample datasets created!")
```

---

## 📊 Week 3: Visualization Setup

### Test Matplotlib & Seaborn

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load sample data
df = pd.read_csv('data_analytics/datasets/sales_data.csv')

# Test plot
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='product', y='revenue', estimator=sum)
plt.title('Total Revenue by Product')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('data_analytics/test_plot.png')
print("✅ Visualization test successful! Check test_plot.png")
```

---

## 🎯 Quick Practice Challenges

### SQL Challenge (15 minutes)
```sql
-- Practice these queries on your sample database

-- 1. Get all employees
SELECT * FROM employees;

-- 2. Get employees in Engineering
SELECT * FROM employees WHERE department = 'Engineering';

-- 3. Get average salary by department
SELECT department, AVG(salary) as avg_salary 
FROM employees 
GROUP BY department;

-- 4. Get top 3 highest paid employees
SELECT name, salary 
FROM employees 
ORDER BY salary DESC 
LIMIT 3;

-- 5. Count employees per department
SELECT department, COUNT(*) as employee_count 
FROM employees 
GROUP BY department;
```

### Pandas Challenge (15 minutes)
```python
import pandas as pd

# Load data
df = pd.read_csv('data_analytics/datasets/sales_data.csv')

# Challenge 1: Total revenue
total_revenue = df['revenue'].sum()
print(f"Total Revenue: ${total_revenue:,}")

# Challenge 2: Revenue by product
revenue_by_product = df.groupby('product')['revenue'].sum().sort_values(ascending=False)
print("\nRevenue by Product:")
print(revenue_by_product)

# Challenge 3: Top 5 sales days
top_days = df.groupby('date')['revenue'].sum().nlargest(5)
print("\nTop 5 Sales Days:")
print(top_days)

# Challenge 4: Average quantity per region
avg_qty = df.groupby('region')['quantity'].mean()
print("\nAverage Quantity by Region:")
print(avg_qty)

# Challenge 5: Products sold in each region
products_per_region = df.groupby('region')['product'].nunique()
print("\nUnique Products per Region:")
print(products_per_region)
```

### Visualization Challenge (15 minutes)
```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv('data_analytics/datasets/sales_data.csv')

# Create a 2x2 subplot
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Plot 1: Revenue by Product
sns.barplot(data=df, x='product', y='revenue', estimator=sum, ax=axes[0, 0])
axes[0, 0].set_title('Total Revenue by Product')
axes[0, 0].tick_params(axis='x', rotation=45)

# Plot 2: Quantity Distribution
sns.histplot(data=df, x='quantity', bins=10, ax=axes[0, 1])
axes[0, 1].set_title('Quantity Distribution')

# Plot 3: Revenue by Region
sns.boxplot(data=df, x='region', y='revenue', ax=axes[1, 0])
axes[1, 0].set_title('Revenue Distribution by Region')

# Plot 4: Sales Trend
df['date'] = pd.to_datetime(df['date'])
daily_revenue = df.groupby('date')['revenue'].sum()
axes[1, 1].plot(daily_revenue.index, daily_revenue.values)
axes[1, 1].set_title('Daily Revenue Trend')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('data_analytics/visualization_challenge.png', dpi=300)
print("✅ Visualization saved!")
```

---

## 📚 Recommended Learning Resources

### SQL
1. **SQLBolt** (Free): https://sqlbolt.com/
   - Interactive lessons
   - Immediate feedback
   - Covers all basics

2. **Mode SQL Tutorial** (Free): https://mode.com/sql-tutorial/
   - Real-world examples
   - Advanced topics

3. **HackerRank SQL** (Free): https://www.hackerrank.com/domains/sql
   - Practice problems
   - Interview preparation

### Pandas
1. **Official Pandas Tutorial**: https://pandas.pydata.org/docs/getting_started/intro_tutorials/
   - Comprehensive
   - Well-structured

2. **Kaggle Learn - Pandas**: https://www.kaggle.com/learn/pandas
   - Interactive notebooks
   - Real datasets

3. **Real Python - Pandas**: https://realpython.com/pandas-python-explore-dataset/
   - Detailed tutorials
   - Best practices

### Visualization
1. **Matplotlib Tutorial**: https://matplotlib.org/stable/tutorials/index.html
   - Official docs
   - Comprehensive examples

2. **Seaborn Tutorial**: https://seaborn.pydata.org/tutorial.html
   - Statistical plots
   - Beautiful defaults

3. **Python Graph Gallery**: https://python-graph-gallery.com/
   - Visual examples
   - Copy-paste code

---

## 🎓 Daily Practice Routine

### Morning (1-1.5 hours): Coding Challenges
- Use existing machine test challenges
- Focus on speed and accuracy
- No looking at solutions

### Evening (1.5-2 hours): Data Analytics
**Week 1**: SQL
- 30 min: Tutorial/learning
- 60 min: Practice queries

**Week 2**: Pandas
- 30 min: Tutorial/learning
- 60 min: Data manipulation exercises

**Week 3**: Visualization
- 30 min: Tutorial/learning
- 60 min: Create charts

**Week 4**: Projects
- 120 min: End-to-end analysis

---

## ✅ Setup Verification Checklist

Run this script to verify everything is set up:

```python
import sys

print("🔍 Verifying Data Analytics Setup...\n")

# Check Python version
print(f"✅ Python Version: {sys.version.split()[0]}")

# Check packages
packages = ['pandas', 'numpy', 'matplotlib', 'seaborn', 'sqlite3']
for package in packages:
    try:
        __import__(package)
        print(f"✅ {package} installed")
    except ImportError:
        print(f"❌ {package} NOT installed - run: pip install {package}")

# Check directories
import os
dirs = ['data_analytics/datasets', 'data_analytics/notebooks', 
        'data_analytics/projects', 'data_analytics/sql_practice']
for dir_path in dirs:
    if os.path.exists(dir_path):
        print(f"✅ Directory exists: {dir_path}")
    else:
        print(f"❌ Directory missing: {dir_path}")

# Check sample datasets
datasets = ['sales_data.csv', 'customer_data.csv', 'messy_data.csv']
for dataset in datasets:
    path = f'data_analytics/datasets/{dataset}'
    if os.path.exists(path):
        print(f"✅ Dataset exists: {dataset}")
    else:
        print(f"❌ Dataset missing: {dataset}")

print("\n🎉 Setup verification complete!")
```

---

## 🚀 Getting Started RIGHT NOW

### Next 10 Minutes:
1. Run the installation commands above
2. Create the directory structure
3. Generate sample datasets
4. Run the verification script

### Next 30 Minutes:
5. Do the SQL quick challenge (15 min)
6. Do the Pandas quick challenge (15 min)

### This Evening:
7. Start Day 1 of the 30-day plan
8. Complete first Python challenge
9. Do 20 SQL queries

**You're all set! Start with Day 1 now!** 🚀
