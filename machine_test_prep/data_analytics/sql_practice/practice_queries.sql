"""
SQL Practice Queries - Week 1
Complete these 50 queries to master SQL basics

Database: data_analytics/sql_practice/practice.db
Tables: employees, products, orders

Run queries using:
  sqlite3 data_analytics/sql_practice/practice.db
  Or use Python with sqlite3 module
"""

# ============================================
# DAY 1-2: SELECT, WHERE, ORDER BY (20 queries)
# ============================================

# 1. Get all employees
SELECT * FROM employees;

# 2. Get all employee names and departments
SELECT name, department FROM employees;

# 3. Get employees in Engineering department
SELECT * FROM employees WHERE department = 'Engineering';

# 4. Get employees with salary > 70000
SELECT * FROM employees WHERE salary > 70000;

# 5. Get employees hired after 2019
SELECT * FROM employees WHERE hire_date > '2019-01-01';

# 6. Get employees in Engineering OR Marketing
SELECT * FROM employees WHERE department IN ('Engineering', 'Marketing');

# 7. Get employees with salary between 60000 and 75000
SELECT * FROM employees WHERE salary BETWEEN 60000 AND 75000;

# 8. Get employees whose name starts with 'J'
SELECT * FROM employees WHERE name LIKE 'J%';

# 9. Get all employees ordered by salary (highest first)
SELECT * FROM employees ORDER BY salary DESC;

# 10. Get all employees ordered by hire_date (oldest first)
SELECT * FROM employees ORDER BY hire_date ASC;

# 11. Get top 3 highest paid employees
SELECT * FROM employees ORDER BY salary DESC LIMIT 3;

# 12. Get all products
SELECT * FROM products;

# 13. Get products in Electronics category
SELECT * FROM products WHERE category = 'Electronics';

# 14. Get products with price < 100
SELECT * FROM products WHERE price < 100;

# 15. Get products with stock > 100
SELECT * FROM products WHERE stock > 100;

# 16. Get products ordered by price (lowest first)
SELECT * FROM products ORDER BY price ASC;

# 17. Get the 5 most expensive products
SELECT * FROM products ORDER BY price DESC LIMIT 5;

# 18. Get all orders from January 2024
SELECT * FROM orders WHERE order_date BETWEEN '2024-01-01' AND '2024-01-31';

# 19. Get orders with quantity > 2
SELECT * FROM orders WHERE quantity > 2;

# 20. Get orders ordered by date (newest first)
SELECT * FROM orders ORDER BY order_date DESC;


# ============================================
# DAY 3-4: AGGREGATIONS & GROUP BY (15 queries)
# ============================================

# 21. Count total number of employees
SELECT COUNT(*) as total_employees FROM employees;

# 22. Count employees per department
SELECT department, COUNT(*) as employee_count 
FROM employees 
GROUP BY department;

# 23. Get average salary
SELECT AVG(salary) as avg_salary FROM employees;

# 24. Get average salary per department
SELECT department, AVG(salary) as avg_salary 
FROM employees 
GROUP BY department;

# 25. Get total salary expense per department
SELECT department, SUM(salary) as total_salary 
FROM employees 
GROUP BY department;

# 26. Get highest and lowest salary
SELECT MAX(salary) as highest, MIN(salary) as lowest FROM employees;

# 27. Get highest salary per department
SELECT department, MAX(salary) as max_salary 
FROM employees 
GROUP BY department;

# 28. Count products per category
SELECT category, COUNT(*) as product_count 
FROM products 
GROUP BY category;

# 29. Get average price per category
SELECT category, AVG(price) as avg_price 
FROM products 
GROUP BY category;

# 30. Get total stock value per category (price * stock)
SELECT category, SUM(price * stock) as total_value 
FROM products 
GROUP BY category;

# 31. Count total orders
SELECT COUNT(*) as total_orders FROM orders;

# 32. Count orders per customer
SELECT customer_id, COUNT(*) as order_count 
FROM orders 
GROUP BY customer_id;

# 33. Get total quantity ordered per product
SELECT product_id, SUM(quantity) as total_quantity 
FROM orders 
GROUP BY product_id;

# 34. Get departments with more than 2 employees
SELECT department, COUNT(*) as employee_count 
FROM employees 
GROUP BY department 
HAVING COUNT(*) > 2;

# 35. Get categories with average price > 50
SELECT category, AVG(price) as avg_price 
FROM products 
GROUP BY category 
HAVING AVG(price) > 50;


# ============================================
# DAY 5-6: JOINS (15 queries)
# ============================================

# 36. Get all orders with product names
SELECT o.order_id, o.customer_id, p.product_name, o.quantity, o.order_date
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id;

# 37. Get all orders with product names and prices
SELECT o.order_id, p.product_name, p.price, o.quantity, 
       (p.price * o.quantity) as total_price
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id;

# 38. Get total revenue per product
SELECT p.product_name, SUM(p.price * o.quantity) as total_revenue
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name;

# 39. Get total quantity sold per category
SELECT p.category, SUM(o.quantity) as total_sold
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY p.category;

# 40. Get orders for Electronics products only
SELECT o.order_id, p.product_name, o.quantity
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
WHERE p.category = 'Electronics';

# 41. Get products that have been ordered
SELECT DISTINCT p.product_name
FROM products p
INNER JOIN orders o ON p.product_id = o.product_id;

# 42. Get products that have never been ordered
SELECT p.product_name
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id
WHERE o.order_id IS NULL;

# 43. Get customer order counts
SELECT customer_id, COUNT(*) as order_count
FROM orders
GROUP BY customer_id
ORDER BY order_count DESC;

# 44. Get total spending per customer
SELECT o.customer_id, SUM(p.price * o.quantity) as total_spent
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY o.customer_id;

# 45. Get most popular product (by quantity sold)
SELECT p.product_name, SUM(o.quantity) as total_sold
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_sold DESC
LIMIT 1;

# 46. Get average order value per customer
SELECT o.customer_id, AVG(p.price * o.quantity) as avg_order_value
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY o.customer_id;

# 47. Get products ordered more than 3 times
SELECT p.product_name, COUNT(*) as order_count
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name
HAVING COUNT(*) > 3;

# 48. Get daily revenue
SELECT o.order_date, SUM(p.price * o.quantity) as daily_revenue
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY o.order_date
ORDER BY o.order_date;

# 49. Get best selling category
SELECT p.category, SUM(p.price * o.quantity) as category_revenue
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY category_revenue DESC;

# 50. Get products with low stock that have been ordered
SELECT p.product_name, p.stock, SUM(o.quantity) as total_ordered
FROM products p
INNER JOIN orders o ON p.product_id = o.product_id
WHERE p.stock < 100
GROUP BY p.product_name, p.stock;


# ============================================
# BONUS: Advanced Queries
# ============================================

# Get employees hired in the same year
SELECT STRFTIME('%Y', hire_date) as year, COUNT(*) as hires
FROM employees
GROUP BY year;

# Get running total of orders
SELECT order_date, 
       COUNT(*) as daily_orders,
       SUM(COUNT(*)) OVER (ORDER BY order_date) as running_total
FROM orders
GROUP BY order_date;

# Get top customer by spending
SELECT o.customer_id, SUM(p.price * o.quantity) as total_spent
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
GROUP BY o.customer_id
ORDER BY total_spent DESC
LIMIT 1;
