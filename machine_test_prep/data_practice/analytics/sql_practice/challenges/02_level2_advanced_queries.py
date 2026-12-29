"""
🟡 LEVEL 2: Advanced SQL Queries (20 minutes)

CHALLENGE: Complex queries with JOINs, subqueries, and window functions

TASKS:
1. Multi-table JOINs
2. Correlated subqueries
3. Window functions
4. CTEs (Common Table Expressions)
5. Advanced aggregations

SETUP:
sqlite3 ../solutions/practice.db
"""

# Challenge 01: INNER JOIN
# TODO: Join employees with departments table
query_01 = """
-- Your query here
-- Hint: SELECT e.name, d.dept_name FROM employees e INNER JOIN departments d ON ...
"""

# Challenge 02: LEFT JOIN
# TODO: Get all employees and their departments (including employees without dept)
query_02 = """
-- Your query here
"""

# Challenge 03: Self JOIN
# TODO: Find employees who earn more than their manager
query_03 = """
-- Your query here
"""

# Challenge 04: Subquery in WHERE
# TODO: Get employees earning more than average
query_04 = """
-- Your query here
"""

# Challenge 05: Correlated Subquery
# TODO: Get employees earning more than average in their department
query_05 = """
-- Your query here
"""

# Challenge 06: Window Function - ROW_NUMBER
# TODO: Rank employees by salary within each department
query_06 = """
-- Your query here
-- Hint: ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC)
"""

# Challenge 07: Window Function - Running Total
# TODO: Calculate running total of salaries ordered by hire_date
query_07 = """
-- Your query here
-- Hint: SUM(salary) OVER (ORDER BY hire_date)
"""

# Challenge 08: CTE (Common Table Expression)
# TODO: Use CTE to find departments with above-average total salary
query_08 = """
-- Your query here
-- Hint: WITH dept_totals AS (SELECT ...) SELECT ...
"""

# Challenge 09: Multiple CTEs
# TODO: Use multiple CTEs to analyze employee distribution
query_09 = """
-- Your query here
"""

# Challenge 10: Complex Aggregation
# TODO: Get top 3 departments by average salary, showing count and total
query_10 = """
-- Your query here
"""
