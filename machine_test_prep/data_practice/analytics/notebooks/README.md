# Jupyter Notebooks for Data Analytics

Practice notebooks for hands-on data analysis.

## Available Notebooks

### 1. Pandas Basics
**File**: `01_pandas_basics.ipynb`

Topics:
- DataFrames and Series
- Reading CSV files
- Data selection and filtering
- Basic operations

### 2. Data Cleaning
**File**: `02_data_cleaning.ipynb`

Topics:
- Handling missing values
- Removing duplicates
- Data type conversions
- Outlier detection

### 3. Data Visualization
**File**: `03_visualization.ipynb`

Topics:
- Matplotlib basics
- Seaborn statistical plots
- Creating dashboards
- Interactive plots

### 4. SQL with Python
**File**: `04_sql_python.ipynb`

Topics:
- SQLite integration
- Pandas + SQL
- Query optimization
- Data export

---

## Quick Start

```bash
cd data_practice/analytics/notebooks

# Install Jupyter if needed
pip install jupyter pandas matplotlib seaborn

# Start Jupyter
jupyter notebook
```

## Creating a New Notebook

1. Click "New" → "Python 3"
2. Import libraries:
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

3. Load sample data:
```python
df = pd.read_csv('../datasets/sales_data.csv')
df.head()
```

---

## Tips

- Save notebooks frequently
- Add markdown cells for documentation
- Clear output before committing to git
- Use meaningful variable names
