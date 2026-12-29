"""
SQL Practice Challenges

Complete these SQL queries. Test your solutions against practice.db

SETUP:
sqlite3 ../solutions/practice.db
"""

# Challenge 01: Basic SELECT queries
# TODO: Write a query to get all employees
query_01 = """
-- Your query here
"""

# Challenge 02: WHERE clause
# TODO: Get employees in Engineering department
query_02 = """
-- Your query here
"""

# Challenge 03: ORDER BY
# TODO: Get employees ordered by salary (highest first)
query_03 = """
-- Your query here
"""

# Challenge 04: LIMIT
# TODO: Get top 3 highest paid employees
query_04 = """
-- Your query here
"""

# Challenge 05: Aggregations
# TODO: Count employees per department
query_05 = """
-- Your query here
"""

# Challenge 06: GROUP BY with HAVING
# TODO: Get departments with more than 2 employees
query_06 = """
-- Your query here
"""

# Challenge 07: AVG
# TODO: Calculate average salary by department
query_07 = """
-- Your query here
"""

# Challenge 08: JOIN
# TODO: Join employees with their departments (if you have dept table)
query_08 = """
-- Your query here
"""

# Challenge 09: Subquery
# TODO: Get employees with salary above average
query_09 = """
-- Your query here
"""

# Challenge 10: CASE statement
# TODO: Categorize employees as 'High', 'Medium', 'Low' salary
query_10 = """
-- Your query here
"""

if __name__ == "__main__":
    import sqlite3
    
    # Test your queries
    conn = sqlite3.connect('../solutions/practice.db')
    
    # Example test
    # result = conn.execute(query_01).fetchall()
    # print(result)
    
    conn.close()
